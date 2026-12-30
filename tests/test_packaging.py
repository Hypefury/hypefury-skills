import hashlib
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from scripts.package_content_manager import (
    FILES, NAME, PLUGIN, URL, package, release_version, skill_files, version,
)


class PackagingTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.output = Path(temp.name).resolve()
        self.download = self.output / f'{NAME}.zip'

    def test_claude_folder_contains_only_installable_files(self):
        expected = {
            '.claude-plugin/plugin.json', '.claude-plugin/icon.png', '.mcp.json',
            'README.md', 'LICENSE', *(f'skills/{NAME}/{path}' for path in FILES),
        }
        paths = list(PLUGIN.rglob('*'))
        self.assertFalse(PLUGIN.is_symlink())
        for path in paths:
            self.assertFalse(path.is_symlink(), path)
        files = {path.relative_to(PLUGIN).as_posix() for path in paths if path.is_file()}
        self.assertEqual(files, expected)
        self.assertGreaterEqual(len((PLUGIN / 'README.md').read_text(encoding='utf8').split()), 40)
        text_size = sum(path.stat().st_size for path in paths
                        if path.is_file() and path.suffix != '.png')
        self.assertLessEqual(text_size, 500 * 1024)

    def test_public_package_is_reproducible_and_skill_only(self):
        release_version()
        package(self.output)
        second = self.output / 'second'
        second.mkdir()
        package(second)
        data = self.download.read_bytes()
        self.assertEqual(data, (second / self.download.name).read_bytes())
        self.assertEqual(self.download.with_suffix('.zip.sha256').read_text(),
                         f'{hashlib.sha256(data).hexdigest()}  {self.download.name}\n')
        with ZipFile(self.download) as archive:
            self.assertEqual(archive.namelist(), sorted(f'{NAME}/{path}' for path in FILES))
            for path in archive.namelist():
                self.assertEqual(archive.read(path), (PLUGIN / 'skills' / path).read_bytes())

    def test_invalid_skill_tree_is_refused(self):
        root = shutil.copytree(PLUGIN / 'skills' / NAME, self.output / NAME)
        extra = root / 'unexpected.txt'
        extra.write_text('unlisted')
        with self.assertRaises(ValueError):
            skill_files(root)
        extra.unlink()
        entry = root / 'SKILL.md'
        for text in ['', '[missing](unknown.md)', '[outside](../other.md)']:
            entry.write_text(text)
            with self.assertRaises(ValueError):
                skill_files(root)
        entry.unlink()
        with self.assertRaises(ValueError):
            skill_files(root)
        entry.symlink_to(PLUGIN / 'skills' / NAME / 'SKILL.md')
        with self.assertRaises(ValueError):
            skill_files(root)

    def test_version_bumps(self):
        for bump, expected in [('patch', '1.2.4'), ('minor', '1.3.0'), ('major', '2.0.0')]:
            self.assertEqual(version('1.2.3', bump), expected)
        for invalid in ['1.0', '01.0.0', '1.0.x', 'v1.0.0']:
            with self.assertRaises(ValueError):
                version(invalid, 'patch')

    def test_private_update_reuses_only_the_public_skill_and_preserves_listing(self):
        source = self.output / 'fixture.zip'
        listing = {'interface': {'longDescription': 'Original copy'},
                   'publication': {'review': 'fictional reviewer data'}}
        plugin = {'name': 'hypefury', 'version': '1.0.0', 'extensions': {'com.openai': listing}}
        mcp = {'mcpServers': {'hypefury': {'url': URL, 'headers': {'test': 'discard'}}}}
        with ZipFile(source, 'w') as fixture:
            fixture.writestr('plugin.json', json.dumps(plugin))
            fixture.writestr('mcp.json', json.dumps(mcp))
            fixture.writestr('assets/hypefury.png', b'light')
            fixture.writestr('assets/hypefury-dark.png', b'dark')
            fixture.writestr(f'skills/{NAME}/obsolete.md', b'old skill')
        package(self.output, source, 'minor', 'Add the skill')
        with ZipFile(self.output / 'openai-upload.zip') as private, ZipFile(self.download) as public:
            update = json.loads(private.read('plugin.json'))
            self.assertEqual(update['version'], '1.1.0')
            self.assertEqual(update['extensions']['com.openai']['publication'],
                             {'review': 'fictional reviewer data', 'release_notes': 'Add the skill'})
            self.assertEqual(json.loads(private.read('mcp.json')), {
                'mcpServers': {'hypefury': {'type': 'streamable-http', 'url': URL}}
            })
            self.assertEqual(set(private.namelist()), {
                'plugin.json', 'mcp.json', 'assets/hypefury.png', 'assets/hypefury-dark.png',
                *(f'skills/{path}' for path in public.namelist()),
            })
            self.assertEqual(public.namelist(), sorted(skill_files()))
            for path in public.namelist():
                self.assertEqual(private.read(f'skills/{path}'), public.read(path))
                self.assertNotIn(b'fictional reviewer data', public.read(path))

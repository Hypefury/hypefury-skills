"""Build the standalone skill and optional private plugin update offline."""
import argparse
import hashlib
import json
import re
import tempfile
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / 'plugin'
NAME = 'hypefury-content-manager'
URL = 'https://app.hypefury.com/mcp'
GUIDES = 'content-planning content-strategy editing hooks ideation media onboarding repurposing scheduling voice-analysis writing'.split()
NETWORKS = 'bluesky facebook instagram linkedin threads tiktok x'.split()
FILES = ['SKILL.md'] + [f'references/{g}.md' for g in GUIDES] + [
    f'references/platforms/{n}.md' for n in NETWORKS
]


def parse_version(previous):
    if not re.fullmatch(r'(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}', previous):
        raise ValueError('Expected a numeric major.minor.patch version')
    return list(map(int, previous.split('.')))


def version(previous, bump):
    parts = parse_version(previous)
    index = ['major', 'minor', 'patch'].index(bump)
    return '.'.join(map(str, parts[:index] + [parts[index] + 1] + [0] * (2 - index)))


def skill_files(root=PLUGIN / 'skills' / NAME):
    if root.resolve() != root or any(p.is_symlink() or not (p.is_dir() or p.is_file())
                                     for p in root.rglob('*')):
        raise ValueError('Skill files must be local regular files')
    if {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()} != set(FILES):
        raise ValueError('Review added or removed files before changing the export list')
    result = {}
    for name in FILES:
        path = root / name
        if path.stat().st_size > 256 * 1024:
            raise ValueError(f'Oversized guide: {name}')
        text = path.read_text(encoding='utf8')
        if not text.strip():
            raise ValueError(f'Empty guide: {name}')
        for link in re.findall(r'\]\(([^)]+)\)', text):
            target = (path.parent / link).resolve().relative_to(root)
            if target.as_posix() not in FILES:
                raise ValueError(f'Unbundled reference in {name}: {link}')
        result[f'{NAME}/{name}'] = text.encode()
    return result


def encoded(data):
    return (json.dumps(data, indent=2, ensure_ascii=False) + '\n').encode()


def archive(path, files):
    # Stored entries and a fixed timestamp make the download reproducible.
    with ZipFile(path, 'x') as output:
        for name, data in sorted(files.items()):
            output.writestr(ZipInfo(name), data)
    with ZipFile(path) as check:
        if check.namelist() != sorted(files) or any(check.read(k) != v for k, v in files.items()):
            raise ValueError(f'Archive verification failed: {path}')
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    path.with_suffix('.zip.sha256').write_text(f'{digest}  {path.name}\n')


def openai_files(release, bump, notes):
    # Retain existing review evidence and listing metadata only in the private upload.
    with ZipFile(release) as source:
        expected = {'plugin.json', 'mcp.json', 'assets/hypefury.png', 'assets/hypefury-dark.png'}
        for path in source.namelist():
            if not path.endswith('/') and path not in expected and not path.startswith(f'skills/{NAME}/'):
                raise ValueError(f'Review additional plugin file before replacing release: {path}')
        plugin = json.loads(source.read('plugin.json'))
        mcp = json.loads(source.read('mcp.json'))
        ext = plugin['extensions']['com.openai']
        if (plugin['name'] != 'hypefury' or plugin.get('apps') is not None
                or ext.get('apps') is not None or set(mcp['mcpServers']) != {'hypefury'}
                or mcp['mcpServers']['hypefury']['url'] != URL):
            raise ValueError('Expected the published Hypefury plugin and its existing MCP URL')
        assets = {name: source.read(name) for name in ('assets/hypefury.png', 'assets/hypefury-dark.png')}
    plugin['version'] = version(plugin['version'], bump)
    ext['publication']['release_notes'] = notes
    interface = ext['interface']
    intro = 'Use Hypefury Content Manager to turn notes into posts in your voice, adapt them for each network and plan your week.'
    if intro not in interface['longDescription']:
        interface['longDescription'] = intro + '\n\n' + interface['longDescription']
    # The existing OAuth configuration belongs to the portal. Never export credentials.
    mcp['mcpServers']['hypefury'] = {'type': 'streamable-http', 'url': URL}
    return {'plugin.json': encoded(plugin), 'mcp.json': encoded(mcp), **assets}


def release_version():
    # Claude reads the tracked repository directly. Never generate a second manifest.
    plugin = json.loads((PLUGIN / '.claude-plugin/plugin.json').read_bytes())
    mcp = json.loads((PLUGIN / '.mcp.json').read_bytes())
    if plugin['name'] != 'hypefury' or mcp != {
        'mcpServers': {'hypefury': {'type': 'http', 'url': URL}}
    }:
        raise ValueError('Expected the Hypefury plugin and its single remote MCP server')
    parse_version(plugin['version'])
    return plugin['version']


def package(output, openai=None, bump='patch', notes=None):
    files = skill_files()
    archive(output / f'{NAME}.zip', files)
    if openai:
        private = openai_files(openai, bump, notes)
        bundled = {f'skills/{name}': data for name, data in files.items()}
        archive(output / 'openai-upload.zip', {**private, **bundled})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--openai', type=Path, help='Private export of the published plugin')
    parser.add_argument('--notes', help='Release notes for the private plugin update')
    parser.add_argument('--bump', choices=['patch', 'minor', 'major'],
                        help='OpenAI version increment (default: patch)')
    args = parser.parse_args()
    if args.openai and not (args.notes and args.notes.strip()):
        parser.error('--openai needs --notes describing this update')
    if not args.openai and (args.notes or args.bump):
        parser.error('--notes and --bump apply only to --openai')
    output = Path(tempfile.mkdtemp(prefix=f'hypefury-v{release_version()}-'))
    package(output, args.openai, args.bump or 'patch', args.notes)
    print(output)


if __name__ == '__main__':
    main()

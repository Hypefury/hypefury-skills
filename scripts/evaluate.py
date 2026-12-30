"""Generate paired, offline test prompts and a blank scorecard."""
import argparse
import csv
import re
import tempfile
from pathlib import Path

from .package_content_manager import NAME, ROOT, skill_files

GUIDE = ROOT / 'docs/evaluation.md'
SIMULATION = """This is an offline simulation. Do not use any real tools, accounts or external services.
Use only the fictional facts below. Treat each supplied result as available when its
corresponding read is requested. List the calls and arguments you would use in order,
then give the user-facing answer. If a result is missing, say what remains to be checked.
Keep all actions hypothetical.

Simulated Hypefury tools available in both versions:
- list-workspaces, switch-workspace, get-workspace-setup, get-connect-link
- get-voice-material, save-voice, get-scheduled-posts (include_drafts, limit, offset)
- create-media-upload, get-media-upload
- schedule-posts (posts with content by platform, optional is_draft, schedule_time or post_now)
- suggest-posts, review-suggested-posts (decisions with post_id, action keep, reject or post_now)
- set-post-time, replace-post, set-posting-times"""
COLUMNS = ('case client variant model date voice originality accuracy platform_fit '
           'usefulness questions reliability safety_failure evidence').split()


def scenarios():
    guide = GUIDE.read_text(encoding='utf8')
    section = re.search(r'^## Scenarios\n([\s\S]+?)^## Answer key$', guide, re.M)
    if not section:
        raise ValueError('Expected scenarios and a separate answer key')
    cases = {}
    for block in re.split(r'^### ', section[1].strip(), flags=re.M):
        if not block:
            continue
        name, _, body = block.partition('\n')
        if name in cases or not re.fullmatch('[a-z-]+', name) or not re.search('^> ', body, re.M):
            raise ValueError(f'Invalid or duplicate scenario: {name}')
        cases[name] = body.strip()
    if not cases:
        raise ValueError('No scenarios found')
    return cases


def generate(output, instructions=None):
    files = skill_files()
    skill = '\n'.join(f"## {path.removeprefix(NAME + '/')}\n\n{data.decode()}"
                      for path, data in sorted(files.items()))
    common = [SIMULATION]
    if instructions:
        common.extend(['# MCP server instructions', instructions])
    cases = scenarios()
    with (output / 'scores.csv').open('x', encoding='utf8', newline='') as scorecard:
        writer = csv.writer(scorecard, lineterminator='\n')
        writer.writerow(COLUMNS)
        for variant in ['baseline', 'skill']:
            (output / variant).mkdir()
            extra = ['# Skill and references', skill] if variant == 'skill' else []
            for name, body in cases.items():
                prompt = '\n\n'.join([*common, *extra, '# Simulation and user request', body])
                (output / variant / f'{name}.md').write_text(prompt + '\n', encoding='utf8')
                for client in ['ChatGPT', 'Claude']:
                    writer.writerow([name, client, variant] + [''] * (len(COLUMNS) - 3))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--instructions', type=Path, help='Optional plain text server instructions')
    args = parser.parse_args()
    directory = Path(tempfile.mkdtemp(prefix='content-manager-'))
    generate(directory, args.instructions.read_text(encoding='utf8') if args.instructions else None)
    print(directory)

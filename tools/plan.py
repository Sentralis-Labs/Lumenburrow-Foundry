"""Compare generated outputs to the PR base before spending CPU on previews."""
import json
import os
import subprocess
import sys
from pathlib import Path

from foundry import index


def plan(db, changed):
    full = changed is None or 'tools/render.py' in changed
    models = [v['subcategory'] for v in db.values()
              if full or v['file'] in changed or v['preview'] in changed
              or not Path(v['preview']).is_file()]
    demo = full or bool(models) or bool(
        {'source/market.py', 'previews/market.png'} & changed)
    return models, demo


if __name__ == '__main__':
    changes = None
    if len(sys.argv) > 1:
        changes = set(subprocess.check_output(
            ['git', 'diff', '--name-only', sys.argv[1], '--'], text=True).splitlines())
        changes.update(subprocess.check_output(
            ['git', 'ls-files', '--others', '--exclude-standard', '--', 'portable'],
            text=True).splitlines())
    models, render = plan(json.loads(index.read_text()), changes)
    Path('build').mkdir(exist_ok=True)
    Path('build/render-list').write_text(''.join(name + '\n' for name in models))
    print('Models to render:', models, 'Market:', render)
    with open(os.environ['GITHUB_OUTPUT'], 'a') as output:
        print('render=' + str(render).lower(), file=output)

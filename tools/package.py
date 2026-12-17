"""Create a selective distribution and a separate hosted review folder."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from foundry import digest, index, resolve
from tools.validate import png


def package():
    db = json.loads(index.read_text())
    ids = os.environ.get('SELECTION', '').split() or [
        key for key in db if key.startswith('cinderfair.')]
    if not ids or any(key not in db for key in ids):
        raise ValueError('Expected space-separated catalog IDs')
    root = Path('build/review')
    bundle = root / 'package'
    subprocess.run([sys.executable, 'foundry.py', 'pack', *ids, '--out', str(bundle)],
                   check=True)
    manifest = json.loads((bundle / 'manifest.json').read_text())
    if set(manifest) != set(resolve(db, ids)):
        raise ValueError('Incomplete dependency closure')
    for key, record in manifest.items():
        if record != db[key] or digest((bundle / record['file']).read_bytes()) != record['sha256']:
            raise ValueError('Package mismatch for ' + key)
    if not (bundle / 'LICENSING.md').is_file():
        raise ValueError('Missing license notice')
    for view in ['front', 'back', 'detail']:
        path = Path('build/godot', view + '.png')
        png(path, (960, 540))
        shutil.copyfile(path, root / ('godot-' + path.name))
    for name in ['market', *Path('build/render-list').read_text().splitlines()]:
        path = Path('previews', name + '.png')
        (root / 'previews').mkdir(exist_ok=True)
        shutil.copyfile(path, root / path)
    for path in [index, Path('catalog/tested.json')]:
        (root / 'catalog').mkdir(exist_ok=True)
        shutil.copyfile(path, root / path)
    print('Verified', len(manifest), 'packaged assets. No Studio test was performed.')


if __name__ == '__main__':
    package()

import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))
from tools.render import render

name = sys.argv[-1]
root = Path("build") / name
layout = json.loads((root / "layout.json").read_text())["objects"]
for slug in layout:
    render(slug, {slug:[(0,0,0,0)]}, root, layout)
render(name+"-v0.1.0-preview", layout, root, layout)

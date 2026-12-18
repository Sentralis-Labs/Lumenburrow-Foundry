"""Render two approved silhouettes via the same CPU camera and materials."""
from pathlib import Path
import shutil
import sys

sys.path.insert(0, str(Path.cwd()))
from tools.render import render

out = Path("build/reference")
out.mkdir(parents=True, exist_ok=True)
for path in ("portable/handcart.glb", "portable/dunemouth/beetle.glb"):
    slug = Path(path).stem
    shutil.copyfile(path, out/(slug+".glb"))
    render(slug, {slug: [(0,0,0,0)]}, out, {slug})

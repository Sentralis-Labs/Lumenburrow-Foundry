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

for angle in (0,90,180,270):
    for index in range(3):
        source = f"barrel-{index}"
        name = source if angle==0 else f"{source}-yaw-{angle}"
        lod = Path("build/reports/lod")
        shutil.copyfile(lod/(source+".glb"),out/(name+".glb"))
        render(name,{name:[(0,0,0,angle)]},out,{name})
        shutil.copyfile(out/(name+".png"),lod/(name+".png"))

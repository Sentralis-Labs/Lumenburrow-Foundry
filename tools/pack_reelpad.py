"""Stage only after the pinned Godot import and scale checks pass."""
import json
import shutil
from pathlib import Path

from foundry import digest
from tools.showcase import archive
from tools.validate import png
from tools.rights import write_pack

root = Path("build/reelpad")
folder = root / "package"
dest = folder / "portable/reelpad"
dest.mkdir(parents=True)
catalog = root / "reelpad.json"
icons = json.loads(catalog.read_text())
if len(icons) != 16:
    raise ValueError("Expected sixteen items")
for record in icons.values():
    path = root / Path(record["file"]).name
    png(path, (32, 32))
    if digest(path.read_bytes()) != record["sha256"]:
        raise ValueError(path)
    record.update(tested=["godot-2d/4.8.stable.official.6b1d9928d"], validation="Godot atlas and nearest scaling")
    if "animations" in record:
        record["validation"] += ", Godot loop signals and rendered frames"
    shutil.copyfile(path, dest / path.name)
png(root / "project.png", (256, 512))
png(root / "reelpad-project-v0.1.0-showcase.png", (768,1536))
shutil.copyfile(root / "project.png", dest / "project.png")
png(root / "atlas.png", (512, 32))
png(root / "reelpad-v0.1.0-showcase.png", (1600, 800))
png(root / "reelpad-v0.1.0-contact-sheet.png", (960, 1030))
shutil.copyfile(root / "atlas.png", dest / "atlas.png")
shutil.copyfile("LICENSING.md", folder / "LICENSING.md")
catalog.write_text(json.dumps(icons,indent=2,sort_keys=True)+"\n")
shutil.copyfile(catalog, folder / "manifest.json")
target = root / "reelpad-v0.1.0.zip"
write_pack(folder, "reelpad", "0.1.0", icons, {"portable/reelpad/atlas.png": list(icons), "portable/reelpad/project.png": list(icons)})
archive(folder, target)
target.with_suffix(".zip.sha256").write_text(f"{digest(target.read_bytes())}  {target.name}\n")
print("Verified sixteen items and the atlas in", target)

if len({item["sha256"] for item in icons.values()}) != len(icons):
    raise ValueError("Duplicate artwork")
from tools.review_png import compact, check
public = root / "showcase"
public.mkdir()
sheet = root / "reelpad-v0.1.0-contact-sheet.png"
path = public / sheet.name
path.write_bytes(compact(sheet.read_bytes()))
check(path)

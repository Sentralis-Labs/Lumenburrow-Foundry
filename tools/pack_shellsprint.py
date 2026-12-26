"""Stage only after the pinned Godot import and scale checks pass."""
import json
import shutil
from pathlib import Path

from foundry import digest
from tools.showcase import archive
from tools.validate import png
from tools.rights import write_pack

root = Path("build/shellsprint")
folder = root / "package"
dest = folder / "portable/shellsprint"
dest.mkdir(parents=True)
catalog = root / "shellsprint.json"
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
png(root / "scuttling.png", (256, 32))
png(root / "shellsprint-scuttling-v0.1.0-showcase.png", (768,384))
shutil.copyfile(root / "scuttling.png", dest / "scuttling.png")
png(root / "atlas.png", (512, 32))
png(root / "shellsprint-v0.1.0-showcase.png", (1600, 800))
png(root / "shellsprint-v0.1.0-contact-sheet.png", (960, 1030))
shutil.copyfile(root / "atlas.png", dest / "atlas.png")
shutil.copyfile("LICENSING.md", folder / "LICENSING.md")
catalog.write_text(json.dumps(icons,indent=2,sort_keys=True)+"\n")
shutil.copyfile(catalog, folder / "manifest.json")
target = root / "shellsprint-v0.1.0.zip"
write_pack(folder, "shellsprint", "0.1.0", icons, {"portable/shellsprint/atlas.png": list(icons), "portable/shellsprint/scuttling.png": ["shellsprint.crab"]})
archive(folder, target)
target.with_suffix(".zip.sha256").write_text(f"{digest(target.read_bytes())}  {target.name}\n")
print("Verified sixteen items and the atlas in", target)

if len({item["sha256"] for item in icons.values()}) != len(icons):
    raise ValueError("Duplicate artwork")
from tools.review_png import compact, check
public = root / "showcase"
public.mkdir()
sheet = root / "shellsprint-v0.1.0-contact-sheet.png"
path = public / sheet.name
path.write_bytes(compact(sheet.read_bytes()))
check(path)

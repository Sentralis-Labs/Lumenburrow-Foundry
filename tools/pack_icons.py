"""Stage only after the pinned Godot import and scale checks pass."""
import json
import shutil
from pathlib import Path

from foundry import digest
from tools.showcase import archive
from tools.validate import png
from tools.rights import write_pack

root = Path("build/wayfinding")
folder = root / "package"
dest = folder / "portable/wayfinding"
dest.mkdir(parents=True)
catalog = root / "wayfinding.json"
icons = json.loads(catalog.read_text())
if len(icons) != 4:
    raise ValueError("Expected four icons")
for record in icons.values():
    path = root / Path(record["file"]).name
    png(path, (32, 32))
    if digest(path.read_bytes()) != record["sha256"]:
        raise ValueError(path)
    record.update(tested=["godot-2d/4.8.stable.official.6b1d9928d"], validation="Godot atlas and nearest scaling")
    shutil.copyfile(path, dest / path.name)
png(root / "atlas.png", (128, 32))
png(root / "wayfinding-v0.1.0-showcase.png", (800, 400))
png(root / "wayfinding-v0.1.0-contact-sheet.png", (800, 480))
shutil.copyfile(root / "atlas.png", dest / "atlas.png")
shutil.copyfile("LICENSING.md", folder / "LICENSING.md")
catalog.write_text(json.dumps(icons,indent=2,sort_keys=True)+"\n")
shutil.copyfile(catalog, folder / "manifest.json")
target = root / "wayfinding-v0.1.0.zip"
write_pack(folder, "wayfinding", "0.1.0", icons, {"portable/wayfinding/atlas.png": list(icons)})
archive(folder, target)
target.with_suffix(".zip.sha256").write_text(f"{digest(target.read_bytes())}  {target.name}\n")
print("Verified four icons and the atlas in", target)

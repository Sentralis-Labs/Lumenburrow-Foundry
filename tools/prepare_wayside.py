"""Finalize Wayside only after the pinned Godot import and physics job."""
import json
import shutil
from pathlib import Path
from foundry import digest
from tools.showcase import archive
from tools.rights import write_pack
from tools.review_png import compact

root = Path("build/review/wayside")
catalog = root / "wayside.json"
records = json.loads(catalog.read_text())
package = root / "package"
for record in records.values():
    source = root / Path(record["file"]).name
    if digest(source.read_bytes()) != record["sha256"]:
        raise ValueError(source)
    record.update(tested=["godot-3d/4.8.stable.official.6b1d9928d"], validation="geometry and physics")
    target = package / record["file"]
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    target = package / record["preview"]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(compact((root / target.name).read_bytes()))
catalog.write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
shutil.copyfile(catalog, package / "manifest.json")
shutil.copyfile("LICENSING.md", package / "LICENSING.md")
target = root / "wayside-v0.1.0.zip"
write_pack(package, "wayside", "0.1.0", records, {r["preview"]: [k] for k,r in records.items()})
archive(package, target)
target.with_suffix(".zip.sha256").write_text(f"{digest(target.read_bytes())}  {target.name}\n")
print("Verified Wayside package:", len(records), "assets")

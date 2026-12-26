"""Stage only the original additions for the permanent library. Never copy upstream IDs."""
import json
import shutil
from pathlib import Path
from PIL import Image
from .build import OUT
from tools.review_png import compact, check

records = json.loads((OUT/"manifest.json").read_text())["assets"]
stage = OUT/"review"
for folder in ("portable/village","previews/village","catalog","showcase"):
    (stage/folder).mkdir(parents=True,exist_ok=True)
new = {}
for key,r in records.items():
    if not key.startswith("village."):
        continue
    part = r["subcategory"]
    file = "portable/village/"+part+".glb"
    preview = "previews/village/"+part+".png"
    shutil.copy(OUT/r.pop("individual"),stage/file)
    img = Image.open(OUT/r.pop("package_preview"))
    square = Image.new("RGB",(448,448),img.getpixel((0,0)))
    square.paste(img.resize((448,336)),(0,56))
    square.save(stage/preview,optimize=True)
    r.update(file=file,preview=preview,animation=None,rig=None,targets=["roblox"],
             dependencies=[],description=r["name"]+" from Cozy Village Starter Kit",
             material="matte vertex RGB",sockets_m={},style="stylized-low-poly",
             tags=["village",part],theme=["cozy","village"],tested=[],texture=None,
             validation="static geometry only",collision="static-boxes" if r["collision_boxes_m"] else "none")
    new[key] = r
(stage/"catalog/village.json").write_text(json.dumps(new,sort_keys=True,indent=2)+"\n")
sheet = stage/"showcase/village-v0.1.0-contact-sheet.png"
sheet.write_bytes(compact((OUT/"inventory.png").read_bytes()))
check(sheet)
for path in stage.rglob("*"):
    if not path.is_file():
        continue
    target = path.relative_to(stage)
    if target.exists() and target.suffix != ".png":
        assert target.read_bytes()==path.read_bytes(),target


"""Package the reviewed animated characters."""
import hashlib
import json
import shutil
from pathlib import Path
from tools.courier_check import verify
from tools.rights import write_pack
from tools.showcase import archive

root=Path("build/couriers")
folder=root/"package"
out=folder/"portable/couriers"
out.mkdir(parents=True)
records={}
for slug,title in [("clerk","Letter clerk"),("runner","Parcel runner")]:
    data=(root/(slug+".glb")).read_bytes()
    path=out/(slug+".glb")
    path.write_bytes(data)
    doc=json.loads(data[20:20+int.from_bytes(data[12:16],"little")])
    primitive=doc["meshes"][0]["primitives"][0]
    pos=doc["accessors"][primitive["attributes"]["POSITION"]]
    assert pos["count"]%3==0 and 0<pos["count"]<=3300
    assert doc["skins"][0]["joints"]==list(range(1,17))
    records["couriers."+slug]=dict(name=title,subcategory=slug,category="character",
        description="Loaded orchard courier with rigid segmented limbs",
        style="stylized-low-poly",theme=["cozy","orchard","postal"],version="0.1.0",license="CC0-1.0",
        source="source/couriers.py#"+slug,provenance="Original AI-assisted Foundry geometry and joint animation",
        file=path.relative_to(folder).as_posix(),sha256=hashlib.sha256(data).hexdigest(),
        tags=["courier",slug],dependencies=[],scale_m=1,pivot="ground",
        bounds_m=[pos["min"],pos["max"]],triangles=pos["count"]//3,
        preview=f"previews/couriers/{slug}.png",targets=["godot-3d"],
        dimensions_m=[round(b-a,5) for a,b in zip(pos["min"],pos["max"])],
        collision="none",collision_boxes_m=[],texture=None,sockets_m={},material="matte vertex RGB",
        rig="rigid-courier-v1",animation={"clips":["idle","walk"],"seconds":1},
        animations=[a["name"] for a in doc["animations"]],joint_count=16,
        tested=["godot-3d/4.8.stable.official.6b1d9928d","blender/5.3.0"],
        validation="Godot checked 64 poses including grip and ankle positions. Blender rendered the loaded stride.")
    verify(data,records["couriers."+slug])
shutil.copyfile("LICENSING.md",folder/"LICENSING.md")
(folder/"manifest.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
write_pack(folder,"couriers","0.1.0",records)
target=root/"couriers-v0.1.0.zip"
archive(folder,target)
target.with_suffix(".zip.sha256").write_text(hashlib.sha256(target.read_bytes()).hexdigest()+"  "+target.name+"\n")

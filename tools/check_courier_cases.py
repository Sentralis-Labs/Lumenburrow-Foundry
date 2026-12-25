"""Negative tests on regenerated courier GLBs before packaging."""
from hashlib import sha256
from pathlib import Path
from struct import pack_into
import json
from tools.courier_check import verify

folder=Path("build/couriers/package")
catalog=json.loads((folder/"manifest.json").read_text())
for record in catalog.values():
    data=(folder/record["file"]).read_bytes()
    end=20+int.from_bytes(data[12:16],"little")
    doc=json.loads(data[20:end])
    attr=doc["meshes"][0]["primitives"][0]["attributes"]
    sampler=doc["animations"][0]["samplers"][0]
    for index,delta,fmt,value,reason in [
        (attr["JOINTS_0"],0,"B",16,"joint index"),
        (attr["WEIGHTS_0"],0,"f",.125,"rigid influence"),
        (doc["skins"][0]["inverseBindMatrices"],0,"f",.9,"inverse bind"),
        (sampler["input"],4,"f",0.0,"timing"),
        (sampler["output"],32*12,"f",3.0,"open loop")]:
        raw=bytearray(data)
        view=doc["bufferViews"][doc["accessors"][index]["bufferView"]]
        pack_into("<"+fmt,raw,end+8+view["byteOffset"]+delta,value)
        try:
            verify(raw,dict(record,sha256=sha256(raw).hexdigest()))
        except ValueError as error:
            assert str(error)==reason,error
        else:
            raise AssertionError(reason)
    print("Verified negative rig checks",record["subcategory"])

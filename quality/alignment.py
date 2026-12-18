"""Alignment contracts for specific static vehicle exports, in Godot meters."""
import json
from math import isclose
from pathlib import Path
from struct import iter_unpack, unpack_from


def positions(record):
    # The geometry rule separately enforces the flat, unindexed Foundry GLB layout.
    data = Path(record["file"]).read_bytes()
    length, = unpack_from("<I",data,12)
    doc = json.loads(data[20:20+length])
    primitive = doc["meshes"][0]["primitives"][0]
    stream = doc["accessors"][primitive["attributes"]["POSITION"]]
    view = doc["bufferViews"][stream["bufferView"]]
    offset = 28+length+view.get("byteOffset",0)+stream.get("byteOffset",0)
    return list(iter_unpack("<fff",data[offset:offset+12*stream["count"]]))


def handcart(points):
    """Apply the trader pilot's tire contact and axle expectations to both sides."""
    for side in (-1,1):
        rim = [(y,z) for x,y,z in points if .56 < x*side < .70]
        hub = [(y,z) for x,y,z in points if x*side>.73]
        if not rim or not hub:
            return False
        for axis,center in enumerate((.4,0)):
            values = [p[axis] for p in rim]
            ends = [p[axis] for p in hub]
            actual = min(values),max(values),(min(ends)+max(ends))/2
            expected = center-.4,center+.4,center
            if any(not isclose(v,w,abs_tol=.001) for v,w in zip(actual,expected)):
                return False
    return True


def engine(points):
    """Bellrun has three pairs of octagonal tires and six projecting hubs."""
    for side in (-1,1):
        for center in (3.137,-1.678,-3.187):
            tire = [(y,z) for x,y,z in points if abs(side*x-1.263)<.001 and abs(z-center)<.65]
            hub = [(y,z) for x,y,z in points if abs(side*x-1.296)<.001 and abs(z-center)<.65]
            if len(set(tire))!=8 or len(set(hub))!=6:
                return False
            for axis,target in enumerate((.544,center)):
                edge = [v[axis] for v in tire]
                ends = [v[axis] for v in hub]
                actual = min(edge),max(edge),(min(ends)+max(ends))/2
                if any(abs(a-b)>.001 for a,b in zip(actual,(target-.544,target+.544,target))):
                    return False
    return True


def static_actor(record, doc=None):
    if doc is None:
        data = Path(record["file"]).read_bytes()
        length, = unpack_from("<I",data,12)
        doc = json.loads(data[20:20+length])
    return (record["rig"] is None and record["animation"] is None
            and not doc.get("animations") and not doc.get("skins")
            and all("skin" not in node and "weights" not in node for node in doc["nodes"])
            and all("weights" not in mesh and all(
                not p.get("targets") and not any(k.startswith(("JOINTS_","WEIGHTS_"))
                                                for k in p["attributes"])
                for p in mesh["primitives"]) for mesh in doc["meshes"]))

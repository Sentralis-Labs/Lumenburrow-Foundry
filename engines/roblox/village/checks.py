"""Review static walking lanes with open leaves. No avatar simulation."""
from math import cos, radians, sin


def lanes(records, rows):
    solids = []
    for key,x,y,z,yaw,_,building in rows:
        if key in {"village.door","village.gate","lockhouse.floor"}:
            continue
        a = radians(yaw)
        for box in records[key]["collision_boxes_m"]:
            dx,dy,dz = box["center"]
            w,h,d = box["size"]
            if y+dy-h/2 >= 1.925 or y+dy+h/2 <= .125:
                continue
            solids.append((key,x+dx*cos(a)+dz*sin(a),z+dz*cos(a)-dx*sin(a),
                           abs(w*cos(a))+abs(d*sin(a)),abs(d*cos(a))+abs(w*sin(a))))
    probes = [(i/10,0) for i in range(-220,221)]
    probes += [(x,i/10) for x in (-12,0,12) for i in range(-90,91)]
    for px,pz in probes:
        for key,x,z,w,d in solids:
            if abs(x-px)<w/2+.4 and abs(z-pz)<d/2+.4:
                raise ValueError(f"{key} blocks approach at {(px,pz)}")
    print(len(probes),"static lane samples passed")


def coverage(rows):
    ids = [r[0] for r in rows]
    assert ids.count("lockhouse.entry")==ids.count("village.door")==6
    assert ids.count("lockhouse.floor")==32
    assert ids.count("lockhouse.roof")==16
    assert len({r[5] for r in rows if r[0]=="village.plaque"})==6
    for key,x,y,z,yaw,_,building in rows:
        if key=="lockhouse.entry":
            assert ["village.door",x,.125,z,yaw,"",building] in rows



def fit_entry(data, rows):
    """Adapt only the Roblox templates. Portable mesh bounds remain authoritative."""
    import json
    import struct
    from pathlib import Path
    from math import hypot

    frame = data["lockhouse.entry"]
    leaf = data["village.door"]
    left, right, lintel = frame["collision_boxes_m"]
    half = right["center"][0] - right["size"][0]/2
    assert abs(left["center"][0]+left["size"][0]/2+half) < 1e-6
    top = lintel["center"][1] - lintel["size"][1]/2
    floor = .125
    for key,x,y,z,yaw,_,room in rows:
        if key == "lockhouse.entry":
            assert ["village.door",x,y+floor,z,yaw,"",room] in rows
    frame["threshold"] = [2*half, floor, .20]
    width, gap = round(2*half-.026,5), .01
    height = top-floor-2*gap
    dx,dy,depth = leaf["dimensions_m"]
    assert abs(dx-1.26)<1e-5 and abs(dy-2.10)<1e-5
    leaf["dimensions_m"] = [width,height,depth]
    leaf["bounds_m"] = [[-width/2,gap,-depth/2],[width/2,gap+height,depth/2]]
    leaf["collision_boxes_m"] = [dict(center=[0,gap+height/2,0],size=[width,height,.075])]
    # Pin just outside the front brace so the hinge edge clears the jamb.
    pin = .084
    leaf["hinge"] = [-width/2,0,pin]

    raw = Path("portable/village/door.glb").read_bytes()
    n = struct.unpack_from("<I",raw,12)[0]
    doc = json.loads(raw[20:20+n])
    stream = doc["bufferViews"][0]
    start = 28+n+stream["byteOffset"]
    points = list(struct.iter_unpack("<fff",raw[start:start+stream["byteLength"]]))
    points.extend((s*dx/2,0,t*.0375) for s in (-1,1) for t in (-1,1))
    # During a quarter turn, each X projection is bounded above by
    # its radius. At the hinge use a plane tilted past the front of
    # the jamb (Z <= .165) so hardware swinging out can pass beside it.
    clearance = half
    for x,y,z in points:
        a,b = x*width/dx + width/2, pin-z
        # Minimum of u*cos(theta)+v*sin(theta) is at an endpoint
        # if either coefficient is nonnegative.
        u,v = a-.05*b,b+.05*a
        assert max(u,v) >= 0
        left_gap = half-width/2 + .05*(pin-.165) + min(u,v)
        clearance = min(clearance,half+width/2-hypot(a,b),left_gap)
        assert .0099 <= y*height/dy+gap <= top-floor-.0099
    assert clearance > .001, clearance
    print(f"Door fit {width:.3f} x {height:.3f} m, conservative swing clearance bound {clearance*1000:.2f} mm")

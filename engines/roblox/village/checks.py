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


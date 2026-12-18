"""Estimated work, not GPU timings. Experimental LODs never enter portable/."""
from math import cos, sin, pi, hypot, ceil, radians, isfinite
from pathlib import Path
from unittest.mock import patch

from quality.baseline import OUT, rows, write
from source import market, mesh
from tools.validate import model


def cost(record):
    if record["file"].endswith(".glb"):
        # tools.validate.model enforces the single-surface, unindexed exporter contract.
        return dict(triangles=record["triangles"], vertices=3*record["triangles"],
                    materials=1, surfaces=1, estimated_draws=1,
                    collision_shapes=len(record["collision_boxes_m"]), rgba_bytes=0)
    width, height = record["dimensions_px"]
    return dict(triangles=2, vertices=4, materials=1, surfaces=1,
                estimated_draws=1, collision_shapes=0, rgba_bytes=4*width*height)


def barrel(level):
    if level not in (0,1,2) or mesh.faces:
        raise ValueError("Invalid LOD or dirty generator")
    if level == 0:
        market.barrel()
    else:
        # Preserve the full hoop profile. Two underside caps face solid wood.
        def reduced(x,y,z,profile,color,n=12):
            first = len(mesh.faces)
            sides = 6 if level==2 and color==0 else n
            mesh.pot(x,y,z,profile,color,sides)
            if (color,z) in ((3,.94),(0,.95)):
                del mesh.faces[first]
        with patch.object(market,"pot",reduced):
            market.barrel()
    return mesh.export("barrel")


def overlaps(a,b):
    return all(lo <= top and bottom <= hi for (lo,hi),(bottom,top) in zip(a,b))


def swept(points, obstacle, pivot=(0,0), degrees=None, slide=None):
    """Conservative planar broad phase. True requires review, not proof of clipping."""
    if (degrees is None)==(slide is None) or not points:
        raise ValueError("Supply either a rotation or a translation")
    def envelope(pts, pad):
        return [(min(v)-pad,max(v)+pad) for v in zip(*pts)]
    if slide is not None:
        moved = [(x+slide[0], y+slide[1]) for x,y in points]
        return overlaps(envelope(list(points)+moved,0),obstacle)
    start,end = map(radians,degrees)
    if not all(map(isfinite,(start,end))) or abs(end-start)>2*pi:
        raise ValueError("Use at most one revolution")
    px,py = pivot
    count = max(1,ceil(abs(end-start)/radians(2)))
    radius = max(hypot(x-px,y-py) for x,y in points)
    pad = radius*(1-cos((end-start)/(2*count)))+1e-10
    def at(angle):
        c,s = cos(angle),sin(angle)
        return [(px+(x-px)*c-(y-py)*s,py+(x-px)*s+(y-py)*c) for x,y in points]
    prior = at(start)
    for i in range(1,count+1):
        current = at(start+(end-start)*i/count)
        if overlaps(envelope(prior+current,pad),obstacle):
            return True
        prior = current
    return False


def main():
    records = {k:r for _,k,r in rows()}
    costs = {k:dict(cost(r), file_bytes=Path(r["file"]).stat().st_size,
                    frames=(r.get("animation") or {}).get("frames",1))
             for k,r in records.items()}
    scenes = {
        "empty":{}, "one":{"cinderfair.barrel":1},
        "market":{k:1 for k in records if k.startswith("cinderfair.")},
        "village":{k:20 for k in records if k.startswith(("timbercross.","oakrest."))},
        "forest":{"cinderfair.fir":200},
        "dungeon":{k:16 for k in records if k.startswith("nightspan.")},
        "road":{"dunetrace.stones":50,"dunetrace.track":50},
        "props":{"cinderfair.crate":100,"cinderfair.barrel":50},
    }
    estimates = {name:{field:sum(costs[k][field]*n for k,n in scene.items())
                       for field in ("triangles","vertices","estimated_draws","collision_shapes")}
                 for name,scene in scenes.items()}
    if not scenes["dungeon"]:
        raise ValueError("Dungeon fixture missing")
    print("QUALITY scene estimates", {k:v["triangles"] for k,v in estimates.items()})
    baseline = dict(empty=0,one=364,market=5758,village=67880,forest=35600,
                    dungeon=33984,road=44000,props=41000)
    growth = {name:row["triangles"]-baseline[name] for name,row in estimates.items()
              if row["triangles"]>baseline[name]}
    print("QUALITY scene triangle growth for review",growth)
    write("estimated-cost.json",dict(assets=costs, instances=scenes, estimated=estimates,
          baseline_triangles=baseline, advisory_growth=growth))
    original = records["cinderfair.barrel"]
    out = OUT/"lod"
    out.mkdir(parents=True, exist_ok=True)
    measurements = []
    previous = None
    for level in range(3):
        data,bounds,count = barrel(level)
        path = out/f"barrel-{level}.glb"
        path.write_bytes(data)
        model(dict(original,file=str(path),triangles=count))
        if bounds != original["bounds_m"] or (previous and count >= previous):
            raise ValueError("Bounds or budget regression")
        if level==0 and data!=Path(original["file"]).read_bytes():
            raise ValueError("LOD0 changed")
        previous = count
        measurements.append(dict(level=level,triangles=count,bytes=len(data),bounds=bounds))
    write("lod.json",dict(levels=measurements,collision=original["collision_boxes_m"],
                          approved_for_distribution=False))
    print("QUALITY LOD",[(m["triangles"],m["bytes"]) for m in measurements])


if __name__=="__main__":
    main()

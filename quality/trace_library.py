"""Trace exported recipe pieces, independent of the named attachment fixtures."""
from collections import Counter, defaultdict
from hashlib import sha256
from importlib import import_module
from pathlib import Path
from time import monotonic

from quality.baseline import rows, write
from quality.geometry import capture, direction
from source import mesh

LIMIT = .005


def near(a,b):
    """Use the same separating axes as geometry.separation, stopping on the first gap."""
    limit = LIMIT+1e-9
    if any(x-v>limit or u-y>limit for (x,y),(u,v) in zip(a.bounds,b.bounds)):
        return False

    def separated(axis):
        dx,dy,dz = axis
        pa = [x*dx+y*dy+z*dz for x,y,z in a.points]
        pb = [x*dx+y*dy+z*dz for x,y,z in b.points]
        return min(pa)-max(pb)>limit or min(pb)-max(pa)>limit

    seen = a.normals | b.normals
    if any(separated(normal) for normal in seen):
        return False
    for edge in a.edges:
        for other in b.edges:
            axis = direction(mesh.cross(edge,other))
            if axis is None or axis in seen or (-axis[0],-axis[1],-axis[2]) in seen:
                continue
            if separated(axis):
                return False
            seen.add(axis)
    return True


def islands(parts):
    """Only test overlapping bounding boxes. Skip already connected pairs."""
    parent = list(range(len(parts)))

    def root(i):
        while parent[i]!=i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    order = sorted(range(len(parts)),key=lambda i:parts[i].bounds[0][0])
    for pos,i in enumerate(order):
        a = parts[i]
        for j in order[pos+1:]:
            b = parts[j]
            if b.bounds[0][0] > a.bounds[0][1]+LIMIT+1e-9:
                break
            u,v = root(i),root(j)
            if u!=v and near(a,b):
                parent[v] = u
    groups = defaultdict(list)
    for i in range(len(parts)):
        groups[root(i)].append(i)
    return sorted(groups.values(), key=lambda g:(-len(g),g[0]))


def result(parts):
    if not parts:
        raise ValueError("Empty model")
    groups = islands(parts)
    flags = {p.name:sorted(p.defects) for p in parts if p.defects}
    bounds = {p.name:p.bounds for p in parts} if len(groups)>1 else {}
    # A floating group has no ground contact. This prioritizes review only.
    floor = min(p.bounds[2][0] for p in parts)
    elevated = [g for g in groups if min(parts[i].bounds[2][0] for i in g)>floor+LIMIT]
    return dict(parts=len(parts),groups=groups,flags=flags,bounds_xyz_author_m=bounds,elevated=elevated,
                state="review" if len(groups)>1 or flags else "connected")


def trace(pack, records):
    module = import_module("source."+("market" if pack=="cinderfair" else pack))
    if pack=="wayside":
        functions = {name:item[0] for name,item in module.recipes.items()}
    else:
        functions = {fn.__name__:fn for fn in module.items}
    for key,r in records.items():
        try:
            slug = r["subcategory"]
            parts = capture(functions[slug])
            if pack=="couriers":
                from tools.courier_pilot import export_character
                mesh.faces.clear()
                data=export_character(slug)
            else:
                data,_,_ = mesh.export(slug)
            digest = sha256(data).hexdigest()
            if data!=Path(r["file"]).read_bytes() or digest!=r["sha256"]:
                raise ValueError("Export differs from committed GLB")
            yield key,dict(result(parts),sha256=digest)
        except Exception as exc:
            yield key,dict(state="error",reason=f"{type(exc).__name__} {exc}")
        finally:
            mesh.faces.clear()


def one_pack(job):
    import traceback
    name,records = job
    palette = mesh.palette[:]
    start = monotonic()
    try:
        entries = dict(trace(name,records))
    except Exception as exc:
        traceback.print_exc(limit=2)
        entries = {k:dict(state="error",reason=f"{type(exc).__name__} {exc}") for k in records}
    finally:
        mesh.faces.clear()
        mesh.palette[:] = palette
    return name,entries,monotonic()-start


def main():
    grouped = defaultdict(dict)
    for pack,key,r in rows():
        if r["file"].endswith(".glb"):
            if not pack.isascii() or not pack.isidentifier():
                raise ValueError(pack)
            grouped[pack][key] = r
    from concurrent.futures import ProcessPoolExecutor
    import os
    reports = {}
    timings = {}
    with ProcessPoolExecutor(max_workers=min(4,os.cpu_count() or 1)) as pool:
        for n,(name,entries,elapsed) in enumerate(pool.map(one_pack,grouped.items()),1):
            reports.update(entries)
            timings[name] = elapsed
            if n%50==0:
                print("TRACE progress",n,len(reports),flush=True)
    totals = Counter(r["state"] for r in reports.values())
    errors = {k:r["reason"] for k,r in reports.items() if r["state"]=="error"}
    split = [k for k,r in reports.items() if len(r.get("groups",[]))>1]
    flags = Counter(f for r in reports.values() for p in r.get("flags",{}).values() for f in p)
    write("library-components.json",dict(tolerance_m=LIMIT,assets=reports,counts=totals,
                                          disconnected=split,part_flags=flags,seconds=timings))
    print("TRACE totals",dict(totals),len(grouped),"collections",sum(r.get("parts",0) for r in reports.values()))
    print("TRACE slowest",Counter(timings).most_common(5))
    print("TRACE flags",dict(flags))
    print("TRACE errors",Counter(errors.values()).most_common(10),list(errors.items())[:15])
    elevated = [k for k in split if reports[k]["elevated"]]
    print("TRACE elevated group candidates",len(elevated))
    for key in elevated:
        entry = reports[key]
        print("ELEVATED",key,[(len(g),g[0]) for g in entry["elevated"]][:8])
    print("TRACE splits",len(split),split[:45])
    if errors or not reports or len(reports)!=sum(map(len,grouped.values())):
        raise SystemExit("Incomplete component tracing")


if __name__=="__main__":
    main()

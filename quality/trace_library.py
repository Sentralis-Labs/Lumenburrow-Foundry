"""Trace exported recipe pieces, independent of the named attachment fixtures."""
from collections import Counter, defaultdict
from hashlib import sha256
from importlib import import_module
from pathlib import Path
from time import monotonic

from quality.baseline import rows, write
from quality.geometry import capture, separation
from source import mesh

LIMIT = .005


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
            if u!=v and separation(a,b,LIMIT)<=LIMIT+1e-9:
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
    return dict(parts=len(parts),groups=groups,flags=flags,bounds_xyz_author_m=bounds,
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
            data,_,_ = mesh.export(slug)
            digest = sha256(data).hexdigest()
            if data!=Path(r["file"]).read_bytes() or digest!=r["sha256"]:
                raise ValueError("Export differs from committed GLB")
            yield key,dict(result(parts),sha256=digest)
        except Exception as exc:
            yield key,dict(state="error",reason=f"{type(exc).__name__} {exc}")
        finally:
            mesh.faces.clear()


def main():
    grouped = defaultdict(dict)
    for pack,key,r in rows():
        if r["file"].endswith(".glb"):
            if not pack.isascii() or not pack.isidentifier():
                raise ValueError(pack)
            grouped[pack][key] = r
    palette = mesh.palette[:]
    reports = {}
    timings = {}
    for name,records in grouped.items():
        start = monotonic()
        try:
            reports.update(trace(name,records))
        except Exception as exc:
            for key in records:
                reports[key] = dict(state="error",reason=f"{type(exc).__name__} {exc}")
        finally:
            mesh.faces.clear()
            mesh.palette[:] = palette
        timings[name] = monotonic()-start
    totals = Counter(r["state"] for r in reports.values())
    errors = {k:r["reason"] for k,r in reports.items() if r["state"]=="error"}
    split = [k for k,r in reports.items() if len(r.get("groups",[]))>1]
    flags = Counter(f for r in reports.values() for p in r.get("flags",{}).values() for f in p)
    write("library-components.json",dict(tolerance_m=LIMIT,assets=reports,counts=totals,
                                          disconnected=split,part_flags=flags,seconds=timings))
    print("TRACE totals",dict(totals),len(grouped),"collections",sum(r.get("parts",0) for r in reports.values()))
    print("TRACE flags",dict(flags))
    print("TRACE errors",list(errors.items())[:15])
    print("TRACE splits",len(split),split[:45])
    if errors or not reports or len(reports)!=sum(map(len,grouped.values())):
        raise SystemExit("Incomplete component tracing")


if __name__=="__main__":
    main()

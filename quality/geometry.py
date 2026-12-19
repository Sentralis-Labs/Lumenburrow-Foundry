"""Audit convex recipe parts before mesh.export clears the face list."""
from dataclasses import dataclass
from itertools import combinations, product
from math import dist, hypot, isfinite
from unittest.mock import patch

from source import mesh


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))


def span(points, axis):
    values = [dot(p, axis) for p in points]
    return min(values), max(values)


def direction(v):
    if hypot(*v) <= 1e-12:
        return None
    n = mesh.unit(v)
    return tuple(round(x, 10) for x in n)


@dataclass
class Part:
    name: str
    faces: list

    def __post_init__(self):
        self.points = sorted({tuple(p) for f in self.faces for p in f})
        if not self.points or any(len(p)!=3 or not all(map(isfinite,p)) for p in self.points):
            raise ValueError(f"{self.name}: invalid coordinates")
        self.bounds = [(min(axis), max(axis)) for axis in zip(*self.points)]
        if any(hi <= lo for lo,hi in self.bounds):
            raise ValueError(f"{self.name}: zero dimension")
        self.normals, self.edges = set(), set()
        self.defects = set()
        center = tuple(sum(axis)/len(axis) for axis in zip(*self.points))
        seen = set()
        for face in self.faces:
            key = tuple(sorted(face))
            if key in seen:
                self.defects.add("duplicate face")
            seen.add(key)
            for a,b in zip(face, face[1:]+face[:1]):
                if dist(a,b) < .00001:
                    self.defects.add("short edge")
                self.edges.add(direction(mesh.sub(b,a)))
            a = face[0]
            for b,c in zip(face[1:], face[2:]):
                n = direction(mesh.cross(mesh.sub(b,a),mesh.sub(c,a)))
                if not n:
                    self.defects.add("zero area")
                    continue
                self.normals.add(n)
                if dot(n,mesh.sub(a,center)) < -1e-7:
                    self.defects.add("inward face or concavity")
        self.edges.discard(None)


def separation(a, b, tolerance):
    """Largest separating-axis gap, not Euclidean distance for oblique edges."""
    gap = max(max(x-v,u-y) for (x,y),(u,v) in zip(a.bounds,b.bounds))
    if gap > tolerance + 1e-9:
        return gap
    axes = a.normals | b.normals
    axes.update(direction(mesh.cross(e,f)) for e,f in product(a.edges,b.edges))
    for axis in axes - {None}:
        lo, hi = span(a.points, axis)
        low, high = span(b.points, axis)
        gap = max(gap, lo-high, low-hi)
    return gap


def audit(parts, root, attachments=(), independent=(), tolerance=.005):
    by_name = {p.name:p for p in parts}
    if (not isfinite(tolerance) or tolerance < 0 or len(by_name)!=len(parts)
            or not {root,*independent} <= by_name.keys()):
        raise ValueError("Invalid part names or tolerance")
    graph = {n:set() for n in by_name}
    results = []
    for p in parts:
        results.extend(dict(component=p.name, issue=d) for d in sorted(p.defects))
    for a,b in combinations(parts,2):
        if separation(a,b,tolerance) <= tolerance+1e-9:
            graph[a.name].add(b.name)
            graph[b.name].add(a.name)
    pending, reached = [root,*independent], set()
    while pending:
        name = pending.pop()
        if name not in reached:
            reached.add(name)
            pending.extend(sorted(graph[name]))
    for name in sorted(graph.keys()-reached):
        results.append(dict(component=name, issue="unsupported", limit_m=tolerance))
    for name, target, limit in attachments:
        if not isfinite(limit) or limit < 0 or name==target:
            raise ValueError("Invalid attachment")
        gap = separation(by_name[name],by_name[target],limit)
        if gap > limit+1e-9:
            results.append(dict(component=name, target=target, issue="detached",
                                gap_lower_bound_m=gap, limit_m=limit))
    return results


def direct_groups(faces):
    """Group direct polygons by shared exported edges, including closed ring seams."""
    edges = {}
    adjacent = [set() for _ in faces]
    for i,face in enumerate(faces):
        points = [tuple(round(x,5) for x in p) for p in face]
        for a,b in zip(points,points[1:]+points[:1]):
            if a==b:
                continue
            other = edges.setdefault(tuple(sorted((a,b))),i)
            adjacent[i].add(other)
            adjacent[other].add(i)
    seen = set()
    for i in range(len(faces)):
        if i in seen:
            continue
        group = set()
        stack = [i]
        while stack:
            j = stack.pop()
            if j in seen:
                continue
            seen.add(j)
            group.add(j)
            stack.extend(adjacent[j]-seen)
        yield [faces[j] for j in sorted(group)]


def capture(recipe):
    traced = set()
    parts = []
    loft = mesh.loft

    def trace(rings, color):
        pos = len(mesh.faces)
        loft(rings, color)
        traced.update(range(pos,len(mesh.faces)))
        parts.append(Part(f"part-{len(parts)}", [f for f,_ in mesh.faces[pos:]]))

    if mesh.faces:
        raise ValueError("Capture requires an empty mesh")
    with patch.object(mesh, "loft", trace), patch.dict(
            recipe.__globals__, {k:trace for k,v in recipe.__globals__.items() if v is loft}):
        recipe()
    raw = [f for i,(f,_) in enumerate(mesh.faces) if i not in traced]
    for group in direct_groups(raw):
        parts.append(Part(f"part-{len(parts)}",group))
    if sum(len(p.faces) for p in parts)!=len(mesh.faces):
        raise ValueError("Untraced recipe faces")
    return parts


# Explicit recipe order is part of each fixture. Require review on a part-count change.
CONTRACTS = {
    "bench": (9, {3:"left_trestle",7:"right_trestle",8:"stretcher"},
              [("left_trestle","stretcher"),("right_trestle","stretcher")]),
    "canopy": (94, {0:"front_left",4:"rear_left",8:"front_beam",11:"front_right",
                    15:"rear_right",19:"rear_beam",55:"front_slope",59:"rear_slope"},
               [("front_beam","front_slope"),("rear_beam","rear_slope"),
                ("front_left","front_beam"),("front_right","front_beam"),
                ("rear_left","rear_beam"),("rear_right","rear_beam")]),
    "barrel": (7, {0:"body",5:"lid",6:"bung"},
               [("body","lid"),("lid","bung")]),
    "fence": (9, {0:"left",2:"left_cap",3:"right",5:"right_cap",6:"low",7:"high",8:"brace"},
              [("left","left_cap"),("right","right_cap"),("low","left"),("low","right"),
               ("high","left"),("high","right"),("brace","high"),("brace","low")]),
    "jug": (8, {0:"clay",5:"grip_top",6:"elbow",7:"grip_bottom"},
            [("clay","grip_top"),("grip_top","elbow"),("elbow","grip_bottom"),("grip_bottom","clay")]),
    "handcart": (67, {6:"axle",25:"left_hub",26:"left_cap",55:"right_hub",56:"right_cap"},
                 [("axle","left_hub"),("axle","right_hub"),("left_hub","left_cap"),
                  ("right_hub","right_cap")]),
}


def contract(slug,parts):
    count,names,pairs = CONTRACTS[slug]
    if len(parts)!=count:
        raise ValueError(f"Review {slug} part order")
    for i,name in names.items():
        parts[i].name = name
    return [(a,b,.001) for a,b in pairs]


def contact_report(slug,parts):
    pairs = contract(slug,parts)
    index = {p.name:p for p in parts}
    measured = [dict(component=a,target=b,limit_m=t,
                     gap_lower_bound_m=separation(index[a],index[b],t)) for a,b,t in pairs]
    return dict(parts=len(parts),contacts=measured,
                advisory=audit(parts,parts[0].name,attachments=pairs))


def main():
    from pathlib import Path
    from quality.baseline import write
    from source import oakrest, timbercross
    reports = {}
    for pack in (oakrest,timbercross):
        name = pack.__name__.split(".")[-1]
        for fn in pack.items:
            slug = fn.__name__
            parts = capture(fn)
            data, _, _ = mesh.export(slug)
            if data != Path(f"portable/{name}/{slug}.glb").read_bytes():
                raise ValueError(f"Capture changed {name}.{slug}")
            findings = audit(parts, parts[0].name)
            reports[name+"."+slug] = dict(parts=len(parts), advisory=findings)
    from source import market
    for slug in CONTRACTS:
        parts = capture(getattr(market,slug))
        data, _, _ = mesh.export(slug)
        if data!=Path(f"portable/{slug}.glb").read_bytes():
            raise ValueError(f"Capture changed cinderfair.{slug}")
        reports["cinderfair."+slug] = contact_report(slug,parts)
    print("QUALITY Cinderfair named contacts",sum(len(r.get("contacts",[])) for r in reports.values()))
    write("components.json", reports)
    print("QUALITY component advisories", {k:len(v["advisory"]) for k,v in reports.items()})


if __name__ == "__main__":
    main()

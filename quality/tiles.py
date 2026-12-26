"""Compare actual RGBA borders only for declared compatible pairs."""
from collections import defaultdict
from itertools import product

from quality.visual import borders, open_image


CARDINAL = set("cragroute driftlane riftspill towbank mazeglen peatwalk brinetrace "
               "mintpool kerbline mudrun floodstep leafroad".split())
CORNERS = {"shellbay","grottofen","nacreway"}
FREE = {"stonecourt", "abbeyclay", "loomtrim", "decksteel", "calcirock"}
SPECIAL = {"loomfloor":196, "russetrow":178, **dict.fromkeys(FREE, 512)}


def labels(pack, i, record):
    # Clockwise sides, each sampled in increasing screen coordinate order.
    if pack in CARDINAL:
        return tuple((i >> j)&1 for j in range(4))
    if pack in CORNERS or pack=="frostpass":
        a,b,c,d = record["corners"] if pack=="frostpass" else [(i >> j)&1 for j in range(4)]
        return (a,b),(b,c),(d,c),(a,d)
    if pack in FREE:
        return (0,0,0,0)
    if pack in ("loomfloor","russetrow"):
        x,y = (i%3,i//3) if i<9 else (1,1)
        sides = (x+1 if y>0 else 0, y+1 if x<2 else 0,
                 x+1 if y<2 else 0, y+1 if x>0 else 0)
        if pack=="loomfloor":
            return sides if i<10 else (0,0,0,0)
        # Outer roof ends never connect to other outer ends.
        return tuple(v or -(j+1) for j,v in enumerate(sides))
    raise ValueError(f"Unregistered tile layout {pack}")


def verify(pack, members):
    expected = 256 if pack in CARDINAL else 128 if pack in CORNERS else SPECIAL.get(pack)
    if expected and (len(members)!=16 or {r["region"][0] for _,r in members}!=set(range(0,512,32))):
        raise ValueError(f"{pack}: require 16 distinct tile columns")
    items = {}
    for key,r in members:
        index = r["region"][0]//32
        if r["anchor"]!=[16,16] or r["region"]!=[32*index,0,32,32]:
            raise ValueError(f"{key}: unexpected grid or anchor")
        items[key] = (labels(pack,index,r), list(borders(open_image(r["file"])).values()))
    matches = {k:0 for k in items}
    errors = defaultdict(list)
    count = 0
    for a,b in product(items, repeat=2):
        for side, opposite in ((1,3),(2,0)):
            if items[a][0][side]!=items[b][0][opposite]:
                continue
            count += 1
            for k in {a,b}:
                matches[k]+=1
                if items[a][1][side]!=items[b][1][opposite]:
                    errors[k].append([a,b,"NESW"[side]])
    if (expected and count!=expected) or not all(matches.values()):
        raise ValueError(f"{pack}: incomplete tile contract ({count} joins)")
    return count, {k:dict(joins=n, mismatches=errors[k]) for k,n in matches.items()}


def groups(records):
    by_pack = defaultdict(list)
    for pack,key,r in records:
        if pack in CARDINAL | CORNERS | SPECIAL.keys() | {"frostpass"}:
            by_pack[pack].append((key,r))
    checks = {}
    for pack,members in sorted(by_pack.items()):
        count,checked = verify(pack,members)
        print("TILES",pack,count)
        checks.update(checked)
    return checks

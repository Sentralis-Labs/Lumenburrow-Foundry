"""Oldroad. Hand-directed 32 px terrain with rotatable N/E/S/W ports."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from math import hypot
from random import Random

out = Path("build/oldroad")
out.mkdir(parents=True,exist_ok=True)
ports = {"meadow":"","track":"NS","bend":"NE","fork":"NEW","crossing":"NESW","turnout":"N","steps":"NS","pond":""}
atlas = Image.new("RGBA",(256,32))
records = {}
ink, light = "#223431","#fff2ca"
grass = "#83ac59"
edges = {}
for i,(name,openings) in enumerate(ports.items()):
    cell = Image.new("RGBA",(32,32),grass)
    pen = ImageDraw.Draw(cell)
    rng = Random(370+i)
    for y in range(32):
        for x in range(32):
            a,b = x-15.5,y-15.5
            d = min((hypot(a,max(b,0)) if p=="N" else hypot(a,min(b,0)) if p=="S" else
                     hypot(b,min(a,0)) if p=="E" else hypot(b,max(a,0)) for p in openings),default=99)
            if name == "bend":
                d = abs(hypot(31-x,y)-15.5)
            if d<8:
                color = "#68894c" if d>=7 else "#af733e" if d>=6 else "#efbe73"
                pen.point((x,y),color)
    for _ in range(42):
        x,y = rng.randrange(2,29),rng.randrange(2,29)
        color = cell.getpixel((x,y))[:3]
        if color == (131,172,89):
            pen.line((x,y,x+1,y),rng.choice(["#aacc65","#639148"]))
        if color == (239,190,115):
            pen.line((x,y,x+1,y),rng.choice(["#ffda90","#dc9f5a"]))
    if name == "meadow":
        for x,y in [(7,11),(12,16),(24,26)]:
            pen.line((x-2,y-1,x,y+1,x+2,y-2),"#386f46")
            pen.rectangle((x-1,y-3,x+1,y-2),"#ffe286")
            pen.point((x,y-3),"#fffbd8")
    if name == "steps":
        for j in range(4):
            x,y = 10+(j%2)*2,2+j*7
            pen.rounded_rectangle((x,y,x+9,y+5),radius=2,fill="#715242")
            pen.rounded_rectangle((x,y,x+9,y+4),radius=2,fill="#aaa991")
            pen.line((x+2,y,x+7,y),"#ede2ba")
    if name == "pond":
        for j,c in enumerate(("#5b834d","#c5be74","#286978","#409797")):
            pen.ellipse((3+j,5+j,28-j,26-j),fill=c)
        for x,y in [(9,16),(16,11),(14,20)]:
            pen.line((x,y,x+4,y),"#98dedd")
        pen.ellipse((18,14,23,18),fill="#abc95a")
        pen.rectangle((19,13,21,14),fill="#ffead2")
    for side,coords in zip("NESW", [[(k,0) for k in range(32)],[(31,k) for k in range(32)],
                                    [(k,31) for k in range(32)],[(0,k) for k in range(32)]]):
        pixels = [cell.getpixel(xy) for xy in coords]
        assert pixels == pixels[::-1] == edges.setdefault(side in openings,pixels), (name,side)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["oldroad."+name] = dict(
        name=name.title(), description=f"Pixel-art {name} terrain tile",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="terrain", ports=openings, subcategory=name, tags=["road","ground","tile",name],
        theme=["medieval","travel"], file=f"portable/oldroad/{name}.png",
        preview=f"portable/oldroad/{name}.png", version="0.1.0", style="pixel-art",
        source="source/oldroad.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge continuity and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"oldroad.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")

# Each connected route is drawn once. Resolve turns without exporting rotated copies.
paths = [[(1,1),(2,1),(3,1),(4,1),(5,1),(6,1),(6,2),(6,3),(6,4),(5,4),(4,4),(3,4),(2,4),(1,4),(1,3),(1,2),(1,1)],
         [(3,0),(3,1),(3,2),(3,3),(3,4),(3,5)],[(6,3),(5,3)]]
links = {}
for path in paths:
    for a,b in zip(path,path[1:]):
        k = [(0,-1),(1,0),(0,1),(-1,0)].index((b[0]-a[0],b[1]-a[1]))
        links.setdefault(a,set()).add(k)
        links.setdefault(b,set()).add((k+2)%4)
demo = Image.new("RGBA",(256,192))
cells = []
for y in range(6):
    for x in range(8):
        required = links.get((x,y),set())
        index,turn = next((i,t) for i,v in enumerate(ports.values()) for t in range(4)
                          if {("NESW".index(d)+t)%4 for d in v} == required)
        if index == 0: turn = (x*3+y+x*y)%4
        if (x,y) in [(1,2),(4,4)]: index = 6
        if (x,y) == (4,2): index = 7
        tile = atlas.crop((32*index,0,32*index+32,32)).rotate(-90*turn)
        demo.paste(tile,(32*x,32*y))
        cells.append([index,turn])
assert set(i for i,t in cells) == set(range(8))
(out/"map.json").write_text(json.dumps(cells))
demo.save(out/"reference.png")
sheet=Image.new("RGB",(1360,720),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((32,20),"Oldroad    /    Meadow paths     •     32 px    /    v0.1.0    /    CC0 1.0",fill=light,font=font)
sheet.paste(demo.resize((768,576),Image.Resampling.NEAREST),(32,90))
for i,key in enumerate(ports):
    x,y=840+i%2*254,90+i//2*148
    cell=atlas.crop((32*i,0,32*i+32,32))
    sheet.paste(cell.resize((116,116),Image.Resampling.NEAREST),(x,y))
    pen.text((x+125,y+40),key.title(),font=font,fill=light)
sheet.save(out/"oldroad-v0.1.0-contact-sheet.png")

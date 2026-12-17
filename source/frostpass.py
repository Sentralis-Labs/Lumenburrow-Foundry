"""Frostpass. Vertex-matched alpine snow and slate. NW, NE, SE, SW bits."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from random import Random

out = Path("build/frostpass")
out.mkdir(parents=True,exist_ok=True)
ports = {"slate":0,"spur":1,"shelf":3,"saddle":5,"hollow":7,"snow":15,"cairn":0,"fir":15}
atlas = Image.new("RGBA",(256,32))
records = {}
ink, light = "#1d2941","#ffdf98"
for i,(name,mask) in enumerate(ports.items()):
    cell = Image.new("RGBA",(32,32))
    pen = ImageDraw.Draw(cell)
    rng = Random(80+i)
    corners = [(mask >> bit)&1 for bit in range(4)]
    for y in range(32):
        for x in range(32):
            weights = [(31-x)*(31-y),x*(31-y),x*y,(31-x)*y]
            v = sum(w*b for w,b in zip(weights,corners))
            if x not in (0,31) and y not in (0,31):
                v += 9*((x//3+3*(y//4))%5-2)
            c = ("#515a78" if v<295 else "#37425e" if v<351 else "#7488aa" if v<416 else
                 "#94bdd4" if v<490 else "#f6ffff" if v<562 else "#d5edf6")
            pen.point((x,y),c)
    for j in range(39):
        x,y = rng.randrange(2,27),rng.randrange(2,29)
        c = cell.getpixel((x,y))[:3]
        if c == (81,90,120):
            pen.line((x,y,x+2,y),"#6e7490")
            pen.point((x,y+1),"#35445c")
        if c == (213,237,246):
            pen.line((x,y,x+2,y),rng.choice(["#c1dbee","#f7ffff"]))
    if name=="fir":
        pen.ellipse((6,22,27,28),fill="#94bdd4")
        pen.rectangle((14,17,17,26),fill=ink)
        for y,w in [(23,11),(17,9),(12,6)]:
            pen.polygon([(16,y-w-4),(16-w,y),(16,y+2),(16+w,y)],fill=ink)
            pen.polygon([(16,y-w-3),(17-w,y-2),(16,y),(15+w,y-2)],fill="#1b777b")
            pen.polygon([(16,y-w-3),(19-w,y-4),(16,y-2),(13+w,y-4)],fill="#f6ffff")
    if name=="cairn":
        pen.ellipse((3,22,28,28),fill="#35445c")
        for y,w in [(22,11),(17,8),(12,5),(7,3)]:
            pen.polygon([(16-w,y),(19-w,y-4),(15+w,y-5),(17+w,y),(13,y+2)],fill=ink)
            pen.polygon([(17-w,y-1),(19-w,y-4),(15+w,y-4),(14+w,y-1)],fill="#abb5bf")
            pen.line((19-w,y-4,14+w,y-4),"#fff0c2")
        pen.rectangle((13,14,19,16),fill="#ff9135")
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["frostpass."+name] = dict(
        name=name.title(), description=f"Pixel-art {name} terrain tile",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="terrain", corners=corners, subcategory=name, tags=["mountain","trail","tile",name],
        theme=["alpine","winter"], file=f"portable/frostpass/{name}.png",
        preview=f"portable/frostpass/{name}.png", version="0.1.0", style="pixel-art",
        source="source/frostpass.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge continuity and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"frostpass.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")

grid = [
    "111111111",
    "111100111",
    "110001111",
    "000100000",
    "111000010",
    "111111111",
    "111111111",
]
demo = Image.new("RGBA",(256,192))
cells = []
for y in range(6):
    for x in range(8):
        m = sum(int(grid[y+dy][x+dx])<<j for j,(dx,dy) in enumerate([(0,0),(1,0),(1,1),(0,1)]))
        index,turn = next((i,t) for i,v in enumerate(ports.values()) for t in range(4)
                          if ((v<<t)|(v>>(4-t)))&15 == m)
        if index==0 and x==4: index=6
        if index==5 and (x+2*y)%3==0: index=7
        tile=atlas.crop((32*index,0,32*index+32,32)).rotate(-90*turn)
        if x:
            assert all(tile.getpixel((0,k))==demo.getpixel((32*x-1,32*y+k)) for k in range(32))
        if y:
            assert all(tile.getpixel((k,0))==demo.getpixel((32*x+k,32*y-1)) for k in range(32))
        demo.paste(tile,(x*32,y*32))
        cells.append([index,turn])
assert set(i for i,t in cells) == set(range(8))
(out/"map.json").write_text(json.dumps(cells))
demo.save(out/"reference.png")
sheet=Image.new("RGB",(1360,720),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((32,20),"Frostpass    /    Alpine trail     •     32 px    /    v0.1.0    /    CC0 1.0",fill=light,font=font)
sheet.paste(demo.resize((768,576),Image.Resampling.NEAREST),(32,90))
for i,key in enumerate(ports):
    x,y=840+i%2*254,90+i//2*148
    cell=atlas.crop((32*i,0,32*i+32,32))
    sheet.paste(cell.resize((116,116),Image.Resampling.NEAREST),(x,y))
    pen.text((x+125,y+40),key.title(),font=font,fill=light)
sheet.save(out/"frostpass-v0.1.0-contact-sheet.png")

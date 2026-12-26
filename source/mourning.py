"""Draw sixteen mourning sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/mourning")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["votive","effigy","canopy","beacon","tablet","urn","spire","keeper","lancer","clerk","bearer","mourner","torch","wreath","scroll","feather"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,soil,wood,cream,sun,pink,red,berry,sage,moss,teal,plum="#452130","#6e3741","#b66845","#ffe8b8","#ffb834","#ff9696","#e84455","#941c4b","#95b545","#438660","#2a5856","#894168"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ash,stone,black,gilt,petal,ivy="#ada5aa","#696477","#252034","#e4a952","#e04364","#438c80"
    def flame(f):
        from math import sin,cos,pi
        x,y=round(3*cos(f*pi/4)),round(2*sin(f*pi/4))
        oval(5,21,22,7,stone)
        rect(10,14,12,10,gilt)
        rect(11,15,7,8,cream)
        poly([(11,13),(16+x,5+y),(20,12),(17,16),(13,15)],petal)
        oval(14,10,4,6,sun)
    def tomb():
        rect(4,18,24,9,stone)
        rect(3,16,26,4,ash)
        for x in range(6,27,4):rect(x,21,2,5,black)
    def watcher(c):
        poly([(6,27),(12,12),(20,12),(26,27)],c)
        oval(10,4,12,12,ash)
        rect(11,9,10,3,black)
        for x in (13,17):rect(x,9,2,2,gilt)
        rect(6,26,20,2,ash)
    if name=="votive":flame(0)
    elif name=="effigy":
        tomb()
        oval(5,9,8,8,cream)
        rect(12,11,14,5,ash)
        rect(11,12,10,2,gilt)
    elif name=="canopy":
        tomb()
        for x in (6,23):rect(x,8,3,10,stone)
        line([(5,9),(16,4),(26,9)],ash,3)
        rect(13,12,6,5,gilt)
    elif name=="beacon":
        rect(9,23,14,4,ash)
        rect(13,13,6,11,stone)
        rect(10,8,12,8,gilt)
        poly([(7,8),(16,3),(25,8)],ash)
        rect(14,9,4,6,cream)
    elif name=="tablet":
        rect(6,23,20,5,stone)
        rect(9,11,14,13,black)
        line([(8,12),(16,4),(23,12)],stone,3)
        for y in (14,17,20):rect(12,y,8,1,gilt)
    elif name=="urn":
        for x in (4,18):oval(x,10,10,10,gilt)
        oval(8,9,16,15,stone)
        rect(10,7,12,4,black)
        rect(11,23,10,4,black)
        oval(14,4,4,5,gilt)
    elif name=="spire":
        poly([(8,24),(16,3),(24,24)],stone)
        poly([(8,24),(16,3),(16,24)],black)
        for j in range(3):rect(8-j*2,22+j*2,16+j*4,2,ash if j%2 else stone)
    elif name=="keeper":
        watcher(stone)
        poly([(10,22),(14,15),(18,15),(22,22)],gilt)
        rect(15,22,3,2,cream)
    elif name=="lancer":
        watcher(berry)
        rect(5,7,2,21,stone)
        poly([(3,9),(6,3),(9,9)],gilt)
        for x in (10,19):rect(x,3,3,5,stone)
    elif name=="clerk":
        watcher(plum)
        rect(6,15,20,8,cream)
        rect(15,15,2,8,gilt)
        for x in (8,18):rect(x,17,5,2,ash)
    elif name=="bearer":
        watcher(stone)
        oval(9,13,15,15,black)
        oval(11,15,11,11,petal)
        oval(14,18,5,5,gilt)
    elif name=="mourner":
        for s in (-1,1):poly([(16,18),(16+s*13,5),(16+s*10,23)],ash)
        watcher(ivy)
    elif name=="torch":
        watcher(stone)
        rect(23,12,3,14,gilt)
        oval(21,5,7,10,petal)
        rect(23,9,3,6,sun)
    elif name=="wreath":
        from math import cos,sin,pi
        for j in range(12):oval(12+round(9*cos(j*pi/6)),12+round(9*sin(j*pi/6)),7,7,petal if j%3==0 else ivy)
    elif name=="scroll":
        rect(8,6,16,20,ash)
        for y in (5,24):rect(5,y,22,4,stone)
        for y in (12,15,18):rect(11,y,10,1,black)
    else:
        poly([(5,26),(12,9),(25,4),(23,17)],ivy)
        line([(5,27),(23,7)],black)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["mourning."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["mausoleum","gothic","memorial",name],
        theme=["mausoleum","gothic"], file=f"portable/mourning/{name}.png",
        preview=f"portable/mourning/{name}.png", version="0.1.0", style="pixel-art",
        source="source/mourning.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flickering=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    flame(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'votive.png').tobytes()
    unique.add(cell.tobytes())
    flickering.paste(cell,(32*frame,0))
assert len(unique)==8
flickering.save(out/"flickering.png")
records["mourning.votive"]["animations"]={"flame":dict(file="portable/mourning/flickering.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"mourning.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Mausoleum Memorial Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"mourning-v0.1.0-contact-sheet.png")

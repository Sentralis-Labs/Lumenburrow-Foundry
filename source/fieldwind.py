"""Draw sixteen fieldwind sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/fieldwind")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["windsock","hangar","beacon","landing","bend","center","bush","crop","twin","biplane","floatplane","glider","fuel","chocks","headset","taxi"]):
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
    night,steel,trim,turf,canopy,slate="#273448","#70869b","#ff633b","#8aad4a","#53aec3","#516070"
    def breeze(f):
        rect(6,5,2,21,slate)
        rect(3,25,9,4,night)
        oval(5,3,4,4,sun)
        for i in range(19):
            from math import sin,pi
            y=round(7+i*.215+i*.241*sin(f*pi/4-i*.163))
            rect(8+i,y,1,9-i//3,trim if i//4%2==0 else cream)
    if name=="windsock": breeze(0)
    elif name=="hangar":
        rect(3,6,26,21,steel)
        rect(6,10,20,17,night)
        rect(3,4,26,5,red)
        for x in (8,14,20): rect(x,12,4,4,canopy)
        rect(6,23,20,4,slate)
    elif name=="beacon":
        for x in (10,20): line([(x,9),(x+(x-15)//2,27)],red,3)
        for y in (12,18,24): rect(8,y,16,2,steel)
        rect(8,5,16,6,night)
        rect(6,6,5,4,sun)
        rect(21,6,5,4,turf)
    elif name in ("landing","bend","center"):
        rect(4,3,24,26,turf)
        rect(8,3,16,26,slate)
        if name=="landing":
            for x in (9,13,17,21): rect(x,8,2,16,cream)
        elif name=="center":
            for y in (5,14,23): rect(15,y,2,5,cream)
        else:
            line([(14,3),(14,13),(17,18),(22,22)],sun,3)
    elif name in ("bush","crop","twin","biplane","floatplane","glider"):
        k=["bush","crop","twin","biplane","floatplane","glider"].index(name)
        c=[red,sun,steel,trim,canopy,cream][k]
        if k==4:
            for x in (8,21): rect(x,6,3,18,steel)
        rect(9,23,14,3,c)
        oval(12,4,8,24,c)
        rect(3,10,26,[6,5,6,4,5,3][k],c)
        for x in (3,26): rect(x,10,3,4,night)
        oval(14,8,4,6,night)
        rect(15,9,2,3,sky)
        if k==2:
            for x in (7,22):
                rect(x,7,3,11,canopy)
                rect(x-2,6,7,2,steel)
        elif k==5:
            rect(6,10,20,1,trim)
            rect(15,24,2,5,red)
        else:
            rect(10,3,12,2,night)
            rect(15,2,2,4,trim)
        if k==1:
            rect(4,16,24,1,night)
            for x in range(5,28,4): rect(x,17,1,3,canopy)
        if k==3:
            rect(5,15,22,4,red)
            for x in (7,23): rect(x,12,2,5,steel)
        if k==0:
            for x in (9,21): oval(x,14,3,6,night)
    elif name=="fuel":
        rect(5,11,22,17,red)
        rect(7,6,6,7,night)
        rect(15,6,10,6,trim)
        rect(17,8,6,3,(0,0,0,0))
        line([(10,14),(21,25)],wood,3)
        line([(21,14),(10,25)],wood,3)
    elif name=="chocks":
        for x in (3,17):
            poly([(x,22),(x+5,9),(x+11,9),(x+11,22)],sun)
            line([(x+3,20),(x+7,12)],night,2)
        line([(11,20),(14,26),(21,21)],wood)
    elif name=="headset":
        oval(4,4,24,22,night)
        oval(7,7,18,18,(0,0,0,0))
        for x in (3,22): rect(x,13,7,11,turf)
        line([(23,19),(20,26),(14,26)],slate)
        rect(11,25,6,4,night)
    else:
        for x in (6,22): rect(x,19,4,9,steel)
        rect(3,7,26,15,night)
        rect(5,9,22,11,sun)
        line([(8,14),(23,14)],night,3)
        poly([(18,10),(25,14),(18,19)],night)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["fieldwind."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["aviation","rural","airport",name],
        theme=["aviation","rural"], file=f"portable/fieldwind/{name}.png",
        preview=f"portable/fieldwind/{name}.png", version="0.1.0", style="pixel-art",
        source="source/fieldwind.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




gust=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    breeze(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'windsock.png').tobytes()
    unique.add(cell.tobytes())
    gust.paste(cell,(32*frame,0))
assert len(unique)==8
gust.save(out/"gust.png")
records["fieldwind.windsock"]["animations"]={"breeze":dict(file="portable/fieldwind/gust.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"fieldwind.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Rural Airfield Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"fieldwind-v0.1.0-contact-sheet.png")

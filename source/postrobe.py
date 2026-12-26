"""Draw sixteen postrobe sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/postrobe")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["cursor","letter","apple","compass","bee","ribbon","rail","fragile","cold","express","bow","hive","sprout","cap","box","undo"]):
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
    pine,fern,tan,gilt,scarlet,sky="#196057","#8ec354","#af6845","#ffb644","#db4244","#81ded5"
    def select(f):
        from math import cos,sin,pi
        for j in range(8):
            x=14+round(11*cos(j*pi/4))
            y=14+round(11*sin(j*pi/4))
            rect(x,y,4,4,gilt if f==j else pine)
        line([(9,15),(14,20),(22,11)],cream,3)
    if name=="cursor":select(0)
    elif name=="letter":
        for j in range(3):rect(2+j*2,10+j*4,28-j*4,3,gilt)
        rect(7,9,18,14,tan)
        rect(8,10,16,12,cream)
        line([(8,10),(16,16),(23,10)],tan)
        oval(14,14,5,5,scarlet)
    elif name=="apple":
        rect(14,4,3,11,wood)
        oval(16,4,9,5,fern)
        for x in (5,12):oval(x,10,15,17,scarlet)
        rect(9,13,4,3,cream)
    elif name=="compass":
        oval(4,4,24,24,gilt)
        oval(6,6,20,20,pine)
        poly([(21,5),(19,17),(13,14)],scarlet)
        poly([(11,26),(19,17),(13,14)],cream)
        oval(14,14,4,4,gilt)
    elif name=="bee":
        for x in (3,17):oval(x,8,12,13,sky)
        line([(10,4),(16,12),(22,4)],tan)
        oval(10,8,12,19,ink)
        for y in (14,20):rect(10,y,12,3,gilt)
    elif name=="ribbon":
        for x in (7,18):rect(x,14,7,14,scarlet)
        for j in range(8):
            from math import sin,cos,pi
            oval(12+round(7*cos(j*pi/4)),9+round(7*sin(j*pi/4)),8,8,pink)
        oval(9,6,14,14,gilt)
        oval(12,9,8,8,cream)
    elif name=="rail":
        rect(4,14,24,8,pine)
        rect(18,6,10,12,pine)
        rect(20,8,6,5,sky)
        rect(16,5,13,2,gilt)
        rect(7,9,4,6,tan)
        rect(5,8,8,3,gilt)
        for x in (4,12,20):oval(x,20,7,7,gilt)
    elif name=="fragile":
        rect(6,5,20,21,scarlet)
        poly([(10,8),(21,8),(18,15),(13,15)],cream)
        rect(15,14,2,7,cream)
        rect(11,20,10,2,cream)
        rect(3,25,26,3,gilt)
    elif name=="cold":
        oval(4,4,24,24,pine)
        for a,b in [((16,6),(16,25)),((7,11),(24,21)),((7,21),(24,11))]:
            line([a,b],sky)
            for x,y in [a,b]:rect(x-1,y-1,3,3,cream)
    elif name=="express":
        for j in range(3):rect(2+j*2,7+j*5,28-j*4,4,gilt)
        rect(9,8,14,15,scarlet)
        for x in (11,16):line([(x,12),(x+3,15),(x,18)],cream)
    elif name=="bow":
        for x in (3,17):
            oval(x,7,12,13,scarlet)
            oval(x+3,10,6,7,berry)
        poly([(14,14),(19,14),(26,26),(18,23),(16,19),(12,25),(5,26)],scarlet)
        oval(12,12,8,8,pink)
    elif name=="hive":
        for i in range(4):oval(3+i*2,19-i*5,26-4*i,9,gilt if i%2 else tan)
        oval(12,18,8,10,ink)
    elif name=="sprout":
        rect(14,7,3,16,pine)
        oval(5,9,10,6,fern)
        oval(16,4,11,8,fern)
        poly([(6,17),(25,17),(21,27),(10,27)],tan)
        rect(5,16,21,4,gilt)
    elif name=="cap":
        oval(6,6,21,19,pine)
        rect(3,18,24,5,teal)
        rect(6,16,21,3,gilt)
        oval(11,12,6,6,cream)
    elif name=="box":
        rect(5,9,22,17,tan)
        rect(4,7,24,6,gilt)
        rect(14,7,4,19,cream)
    else:
        line([(8,10),(21,10),(26,15),(26,21),(22,25),(10,25)],pine,3)
        poly([(4,10),(13,4),(13,16)],scarlet)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["postrobe."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["postal","equipment","interface",name],
        theme=["postal","equipment"], file=f"portable/postrobe/{name}.png",
        preview=f"portable/postrobe/{name}.png", version="0.1.0", style="pixel-art",
        source="source/postrobe.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




selecting=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    select(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'cursor.png').tobytes()
    unique.add(cell.tobytes())
    selecting.paste(cell,(32*frame,0))
assert len(unique)==8
selecting.save(out/"selecting.png")
records["postrobe.cursor"]["animations"]={"select":dict(file="portable/postrobe/selecting.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"postrobe.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Courier Dressing Room Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"postrobe-v0.1.0-contact-sheet.png")

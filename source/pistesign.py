"""Draw sixteen pistesign sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pistesign")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["skier","goggles","mittens","skis","lift","poles","pass","boots","finish","board","sled","horn","clock","wax","rail","medal"]):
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
    snow,ice,navy,coat,gold,sea="#fcffff","#7ed7f4","#223554","#eb4537","#fca722","#128080"
    def carve(f):
        a=[0,1,2,1,0,-1,-2,-1][f]
        b=[2,1,0,-1,-2,-1,0,1][f]
        for s in (-1,1):
            x=16+s*4+a
            line([(x-b,28),(x+b,20)],sea,2)
            line([(x,23),(16+a,16)],navy,3)
            line([(16+s*6+a,13),(16+s*9+a-b,23)],gold)
            line([(16+a,12),(16+s*6+a,14)],coat,3)
        rect(12+a,10,8,8,coat)
        oval(11+2*a,3,10,9,navy)
        rect(12+2*a,7,8,3,ice)
        rect(14+a,14,4,2,snow)
    if name=="skier": carve(0)
    elif name=="goggles":
        rect(3,12,26,7,navy)
        for x in (5,16):
            oval(x,9,11,14,coat)
            oval(x+1,11,9,9,ice)
            rect(x+3,12,3,3,snow)
    elif name=="mittens":
        for x,y in ((3,9),(16,4)):
            oval(x,y,10,15,coat)
            oval(x+7,y+5,5,7,gold)
            rect(x+1,y+12,8,5,navy)
            rect(x+2,y+13,6,2,ice)
    elif name=="skis":
        for x in (9,18):
            oval(x,3,6,9,sea)
            rect(x,8,6,21,sea)
            rect(x,9,6,4,ice)
            rect(x+1,16,4,8,navy)
            rect(x+1,18,4,2,coat)
    elif name=="lift":
        line([(3,9),(28,3)],navy)
        rect(15,6,3,10,navy)
        rect(7,12,19,16,coat)
        for x in (9,17):rect(x,14,7,8,ice)
        rect(8,24,17,2,gold)
    elif name=="poles":
        for s in (-1,1):
            a,b=16-9*s,16+9*s
            line([(a,4),(b,28)],navy)
            line([(a,4),(a+4*s,10)],coat,4)
            rect(b-3*s-3,24,7,2,sea)
    elif name=="pass":
        rect(7,5,19,23,sea)
        rect(12,7,8,2,snow)
        poly([(9,19),(15,11),(20,19)],ice)
        poly([(15,19),(20,14),(24,19)],snow)
        for x in (10,12,15,16,19,22):rect(x,22,1,4,navy)
    elif name=="boots":
        rect(8,5,11,20,navy)
        oval(9,17,18,10,coat)
        rect(7,25,21,3,navy)
        for i in range(3):rect(9,7+5*i,12,3,gold)
    elif name=="finish":
        for x in (4,25):
            rect(x,6,3,22,coat)
            rect(x-1,24,5,4,navy)
            for y in (15,21):rect(x,y,3,2,snow)
        rect(3,4,26,9,navy)
        for x in range(8):
            for y in range(2):
                if (x+y)%2:rect(4+x*3,5+y*3,3,3,snow)
    elif name=="board":
        line([(8,24),(23,8)],sea,10)
        for x,y in ((8,24),(23,8)): oval(x-5,y-5,10,10,sea)
        for i in (0,7):line([(9+i,18-i),(14+i,23-i)],gold,4)
    elif name=="sled":
        for y in (15,22):
            line([(4,y),(8,y+3),(27,y+3)],navy)
            for x in (10,21):rect(x,y-4,3,7,wood)
        for y in (9,14):rect(6,y,21,4,coat)
    elif name=="horn":
        poly([(4,14),(26,6),(26,26),(4,18)],gold)
        rect(5,12,8,9,coat)
        rect(24,6,4,20,navy)
    elif name=="clock":
        rect(13,3,6,5,coat)
        oval(5,6,22,23,navy)
        oval(8,9,16,17,snow)
        line([(16,11),(16,17),(21,19)],coat)
    elif name=="wax":
        oval(5,13,22,13,navy)
        rect(5,11,22,10,sea)
        oval(5,6,22,11,ice)
        rect(12,10,8,3,snow)
    elif name=="rail":
        for x in (8,20):rect(x,14,4,12,coat)
        rect(3,10,26,6,navy)
        rect(4,10,24,2,ice)
    else:
        poly([(4,3),(11,3),(21,17),(15,19)],coat)
        poly([(21,3),(28,3),(17,19),(11,17)],sea)
        oval(8,13,16,16,gold)
        oval(11,16,10,10,sun)
        rect(15,18,2,6,navy)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["pistesign."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["winter","ski","racing",name],
        theme=["winter","ski"], file=f"portable/pistesign/{name}.png",
        preview=f"portable/pistesign/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pistesign.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




slalom=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    carve(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'skier.png').tobytes()
    unique.add(cell.tobytes())
    slalom.paste(cell,(32*frame,0))
assert len(unique)==8
slalom.save(out/"slalom.png")
records["pistesign.skier"]["animations"]={"carve":dict(file="portable/pistesign/slalom.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"pistesign.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Ski Park Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pistesign-v0.1.0-contact-sheet.png")

"""Draw sixteen gatecrowd sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/gatecrowd")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["pilot","agent","loader","guide","camper","cellist","reader","courier","traveler","porter","photographer","parent","surfer","cleaner","graduate","passenger"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    navy,blue,cyan,foam,red,mango,sun,skin,tan,cocoa,plum,pink,mint="#22233f","#3c5587","#307998","#e9faff","#ca474d","#fb8835","#ffce4f","#ffcb91","#ce7b52","#85483a","#59395f","#ee7cad","#5bd6c3"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def dot(x,y,r,c):oval(x-r,y-r,r*2+1,r*2+1,c)
    def face(x,y,c,h):
        oval(x-4,y-5,10,11,h)
        rect(x-3,y-2,8,7,c)
        rect(x-4,y-3,3,4,h)
        rect(x,y,1,2,navy);rect(x+3,y,1,2,navy)
    def feet(x,w,c):
        for u in (x-w,x+w):
            rect(u-1,19,3,8,c);rect(u-1,26,5,2,navy)
    def coat(x,c,k):
        rect(x-5,13,11,9,c)
        rect(x,13,2,8,k)
    if name=="pilot":
        feet(14,3,blue);coat(14,navy,foam);face(14,9,tan,navy)
        rect(8,4,12,4,blue);rect(10,7,12,2,navy);rect(13,5,3,2,sun)
        rect(9,15,4,1,sun);rect(18,14,5,2,tan)
        rect(21,10,3,6,tan)
    elif name=="agent":
        feet(16,2,plum)
        poly([(12,13),(20,13),(23,23),(9,23)],cyan)
        dot(11,7,4,navy);face(16,9,cocoa,navy)
        rect(11,13,10,2,pink)
        rect(8,16,8,7,navy);rect(9,17,6,4,foam)
    elif name=="loader":
        feet(12,3,blue);coat(12,mango,navy);face(12,9,skin,cocoa)
        rect(6,6,14,3,sun);rect(9,4,8,3,sun)
        rect(7,16,11,2,foam)
        rect(18,17,10,10,plum);rect(20,15,6,3,navy)
        rect(21,17,2,10,pink)
    elif name=="guide":
        feet(15,3,navy);coat(15,sun,red);face(15,9,tan,plum)
        for x in [5,24]:
            line([(x,17),(x,10)],mango,3)
            rect(x-1,5,3,7,red)
            rect(min(x,19),16,7,3,blue)
    elif name=="camper":
        feet(17,3,cocoa)
        rect(5,10,11,14,teal);rect(4,8,11,4,mint)
        coat(17,red,plum);face(17,9,tan,navy)
        rect(12,5,11,3,mango)
        line([(22,15),(25,18),(24,27)],navy)
    elif name=="cellist":
        feet(11,2,navy);coat(11,plum,pink);face(11,9,skin,red)
        dot(22,21,6,cocoa);dot(22,15,4,cocoa)
        rect(21,6,3,17,navy)
        rect(20,5,5,3,blue);rect(19,21,7,2,sun)
    elif name=="reader":
        rect(5,22,20,3,blue);rect(7,24,3,4,navy)
        rect(8,14,11,9,red);face(13,10,cocoa,navy)
        line([(16,21),(22,21),(24,26)],navy,4)
        poly([(13,15),(19,16),(26,13),(24,19),(19,21),(13,19)],cyan)
        rect(18,16,2,4,foam)
    elif name=="courier":
        feet(15,4,blue);coat(15,teal,navy);face(15,9,tan,cocoa)
        rect(10,5,13,3,mint)
        rect(10,16,17,10,cocoa);rect(11,16,15,8,mango)
        rect(17,16,3,8,sun);rect(7,18,6,3,tan)
    elif name=="traveler":
        feet(12,3,blue);coat(12,cyan,foam);face(12,9,skin,plum)
        line([(17,16),(21,19),(23,13)],tan)
        rect(20,11,5,7,navy);rect(21,12,3,5,mint)
        rect(19,18,9,9,red);rect(22,19,2,7,pink)
    elif name=="porter":
        feet(9,2,navy);coat(9,blue,sun);face(9,9,tan,navy)
        rect(14,13,2,12,cyan);rect(14,23,15,2,cyan)
        for x in [17,26]:dot(x,26,1,navy)
        rect(16,17,12,6,plum);rect(17,11,9,6,mango)
        rect(21,11,2,6,sun)
    elif name=="photographer":
        feet(16,4,blue);coat(16,mint,teal);face(16,9,cocoa,plum)
        rect(9,11,16,9,navy);rect(10,9,6,3,navy)
        dot(18,15,4,cyan);dot(18,15,2,foam)
        rect(8,15,4,5,cocoa)
    elif name=="parent":
        feet(11,2,teal);coat(11,pink,plum);face(11,9,tan,cocoa)
        for x in [18,26]:dot(x,25,2,navy)
        line([(13,16),(20,23),(26,23)],blue)
        oval(15,12,11,10,red);dot(22,15,3,skin)
        rect(16,17,12,5,sun)
    elif name=="surfer":
        oval(4,3,10,25,teal);rect(7,5,2,20,mint)
        feet(19,3,tan);coat(19,blue,mango);face(19,10,tan,cocoa)
        rect(15,10,9,2,navy)
        line([(19,16),(12,18),(8,14)],tan,3)
    elif name=="cleaner":
        feet(20,2,plum);coat(20,teal,sun);face(20,9,skin,navy)
        line([(9,24),(14,7)],cocoa,2)
        rect(5,21,9,6,cyan);rect(4,20,11,2,mint)
        rect(13,14,6,3,sun)
    elif name=="graduate":
        feet(16,2,blue);coat(16,navy,red);face(16,10,cocoa,navy)
        poly([(6,6),(16,3),(26,6),(16,9)],blue)
        rect(24,6,2,7,sun)
        line([(9,22),(23,16)],tan,5);line([(10,22),(22,16)],foam)
        rect(16,17,3,6,red)
    else:
        dot(14,21,6,navy);dot(14,21,4,mint);dot(14,21,2,blue)
        face(16,9,skin,blue)
        rect(16,13,6,7,red)
        line([(20,19),(24,20),(25,25)],blue,4)
        rect(8,10,3,11,navy);rect(13,15,9,3,tan)
        dot(24,26,1,navy)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["gatecrowd."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["airport","travel","people",name],
        theme=["modern","urban"], file=f"portable/gatecrowd/{name}.png",
        preview=f"portable/gatecrowd/{name}.png", version="0.1.0", style="pixel-art",
        source="source/gatecrowd.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"gatecrowd.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Gatecrowd   /   Departures     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"gatecrowd-v0.1.0-contact-sheet.png")

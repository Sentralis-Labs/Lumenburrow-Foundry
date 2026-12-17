"""Draw sixteen sunward sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/sunward")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["scarab","jackal","vulture","cobra","crocodile","lion","heron","ram","hippo","scorpion","sphinx","ibis","sunmask","sentinel","sandworm","falcon"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    midnight,lapis,turq,jade,sand,copper,bronze,flame,ivory,pink="#24203a","#375e8d","#14767c","#5ee2bf","#fbb03f","#e9863c","#a34c36","#fb4948","#dfa377","#eca0ae"
    def l(p,c,w=2):draw.line(p,c,width=w)
    def eye(x,y):rect(x,y,3,2,midnight);rect(x+1,y,1,1,jade)
    def disk(x,y,r):
        oval(x-r,y-r,2*r+1,2*r+1,sand);oval(x-r+1,y-r+1,2*r-1,2*r-1,flame)
    def collar(x,y):
        poly([(x-6,y),(x+6,y),(x+3,y+5),(x-3,y+5)],sand)
        poly([(x-4,y+1),(x+4,y+1),(x,y+4)],turq)
        rect(x-1,y+1,3,2,flame)
    def walk(x):
        for a in (x,x+9):
            rect(a,19,3,8,lapis);rect(a-2,25,5,2,sand)
    if name=="scarab":
        for s in [-1,1]:
            for j in range(3):
                l([(16+s*4,13+j*4),(16+s*9,11+j*6),(16+s*12,8+j*9)],copper)
        oval(9,9,15,17,turq);oval(11,11,11,6,jade)
        rect(15,17,2,9,sand);disk(16,7,4)
    elif name=="jackal":
        walk(11);poly([(8,14),(20,12),(24,23),(7,23)],turq)
        poly([(9,11),(10,3),(14,9),(19,3),(19,16),(6,15),(4,12)],lapis)
        eye(10,10);collar(14,15)
        l([(22,18),(25,17),(25,7)],sand)
        disk(25,6,3)
    elif name=="vulture":
        walk(11)
        oval(9,11,14,13,bronze)
        poly([(12,11),(26,6),(27,20),(23,17),(23,21),(19,18),(17,22)],lapis)
        for i in range(3):l([(14+i*4,12-i),(17+i*4,17-i)],turq)
        oval(7,6,9,9,ivory);poly([(8,10),(3,12),(4,16),(8,13)],sand)
        eye(8,8);collar(13,14)
    elif name=="cobra":
        oval(6,21,21,6,lapis);oval(7,19,17,5,turq)
        poly([(15,23),(6,9),(10,5),(22,5),(26,9),(18,22)],sand)
        oval(10,6,12,11,lapis);rect(13,10,6,14,turq)
        eye(11,9);eye(18,9);disk(16,5,3)
        for y in (15,18,21):rect(14,y,4,1,gold)
    elif name=="crocodile":
        walk(10)
        poly([(6,16),(19,12),(28,22),(6,22)],turq)
        for x in (14,18,22):poly([(x-2,15),(x,10),(x+2,16)],sand)
        rect(3,13,12,6,jade);oval(8,10,6,6,turq)
        eye(8,11);rect(3,16,8,1,midnight);collar(16,15)
    elif name=="lion":
        walk(10);l([(19,19),(26,16),(26,9)],copper);rect(24,6,4,5,flame)
        oval(9,14,14,9,sand);oval(4,6,16,16,bronze)
        oval(6,9,11,10,copper);eye(7,12);eye(13,12);rect(10,15,3,2,midnight)
        disk(11,6,3)
    elif name=="heron":
        for x in (14,19):l([(x,17),(x-2,26),(x-5,26)],copper)
        oval(10,12,15,8,ivory)
        poly([(14,13),(21,9),(28,18),(21,15),(22,18)],turq)
        l([(12,16),(10,12),(15,6)],lapis,3)
        oval(9,4,8,5,lapis);eye(10,5)
        poly([(9,6),(3,9),(11,8)],gold)
    elif name=="ram":
        walk(10);oval(8,12,17,11,ivory);oval(4,10,11,10,lapis)
        oval(8,5,13,12,sand);oval(10,7,9,8,bronze);oval(12,9,5,4,sand)
        eye(5,13);rect(16,17,6,4,turq)
    elif name=="hippo":
        walk(11)
        oval(8,10,18,15,lapis);rect(11,12,11,4,turq)
        oval(4,12,13,11,bronze);oval(3,16,13,8,copper)
        eye(6,13);eye(12,13);disk(10,9,3)
        rect(5,21,2,4,ivory);rect(13,21,2,4,ivory)
    elif name=="scorpion":
        for x in (10,14,18):
            l([(x,19),(x+2,24),(x,26)],copper)
        oval(7,16,16,7,turq);l([(20,19),(26,15),(24,7),(17,6)],sand,3)
        poly([(15,4),(19,7),(13,12)],flame)
        oval(4,13,6,5,bronze);oval(3,19,6,6,sand)
        eye(10,17)
    elif name=="sphinx":
        rect(4,24,24,3,bronze);oval(10,16,17,9,sand)
        poly([(7,19),(8,6),(18,6),(21,21)],lapis)
        rect(9,8,8,9,copper);rect(7,7,12,2,sand)
        eye(9,11);eye(14,11);disk(13,6,3)
        collar(13,17);rect(4,22,11,3,sand)
    elif name=="ibis":
        walk(11);poly([(8,12),(20,11),(25,24),(10,24)],ivory)
        l([(20,14),(26,20),(26,10)],sand)
        oval(9,5,10,10,lapis);eye(11,8)
        l([(11,11),(6,12),(3,17)],copper)
        collar(14,14);rect(24,6,4,5,turq)
    elif name=="sunmask":
        for x in (10,15,20):
            rect(x,17,2,9,bronze);rect(x,23,2,4,sand)
        for x in (4,21):
            rect(x,8,7,10,flame);rect(x,11,7,2,gold)
        oval(7,5,18,17,sand)
        poly([(10,8),(22,8),(21,16),(16,22),(11,16)],lapis)
        eye(11,12);eye(18,12);disk(16,6,3)
    elif name=="sentinel":
        walk(10);rect(8,11,16,12,turq)
        rect(11,5,10,9,lapis);rect(9,4,14,3,sand)
        rect(13,9,6,2,flame);collar(16,13)
        rect(24,9,2,18,bronze);poly([(22,9),(25,3),(28,9)],gold)
        oval(4,12,11,13,copper);disk(9,18,3)
    elif name=="sandworm":
        for j in range(4):
            oval(18-3*j,18-3*j,10,9,copper if j%2 else bronze)
        oval(4,5,13,13,sand);oval(6,7,9,9,midnight)
        for x in (7,11):poly([(x,7),(x+2,11),(x+3,7)],ivory)
        rect(8,13,5,1,flame)
        for x in (5,12,23):oval(x,24,6,3,gold)
    else:
        walk(11)
        for s in (-1,1):
            poly([(16,17),(16+13*s,5),(16+10*s,18),(16+6*s,20)],lapis)
            for j in range(3):
                l([(16+5*s,15+j*2),(16+10*s,9+j*3)],jade,1)
        oval(12,9,9,14,bronze);oval(11,7,11,9,ivory)
        eye(12,10);eye(18,10);disk(16,5,3)
        poly([(14,13),(18,13),(16,17)],gold)
        collar(16,17)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["sunward."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["guardian","tomb","creature",name],
        theme=["fantasy","desert"], file=f"portable/sunward/{name}.png",
        preview=f"portable/sunward/{name}.png", version="0.1.0", style="pixel-art",
        source="source/sunward.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"sunward.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Sunward   /   Tomb guardians     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"sunward-v0.1.0-contact-sheet.png")

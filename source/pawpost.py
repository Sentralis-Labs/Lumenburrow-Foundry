"""Draw sixteen pawpost sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pawpost")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["lead","sit","sleep","pup","wheel","cargo","sled","hut","reel","rail","hook","parcel","trail","marker","post","courier"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    night,coat,slate,smoke,ice,white,cream,fur,oak,scarlet,berry,lemon,pine,mint="#16213b","#30405c","#556581","#8798ae","#b2cde1","#e6edea","#fff7db","#b67951","#704032","#ed5643","#983344","#fac155","#2b878d","#62c9bf"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def mask(x,y,c,sleep=False):
        for s in (-1,1):
            poly([(x+5*s,y),(x+5*s,y-7),(x+s,y-3)],c)
        oval(x-6,y-4,13,10,c)
        for s in (-1,1):
            oval(x+3*s-3,y,6,5,white)
            rect(x+3*s-1,y,2,1 if sleep else 2,night)
        rect(x-1,y+3,3,2,night)
    if name=="lead":
        line([(9,20),(5,27)],white,3)
        line([(20,18),(26,25)],coat,4)
        line([(16,18),(14,25)],slate,3)
        line([(20,16),(25,13),(28,8)],smoke,4)
        oval(6,12,19,10,slate)
        line([(12,20),(23,14)],scarlet,3)
        mask(9,13,slate)
    elif name=="sit":
        oval(10,12,14,16,slate)
        line([(21,21),(25,24),(23,27),(18,27)],smoke,3)
        for x in (11,16):rect(x,18,3,10,white)
        mask(14,11,slate)
    elif name=="sleep":
        oval(4,13,24,15,coat)
        oval(15,12,13,12,slate)
        mask(11,18,slate,True)
        line([(26,20),(24,25),(13,26)],smoke,4)
        rect(10,24,6,4,white)
    elif name=="pup":
        line([(18,22),(24,25),(27,19)],fur,4)
        oval(9,14,12,14,fur)
        rect(10,19,4,9,cream)
        oval(7,9,12,12,fur)
        poly([(12,13),(19,7),(18,16)],oak)
        line([(11,17),(6,11)],cream,4)
        rect(4,9,4,3,night)
        rect(10,12,3,1,night)
        line([(22,10),(22,4),(26,4)],lemon)
        oval(18,9,5,4,lemon)
    elif name=="wheel":
        for x in (9,19):rect(x,21,4,7,coat)
        oval(6,8,20,18,slate)
        for x in [5,11,17]:oval(x,14,10,10,white)
        rect(9,22,14,3,scarlet)
        mask(16,11,slate)
    elif name=="cargo":
        rect(4,20,23,4,oak)
        for x in (6,19):rect(x,23,3,4,fur)
        line([(4,27),(24,27),(28,23)],slate,3)
        rect(4,8,3,15,fur)
        for x,y,c in [(8,13,berry),(17,10,pine)]:
            rect(x,y,8,20-y,c)
            rect(x+3,y,2,20-y,lemon)
    elif name=="sled":
        for x in (5,15):
            rect(x,8,3,13,oak)
            rect(x,15,10,6,pine)
            rect(x,9,3,6,mint)
            rect(x+3,21,3,5,fur)
        line([(4,26),(22,26),(28,21)],slate,3)
    elif name=="hut":
        rect(6,13,20,15,oak)
        rect(8,13,16,13,pine)
        rect(12,17,8,10,night)
        poly([(3,14),(16,4),(29,14)],coat)
        line([(4,13),(16,4),(28,13)],ice,3)
    elif name=="reel":
        for x in (7,21):rect(x,15,4,13,oak)
        rect(6,11,18,10,lemon)
        for x in (5,21):rect(x,7,4,17,scarlet)
        for x in (11,14,17):rect(x,11,1,10,fur)
        line([(24,16),(26,16),(26,10),(28,10)],slate)
    elif name=="rail":
        for x in (6,23):rect(x,20,3,8,oak)
        rect(3,17,26,5,fur)
        for x in (3,12,21):
            oval(x,12,8,7,slate)
            oval(x+1,12,6,4,mint)
    elif name=="hook":
        line([(6,21),(16,27),(25,21)],slate,4)
        line([(16,26),(16,6)],coat,4)
        line([(6,21),(9,11),(16,8),(23,11),(25,21)],scarlet,3)
    elif name=="parcel":
        rect(5,9,22,19,berry)
        rect(14,9,4,19,lemon)
        rect(5,15,22,4,lemon)
        rect(19,19,6,5,white)
    elif name=="trail":
        for x,y in [(10,24),(20,16),(10,9)]:
            oval(x-3,y-1,7,6,slate)
            for j in (-3,0,3):rect(x+j-1,y-4,2,3,smoke)
    elif name=="marker":
        rect(14,5,4,23,oak)
        poly([(5,7),(21,7),(27,12),(21,17),(5,17)],scarlet)
        rect(5,7,17,2,ice)
        rect(9,11,11,3,night)
    elif name=="post":
        rect(14,16,4,12,oak)
        oval(6,6,20,15,pine)
        rect(6,12,20,9,pine)
        rect(6,12,11,9,coat)
        rect(9,14,6,2,ice)
        rect(20,5,2,12,scarlet)
        rect(20,5,7,4,scarlet)
    else:
        for x in (10,17):rect(x,22,5,6,coat)
        rect(8,13,15,11,scarlet)
        oval(6,3,18,15,ice)
        oval(10,6,13,10,fur)
        rect(11,8,12,4,coat)
        line([(10,13),(18,19),(22,21)],oak,3)
        rect(17,17,10,7,lemon)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["pawpost."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["dog","sled","mail",name],
        theme=["winter","nature"], file=f"portable/pawpost/{name}.png",
        preview=f"portable/pawpost/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pawpost.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"pawpost.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Pawpost   /   Alpine mail     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pawpost-v0.1.0-contact-sheet.png")

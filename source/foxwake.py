"""Draw sixteen foxwake sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/foxwake")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["gate","moon","lotus","canopy","pole","cart","fish","fan","fox","brush","bench","drum","ribbons","dancer","bearer","star"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    night,pine,water,foam,berry,scarlet,flame,amber,cream,brick,bark="#211832","#175061","#168589","#57c5b3","#953146","#ed4934","#ff8642","#ffc355","#ffe68f","#88372c","#5c2e38"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def lamp(x,y,c):
        oval(x-5,y-6,11,13,c)
        for v in (y-6,y+5):rect(x-3,v,7,2,night)
        rect(x-5,y,11,2,amber)
        rect(x-2,y-3,2,3,cream)
    def star(x,y):
        poly([(x,y-9),(x+3,y-3),(x+10,y-3),(x+5,y+2),(x+7,y+9),(x,y+5),(x-7,y+9),(x-5,y+2),(x-10,y-3),(x-3,y-3)],amber)
        oval(x-3,y-3,7,7,scarlet)
    def carp(x,y):
        poly([(x+3,y),(x+11,y-5),(x+11,y+5)],scarlet)
        oval(x-10,y-6,17,13,flame)
        for i in (0,4):line([(x+i,y-4),(x+i-2,y),(x+i,y+4)],scarlet)
        oval(x-8,y-4,6,6,cream)
        rect(x-7,y-3,3,3,ink)
        poly([(x-3,y+2),(x+2,y+2),(x+1,y+7)],amber)
    if name=="gate":
        for x in (5,25):rect(x,7,3,21,brick)
        rect(3,5,26,4,pine)
        rect(3,4,26,2,amber)
        for x in (12,19):rect(x,8,1,6,bark)
        carp(16,17)
    elif name=="moon":
        oval(4,3,23,23,amber)
        oval(10,4,19,19,(0,0,0,0))
        line([(17,4),(21,5),(21,12)],amber)
        lamp(21,16,water)
        rect(9,24,14,4,pine)
    elif name=="lotus":
        oval(5,18,23,10,pine)
        for x in range(5,28,5):poly([(16,24),(x-2,12),(x+2,16)],berry if x%2 else scarlet)
        lamp(16,14,flame)
        poly([(6,18),(16,21),(26,17),(16,27)],scarlet)
    elif name=="canopy":
        for x in [5,25]:rect(x,10,3,18,bark)
        rect(4,11,25,3,pine)
        star(16,12)
        for x in (6,26):rect(x-2,14,5,5,scarlet)
    elif name=="pole":
        rect(7,4,3,24,brick)
        rect(5,5,23,3,pine)
        for x in range(16,25,3):rect(x,20,2,6,berry)
        rect(19,7,2,4,night)
        lamp(20,16,scarlet)
    elif name=="cart":
        for x in (6,23):
            rect(x,8,3,13,bark)
            oval(x-2,21,8,8,night)
            rect(x+1,23,3,3,amber)
        rect(4,18,25,5,water)
        rect(6,10,20,2,amber)
        lamp(16,11,berry)
    elif name=="fish":
        line([(6,27),(10,5),(25,5)],brick)
        rect(16,5,2,10,bark)
        carp(14,17)
    elif name=="fan":
        poly([(3,12),(9,6),(16,4),(24,6),(29,12),(16,26)],scarlet)
        for x in [4,10,16,22,28]:line([(16,27),(x,10)],amber,1)
        rect(14,23,5,4,pine)
    elif name=="fox":
        for x in (7,23):rect(x,15,3,13,berry)
        poly([(5,4),(13,9),(19,9),(27,4),(25,19),(16,26),(7,19)],cream)
        for s in [-1,1]:
            x=16+s*6
            oval(x-3,11,7,8,scarlet)
            rect(x-1,13,3,4,night)
            line([(x,19),(x+3*s,18)],brick)
        rect(14,19,5,3,night)
    elif name=="brush":
        line([(7,25),(21,11)],brick,4)
        line([(16,16),(21,11)],amber,4)
        poly([(18,10),(21,6),(27,4),(25,12),(22,14)],pine)
        rect(21,23,6,4,scarlet)
    elif name=="bench":
        for x in (5,24):rect(x,16,3,12,bark)
        rect(4,14,24,5,brick)
        for x,c in [(6,scarlet),(13,water),(20,amber)]:
            rect(x,9,6,6,c)
            rect(x,13,6,2,night)
    elif name=="drum":
        oval(6,19,21,9,night)
        rect(6,11,21,13,berry)
        for x in (7,13,19):
            line([(x,14),(x+3,23),(x+6,14)],amber)
        oval(5,6,23,10,bark)
        oval(7,7,19,7,cream)
        line([(9,11),(23,4)],brick)
    elif name=="ribbons":
        for x,y,c in [(5,14,berry),(13,6,amber),(21,10,water)]:
            rect(x,y,6,26-y,c)
            for v in (y,25):rect(x-1,v,8,3,bark)
            rect(x+1,y-2,3,3,night)
    elif name=="dancer":
        line([(6,27),(14,18),(22,26)],pine,4)
        poly([(11,11),(18,11),(23,21),(7,20)],berry)
        line([(5,9),(11,15),(19,15),(25,10)],scarlet,4)
        poly([(10,2),(16,5),(22,2),(21,11),(16,14),(11,11)],berry)
        poly([(11,4),(16,7),(21,4),(20,10),(16,13),(12,10)],cream)
        for x in (13,17):rect(x,7,2,3,night)
        rect(15,10,2,2,scarlet)
        line([(24,11),(28,17),(26,22)],water)
    elif name=="bearer":
        for x in (6,13):rect(x,18,4,10,pine)
        rect(6,13,11,9,water)
        oval(6,6,11,9,flame)
        rect(13,10,2,2,ink)
        rect(5,6,12,4,berry)
        line([(9,15),(13,18),(23,16)],amber,3)
        rect(22,7,2,20,bark)
        lamp(23,9,scarlet)
    else:
        rect(14,9,4,18,bark)
        for x in (8,22):rect(x,14,2,11,scarlet)
        star(16,12)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["foxwake."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["parade","festival","lantern",name],
        theme=["medieval","fantasy"], file=f"portable/foxwake/{name}.png",
        preview=f"portable/foxwake/{name}.png", version="0.1.0", style="pixel-art",
        source="source/foxwake.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"foxwake.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Foxwake   /   Lantern river     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"foxwake-v0.1.0-contact-sheet.png")

"""Draw sixteen pennquay glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pennquay")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["keel","pearl","crab","shoal","reed","beacon","gale","anchor","coin","grain","silk","anvil","pilot","drift","north","moon"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    wine,berry,cream,amber,blue,aqua,pine,mint,plum="#742f4a","#da4040","#ffedbe","#ffa132","#27315a","#35959c","#226355","#8ac477","#703c76"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def dot(x,y,r,c):
        oval(x-r,y-r,2*r+1,2*r+1,c)
    def staff(x,h):
        rect(x,5,3,h,blue);rect(x,6,1,h-1,amber);dot(x+1,5,2,cream)
    def crossbar():
        rect(4,5,24,3,blue);rect(5,5,22,1,amber)
    if name=="keel":
        staff(4,23)
        poly([(7,6),(28,7),(24,21),(7,19)],aqua)
        poly([(9,14),(23,14),(19,18),(13,18)],blue)
        poly([(16,8),(16,13),(11,13)],cream)
        poly([(18,9),(22,13),(18,13)],amber)
    elif name=="pearl":
        crossbar()
        poly([(8,7),(24,7),(24,20),(16,28),(8,20)],plum)
        for x in [10,13,16,19,22]:
            line([(16,22),(x,14)],amber)
        dot(16,13,4,cream)
    elif name=="crab":
        staff(5,23)
        poly([(8,6),(27,6),(24,13),(28,23),(8,23)],wine)
        oval(12,13,11,7,amber)
        for x in [11,23]:
            dot(x,12,3,amber);rect(x-1,9,2,3,wine)
            rect(x,17,2,4,cream)
    elif name=="shoal":
        staff(4,23)
        poly([(7,5),(29,13),(7,23)],blue)
        for x,y in [(11,10),(11,16),(17,13)]:
            oval(x,y-1,6,3,mint);rect(x-1,y-1,1,3,amber)
    elif name=="reed":
        crossbar()
        rect(9,7,14,16,pine);rect(9,22,5,6,pine);rect(18,22,5,6,pine)
        for x,h in [(12,11),(16,8),(20,13)]:
            line([(16,21),(x,h)],mint,1);rect(x-1,h,3,4,amber)
    elif name=="beacon":
        staff(5,23)
        rect(8,6,19,18,blue);rect(8,20,19,4,aqua)
        poly([(13,20),(15,13),(19,13),(21,20)],cream)
        rect(15,10,5,3,amber);rect(14,16,6,2,berry)
        rect(9,11,4,1,amber);rect(22,11,4,1,amber)
    elif name=="gale":
        staff(4,23)
        poly([(7,6),(28,8),(22,13),(27,18),(7,21)],aqua)
        line([(10,16),(14,11),(17,16),(21,11)],cream)
    elif name=="anchor":
        crossbar()
        poly([(6,7),(25,7),(22,25),(16,22),(9,25)],berry)
        dot(16,11,3,blue);dot(16,11,1,cream)
        rect(15,13,3,8,cream);line([(10,16),(16,21),(22,16)],cream)
    elif name=="coin":
        staff(4,23);rect(7,6,18,15,pine)
        for x in (7,14,21):
            rect(x,20,4,4,pine)
        dot(16,13,6,amber);rect(14,11,5,5,pine);rect(13,8,5,1,cream)
    elif name=="grain":
        crossbar()
        poly([(10,7),(22,7),(22,17),(16,29),(10,17)],wine)
        rect(15,10,2,14,cream)
        for y in (10,14,18):
            line([(12,y),(16,y+3),(19,y)],amber)
    elif name=="silk":
        staff(4,23)
        poly([(7,6),(16,5),(22,9),(28,7),(28,20),(22,22),(16,18),(7,20)],plum)
        line([(8,10),(14,9),(22,15),(27,13)],cream)
        line([(8,15),(14,14),(22,19),(27,17)],amber)
    elif name=="anvil":
        crossbar();rect(6,7,20,16,blue);rect(10,22,12,5,blue)
        poly([(8,11),(23,11),(23,15),(19,15),(19,19),(22,21),(12,21),(15,18),(15,15)],amber)
        rect(14,9,10,2,cream)
    elif name=="pilot":
        staff(5,23)
        for y in (6,15):
            poly([(8,y),(26,y+3),(8,y+8)],berry if y==6 else blue)
            rect(10,y+2,4,3,cream)
    elif name=="drift":
        crossbar()
        poly([(6,7),(26,7),(24,16),(21,22),(16,24),(11,22),(7,16)],aqua)
        line([(9,13),(13,16),(19,11),(23,14)],cream)
        line([(11,17),(15,20),(20,16)],blue)
    elif name=="north":
        staff(4,23)
        poly([(7,7),(20,7),(28,15),(20,23),(7,23)],blue)
        poly([(16,8),(18,13),(24,15),(18,17),(16,22),(14,17),(9,15),(14,13)],cream)
        dot(16,15,2,berry)
    elif name=="moon":
        crossbar()
        poly([(8,7),(24,7),(24,20),(20,27),(16,23),(12,27),(8,20)],plum)
        dot(16,15,6,cream);dot(19,13,5,plum);rect(19,12,3,3,amber)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["pennquay."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["harbor","emblem","flag",name],
        theme=["medieval","coastal"], file=f"portable/pennquay/{name}.png",
        preview=f"portable/pennquay/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pennquay.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"pennquay.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Pennquay   /   Trade flags     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pennquay-v0.1.0-contact-sheet.png")

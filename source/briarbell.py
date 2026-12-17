"""Draw sixteen briarbell sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/briarbell")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["keeper","bee","dray","lodge","dolly","case","reels","screen","heather","gorse","tuft","tor","bank","pool","smoker","comb"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    honey,amber,wood,bark,leaf,lightgreen,sea,slate,stone,berry,rose,pale="#f9b934","#d57527","#b96635","#743630","#678637","#a3bd50","#246556","#574758","#756575","#a53b68","#e47892","#f1de9e"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def dot(x,y,r,c):oval(x-r,y-r,2*r+1,2*r+1,c)
    def hive(x,y,w):
        rect(x,y,w,12,honey)
        rect(x,y+5,w,2,amber)
        rect(x-1,y-2,w+2,4,sea)
        rect(x+2,y+9,w-4,2,bark)
    if name=="keeper":
        for x in [10,18]:rect(x,19,4,9,wood)
        rect(8,13,16,10,pale)
        oval(8,4,16,13,amber)
        rect(10,8,12,7,slate)
        rect(5,7,22,2,honey)
        for x in (12,16,20):rect(x,9,1,5,stone)
        rect(12,19,8,4,amber)
    elif name=="bee":
        for x in (8,16):oval(x,6,9,10,sky)
        oval(8,13,19,11,honey)
        for x in (13,20):rect(x,13,3,11,slate)
        dot(9,17,5,slate)
        rect(6,16,2,2,pale)
    elif name=="dray":
        hive(5,9,10)
        hive(17,9,10)
        rect(4,19,24,4,bark)
        for x in (9,23):
            dot(x,23,4,wood)
            dot(x,23,2,honey)
    elif name=="lodge":
        for x in (5,24):rect(x,11,3,17,wood)
        hive(10,14,12)
        poly([(3,11),(16,4),(29,11)],leaf)
        rect(3,10,27,2,sea)
    elif name=="dolly":
        hive(8,11,13)
        rect(21,5,3,20,sea)
        rect(21,4,7,3,bark)
        rect(6,23,18,3,sea)
        dot(22,24,3,stone)
    elif name=="case":
        rect(5,12,22,16,wood)
        line([(11,12),(11,7),(21,7),(21,12)],bark)
        rect(4,11,24,4,sea)
        for y in (17,20,23):rect(9,y,14,2,ink)
    elif name=="reels":
        rect(15,6,3,22,bark)
        rect(8,25,17,3,wood)
        for y in [8,17]:
            rect(5,y,22,2,amber)
            for x in [7,18]:rect(x,y-2,7,7,sea)
    elif name=="screen":
        for x in (6,23):rect(x,5,3,23,bark)
        for y in range(7,23,4):rect(5,y,22,3,wood)
        for x in (10,16,22):dot(x,10,2,berry)
    elif name=="heather":
        oval(6,21,20,7,leaf)
        for j in range(4):
            x=7+j*6
            y=6+j%2*6
            line([(16,24),(x,y)],lightgreen,2)
            oval(x-2,y,5,9,berry)
            rect(x-1,y+1,2,4,rose)
    elif name=="gorse":
        oval(5,13,22,15,sea)
        for x,y in [(9,15),(15,11),(22,14),(13,21),(23,22)]:
            dot(x,y,5,leaf)
            dot(x-1,y-3,2,honey)
    elif name=="tuft":
        oval(9,22,14,6,bark)
        for j in range(4):
            x=8+j*6
            y=7+(j*5)%11
            line([(13,26),(x,y)],lightgreen)
            dot(x,y,2,pale)
    elif name=="tor":
        for x,y,w in [(4,21,24),(7,16,17),(5,11,21),(11,6,12)]:
            oval(x,y,w,7,stone)
            rect(x+3,y+1,w-5,2,slate)
        rect(9,12,6,2,lightgreen)
    elif name=="bank":
        for j in range(4):
            x=4+j*6
            y=10+j%3*2
            rect(x,y,6,28-y,bark)
            rect(x,y,6,5,leaf)
            rect(x+1,y+4,2,6,wood)
    elif name=="pool":
        oval(3,12,26,16,teal)
        for x,y in [(7,13),(15,10),(23,14),(25,22),(9,24)]:dot(x,y,3,leaf)
        rect(12,18,8,1,sky)
    elif name=="smoker":
        rect(8,14,13,14,stone)
        rect(21,16,5,10,wood)
        poly([(7,14),(20,14),(13,8),(5,8)],slate)
        line([(8,7),(11,4),(17,5)],stone)
    else:
        poly([(5,14),(11,7),(20,7),(27,14),(23,25),(11,27)],amber)
        for x,y in [(11,13),(19,12),(15,19),(22,20)]:
            dot(x,y,3,bark)
            dot(x,y,2,honey)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["briarbell."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["beekeeping","heather","apiary",name],
        theme=["rural","heath"], file=f"portable/briarbell/{name}.png",
        preview=f"portable/briarbell/{name}.png", version="0.1.0", style="pixel-art",
        source="source/briarbell.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"briarbell.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Briarbell   /   Moorland apiary     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"briarbell-v0.1.0-contact-sheet.png")

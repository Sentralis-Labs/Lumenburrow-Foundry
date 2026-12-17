"""Draw sixteen silkstitch sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/silkstitch")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["stitcher","frame","hoop","sampler","bolster","cabinet","cushion","pattern","scissors","thimble","spool","ribbon","rolls","pouch","pins","chest"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    wine,rose,coral,teal,sea,flax,brown,nut,brass,slate="#802542","#b9314d","#ef6b69","#165253","#3b9282","#ffe3a1","#7b3b35","#be6740","#e2ac46","#778195"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def flower(x,y):
        for dx,dy in [(3,0),(-3,0),(0,-3),(0,3)]:rect(x+dx-1,y+dy-1,3,3,coral)
        rect(x-1,y-1,3,3,gold)
    def stool():
        for x in (7,23):rect(x,19,3,9,nut)
        rect(5,18,22,4,brown)
    if name=="stitcher":
        poly([(12,12),(20,12),(25,27),(7,27)],sea)
        oval(10,4,12,11,flax)
        oval(7,3,14,6,wine)
        rect(17,10,2,2,ink)
        rect(14,15,13,9,brass)
        rect(15,16,11,7,rose)
        rect(9,17,8,3,flax)
    elif name=="frame":
        for x in (5,24):rect(x,8,3,20,nut)
        rect(8,8,16,14,teal)
        for y in [6,21]:rect(3,y,26,3,brass)
        flower(16,14)
    elif name=="hoop":
        rect(15,17,3,10,nut)
        rect(10,25,13,3,brass)
        oval(7,3,19,19,brass)
        oval(9,5,15,15,teal)
        flower(16,12)
    elif name=="sampler":
        rect(8,7,16,17,sea)
        for x in range(9,25,4):rect(x,23,2,5,brass)
        rect(5,4,22,4,nut)
        flower(16,15)
        rect(10,21,12,1,flax)
    elif name=="bolster":
        stool()
        rect(6,11,20,9,teal)
        for x in [8,22]:rect(x,11,2,9,brass)
        for x in (12,16,20):
            rect(x,6,1,6,slate)
            rect(x-1,5,3,3,rose)
    elif name=="cabinet":
        rect(5,4,22,24,brown)
        for j in range(3):
            for i in range(4):
                rect(7+i*5,6+j*7,3,5,[coral,brass,sea,flax][(i+j)%4])
    elif name=="cushion":
        rect(5,11,22,16,brown)
        rect(6,9,20,16,teal)
        flower(16,17)
        for x in [7,23]:rect(x,9,2,16,brass)
    elif name=="pattern":
        stool()
        rect(6,8,19,11,brass)
        rect(8,9,14,9,flax)
        line([(10,11),(19,16)],brown,1)
        line([(19,11),(10,16)],brown,1)
    elif name=="scissors":
        line([(7,4),(20,21)],slate,3)
        line([(25,4),(11,21)],slate,3)
        for x in [10,22]:
            oval(x-5,18,11,10,brass)
            oval(x-2,20,5,6,brown)
        rect(15,14,3,3,flax)
    elif name=="thimble":
        poly([(7,25),(10,8),(14,5),(19,5),(23,9),(25,25)],slate)
        for x in [12,16,20]:
            for y in [10,14,18]:rect(x,y,2,2,teal)
        rect(6,23,20,4,brass)
    elif name=="spool":
        rect(9,9,14,15,sea)
        for y in [6,23]:rect(6,y,20,4,nut)
        for y in [12,15,18]:rect(9,y,14,1,teal)
        line([(17,18),(27,22),(27,27)],sea)
    elif name=="ribbon":
        oval(4,7,16,17,rose)
        oval(8,11,8,9,flax)
        oval(10,13,4,5,brown)
        line([(7,20),(21,25),(27,17)],coral,4)
    elif name=="rolls":
        for j,c in enumerate([teal,rose,brass]):
            y=22-6*j
            rect(6,y-2,18,7,c)
            oval(4,y-2,7,7,brown)
            rect(6,y,3,3,nut)
    elif name=="pouch":
        poly([(6,24),(9,12),(22,12),(26,24),(22,27),(11,27)],wine)
        rect(9,7,13,5,sea)
        rect(8,11,15,2,brass)
        flower(16,20)
    elif name=="pins":
        oval(5,15,22,13,rose)
        for j in range(4):
            x=7+j*6
            line([(x,6+j%2*4),(x-1,18)],slate,1)
            rect(x-2,4+j%2*4,4,4,teal)
    else:
        rect(4,17,24,11,brown)
        rect(5,8,22,10,nut)
        rect(7,10,18,6,teal)
        rect(4,17,24,3,brass)
        rect(14,19,5,5,rose)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["silkstitch."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["embroidery","tools","textiles",name],
        theme=["medieval","manor"], file=f"portable/silkstitch/{name}.png",
        preview=f"portable/silkstitch/{name}.png", version="0.1.0", style="pixel-art",
        source="source/silkstitch.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"silkstitch.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Silkstitch   /   Rose needlework     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"silkstitch-v0.1.0-contact-sheet.png")

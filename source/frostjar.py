"""Draw sixteen frostjar sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/frostjar")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["savoy","sprouts","leeks","beets","radish","turnip","basket","bunch","crock","cutter","salt","brine","jars","dill","press","cucumbers"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    soil,bark,tan,straw,leaf,pale,grass,shade,purple,beet,ceramic,blue="#552a31","#844139","#d4854b","#ffd381","#578334","#d3db73","#91b447","#1e563f","#932949","#cd475b","#204458","#468787"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def dot(x,y,r,c):oval(x-r,y-r,r*2+1,r*2+1,c)
    def bed():
        oval(3,20,26,8,soil)
        oval(4,19,24,6,bark)
        for x in (6,14,22):rect(x,23,3,1,tan)
    def leaves(x,y):
        for a,b,c in [(-5,-6,leaf),(4,-7,shade),(0,-10,grass)]:
            line([(x,y),(x+a,y+b)],c,2)
            dot(x+a,y+b,3,c)
    if name=="savoy":
        bed()
        for x in (9,22):
            oval(x-6,11,13,13,shade)
            dot(x,15,6,leaf)
            dot(x,14,4,grass)
            line([(x-3,13),(x,17),(x+3,11)],pale)
    elif name=="sprouts":
        bed()
        rect(14,6,4,19,shade)
        for j in range(6):
            x=12+7*(j%2)
            dot(x,21-2*j,3,grass)
            rect(x-1,20-2*j,2,2,pale)
        oval(7,4,18,6,leaf)
        rect(11,4,8,2,grass)
    elif name=="leeks":
        bed()
        for x in (9,16,23):
            rect(x-2,13,4,10,light)
            rect(x-2,11,4,5,pale)
            line([(x-4,7),(x,13),(x+3,5)],leaf,3)
    elif name=="beets":
        bed()
        for x in (11,21):
            leaves(x,19)
            dot(x,20,5,purple)
            dot(x-1,18,3,beet)
    elif name=="radish":
        bed()
        for x in (7,14,22):
            line([(x-3,11),(x,17),(x+4,11)],leaf,3)
            oval(x-3,15,7,11,purple)
            oval(x-2,15,5,10,light)
            oval(x-3,15,7,7,red)
    elif name=="turnip":
        leaves(16,17)
        poly([(7,16),(24,16),(22,24),(16,27),(10,24)],soil)
        poly([(8,17),(23,17),(21,23),(16,26),(11,23)],light)
        oval(8,13,16,8,purple)
        rect(10,16,5,2,beet)
    elif name=="basket":
        for x,y in [(9,15),(23,14),(16,11)]:dot(x,y,6,leaf if x!=16 else grass)
        poly([(4,15),(28,15),(24,27),(8,27)],bark)
        for y in (16,20,24):rect(6+(y-16)//4,y,20-(y-16)//2,2,tan)
    elif name=="bunch":
        for j in [-1,0,1]:
            x=16+j*4
            line([(x,11),(x+j*2,24)],purple,4)
            dot(x+j*2,22,4,beet if j else purple)
            dot(x+j*2,8,5,leaf)
        rect(9,13,14,3,gold)
    elif name=="crock":
        oval(6,9,20,19,bark)
        oval(7,10,15,16,tan)
        for x in (4,23):rect(x,12,5,4,bark)
        rect(7,9,18,3,ceramic)
        oval(8,6,16,5,tan)
        rect(14,4,4,4,bark)
    elif name=="cutter":
        rect(22,10,4,18,soil)
        line([(5,25),(23,9)],bark,7)
        dot(21,8,5,grass)
        for j in range(3):
            x=9+4*j
            line([(x-2,29-x),(x+2,33-x)],blue)
    elif name=="salt":
        rect(5,16,22,12,ceramic)
        rect(4,15,24,5,blue)
        for x,y in [(10,11),(21,10),(16,15)]:
            poly([(x-4,y+3),(x,y-5),(x+4,y+3)],light)
            rect(x+1,y,2,3,straw)
    elif name=="brine":
        oval(6,11,20,17,bark)
        rect(6,13,20,10,bark)
        for y in [13,22]:rect(6,y,20,3,ceramic)
        for x,y in [(9,6),(14,4),(20,7),(23,5),(16,9)]:
            oval(x-2,y,5,11,grass if x%2 else shade)
            rect(x-1,y+2,2,2,pale)
    elif name=="jars":
        for x,y in [(4,14),(12,8),(20,11)]:
            rect(x,y,7,28-y,ceramic)
            rect(x+1,y+3,2,22-y,blue)
            rect(x,y,7,3,straw)
    elif name=="dill":
        for j in range(5):
            x=6+5*j
            y=20+3*(j%2)
            line([(16,4),(x,y)],leaf)
            dot(x,y,3,grass)
            rect(x-1,y-2,2,2,pale)
        rect(11,7,10,3,tan)
    elif name=="press":
        rect(7,5,5,22,ceramic)
        rect(7,5,15,4,ceramic)
        rect(18,8,3,11,blue)
        rect(14,17,11,3,bark)
        rect(4,24,23,4,bark)
        line([(18,8),(27,4)],tan,3)
    else:
        rect(5,20,22,8,bark)
        for x in (7,13,19):
            oval(x,10,6,14,leaf)
            rect(x+2,12,1,6,pale)
        rect(4,21,24,3,tan)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["frostjar."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["winter","vegetable","preserves",name],
        theme=["rural","medieval"], file=f"portable/frostjar/{name}.png",
        preview=f"portable/frostjar/{name}.png", version="0.1.0", style="pixel-art",
        source="source/frostjar.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"frostjar.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Frostjar   /   Winter kitchen     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"frostjar-v0.1.0-contact-sheet.png")

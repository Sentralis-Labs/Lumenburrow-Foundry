"""Draw sixteen setclub sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/setclub")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["serve","rush","umpire","child","net","seat","racket","hopper","bench","board","feeder","can","cooler","bag","cone","shade"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    navy,blue,aqua,green,lime,white,grey,apricot,rose,skin,hair="#24213e","#28588d","#4dbac0","#1c7761","#c6e839","#fff8dd","#879ab1","#ff9333","#e74437","#dc9660","#4f2e3a"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def dot(x,y,r,c):oval(x-r,y-r,2*r+1,2*r+1,c)
    def rac(x,y,s):
        oval(x-3,y-4,7,9,apricot)
        oval(x-2,y-3,5,7,white)
        rect(x,y-3,1,7,grey)
        rect(x-2,y,5,1,grey)
        line([(x,y+4),(x+2*s,y+7)],navy)
    if name in ["serve","rush","umpire","child"]:
        x,y={"serve":(16,10),"rush":(13,11),"umpire":(17,6),"child":(15,14)}[name]
        shirt={"serve":blue,"rush":rose,"umpire":navy,"child":green}[name]
        for s in [-1,1]:
            k=s*(7 if name=="rush" else 3)
            line([(x+s,20),(x+k,26)],skin,3)
            rect(x+k-2,26,5,2,grey)
        rect(x-3,y+3,7,18-y,shirt)
        rect(x-4,20,9,3,white)
        dot(x,y,4,skin)
        rect(x+1,y,1,2,navy)
        rect(x-4,y-3,3,4,hair)
        rect(x-4,y-4,8,2,shirt)
        rect(x-3,y-2,10,1,white)
        if name=="serve":
            line([(13,14),(9,13),(8,10)],skin)
            rac(6,6,1)
            line([(19,14),(24,6)],skin)
            dot(26,3,1,lime)
        if name=="rush":
            line([(10,15),(5,18)],skin)
            line([(16,15),(22,18)],skin)
            rac(25,11,-1)
        if name=="child":
            line([(12,18),(9,23)],skin)
            line([(18,18),(22,22)],skin)
            dot(23,22,2,lime)
            rac(7,16,1)
        if name=="umpire":
            line([(14,10),(11,16)],skin)
            line([(20,10),(25,11)],skin)
            rect(4,8,7,10,apricot)
            rect(5,10,5,6,white)
    elif name=="net":
        for x in range(5,28,3):rect(x,14,1,13,grey)
        for y in range(14,27,3):rect(4,y,24,1,grey)
        for x in [3,26]:rect(x,11,3,17,navy)
        rect(4,12,24,2,white)
        rect(15,14,2,14,white)
    elif name=="seat":
        for x in [7,23]:rect(x,10,3,18,navy)
        for y in range(15,27,4):rect(9,y,16,2,grey)
        rect(7,3,17,8,blue)
        rect(5,10,22,4,aqua)
    elif name=="racket":
        oval(9,3,14,17,rose)
        oval(11,5,10,13,white)
        for x in range(13,21,3):rect(x,6,1,11,grey)
        for y in [8,11,14]:rect(12,y,8,1,grey)
        rect(14,19,4,9,navy)
    elif name=="hopper":
        rect(6,10,19,12,blue)
        for x in [8,13,18,22]:dot(x,10,3,lime)
        for x in [7,22]:
            rect(x-1,21,3,4,grey)
            dot(x,25,2,navy)
        rect(5,11,22,2,aqua)
    elif name=="bench":
        for x in [6,23]:rect(x,14,3,14,grey)
        for y in [10,14,20]:rect(3,y,26,3,green)
        rect(8,18,6,8,white)
        rect(8,23,6,1,blue)
    elif name=="board":
        for x in (5,24):rect(x,9,3,19,grey)
        rect(3,8,26,14,navy)
        rect(16,9,11,12,blue)
        rect(21,11,2,8,lime)
        for y in (11,14,17):rect(7,y,6,2,white)
        rect(7,11,2,4,white)
        rect(11,15,2,4,white)
    elif name=="feeder":
        rect(8,16,16,11,blue)
        for x in [9,22]:dot(x,25,2,navy)
        poly([(5,9),(26,9),(23,16),(9,16)],grey)
        for x in (10,15,20):dot(x,8,3,lime)
        rect(5,9,22,2,white)
        dot(16,20,4,navy)
        dot(16,20,2,grey)
    elif name=="can":
        rect(11,6,11,22,green)
        for y in (9,15,21):dot(16,y,3,lime)
        rect(10,4,13,3,rose)
        rect(10,25,13,3,white)
    elif name=="cooler":
        rect(5,13,22,15,rose)
        rect(4,12,24,5,white)
        rect(9,7,14,3,navy)
        for x in [9,20]:rect(x,8,3,4,grey)
        rect(14,16,4,5,grey)
    elif name=="bag":
        oval(9,9,14,14,navy)
        oval(11,11,10,11,white)
        oval(3,14,25,14,green)
        rect(5,19,21,9,blue)
        rect(8,19,11,5,aqua)
        line([(17,20),(24,15)],white)
    elif name=="cone":
        poly([(7,26),(14,8),(17,8),(24,26)],apricot)
        rect(11,17,10,4,white)
        rect(4,25,24,3,rose)
    else:
        rect(14,11,4,17,grey)
        rect(9,26,14,2,navy)
        oval(4,3,24,11,green)
        poly([(4,10),(28,10),(16,3)],aqua)
        rect(4,11,24,3,blue)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["setclub."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["court","tennis","club",name],
        theme=["modern","urban"], file=f"portable/setclub/{name}.png",
        preview=f"portable/setclub/{name}.png", version="0.1.0", style="pixel-art",
        source="source/setclub.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"setclub.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Setclub   /   Tennis club     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"setclub-v0.1.0-contact-sheet.png")

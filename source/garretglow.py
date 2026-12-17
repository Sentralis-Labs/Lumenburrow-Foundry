"""Draw sixteen garretglow sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/garretglow")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["truss","hatch","dormer","vent","stack","screen","closet","drawers","trunk","trundle","stool","quilt","resident","candle","scrolls","cloak"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    dark,oak,plank,grain,linen,cream,glass,shade,green,cape,rouge,slate="#4e2c33","#714031","#995237","#b76b3f","#eabf7f","#f8dfa0","#34696c","#224251","#6eaa94","#923340","#c45043","#4c5060"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def panel(x,y,w,h):
        rect(x,y,w,h,oak)
        rect(x+1,y+1,w-2,h-2,grain)
    def latch(x,y):
        rect(x,y,4,5,gold)
        rect(x+1,y+1,2,2,dark)
    if name=="truss":
        for x in (4,25):rect(x,16,3,12,grain)
        line([(3,17),(16,4),(28,16)],plank,3)
        rect(10,11,13,3,grain)
        rect(15,5,3,7,oak)
        line([(6,21),(10,12)],oak)
        line([(25,21),(22,12)],oak)
    elif name=="hatch":
        poly([(3,24),(10,16),(28,16),(23,27),(4,27)],plank)
        poly([(6,24),(11,18),(26,18),(21,25)],ink)
        panel(9,5,20,13)
        for x in (12,23):rect(x,7,2,10,slate)
        latch(17,7)
    elif name=="dormer":
        poly([(3,26),(10,7),(22,7),(29,26)],slate)
        rect(8,9,16,18,oak)
        rect(10,11,12,13,green)
        rect(15,10,2,15,plank)
        rect(9,16,14,2,plank)
        rect(6,7,20,3,grain)
        rect(6,24,20,3,grain)
    elif name=="vent":
        poly([(3,25),(16,4),(29,25)],linen)
        line([(4,24),(16,4),(28,24)],oak,3)
        rect(11,13,10,12,dark)
        for y in (15,18,21):rect(11,y,10,2,glass)
    elif name=="stack":
        rect(10,7,12,21,oak)
        for i in range(5):
            rect(10,i*4+9,12,1,grain)
            rect(13+4*(i%2),6+i*4,1,4,grain)
        rect(8,4,16,5,dark)
        rect(10,5,12,2,slate)
    elif name=="screen":
        for j in range(3):
            x=4+j*8
            y=7-j%2*3
            rect(x,y,8,28-y,plank)
            rect(x+1,y+2,6,16,glass if j!=1 else green)
            for z in [4,14]:rect(x+1,y+z,6,1,linen)
    elif name=="closet":
        poly([(6,4),(19,4),(26,12),(26,27),(6,27)],oak)
        for x in (8,16):
            rect(x,12,7,14,glass)
            rect(x+2,19,2,2,gold)
        rect(7,8,11,3,grain)
    elif name=="drawers":
        for i in range(3):
            for j in range(3-i):
                panel(4+8*i,21-j*7,8,7)
                rect(7+8*i,23-j*7,2,2,ink)
    elif name=="trunk":
        oval(5,8,22,16,plank)
        panel(4,15,24,13)
        for x in (8,21):rect(x,9,3,19,slate)
        rect(4,17,24,2,oak)
        latch(14,16)
    elif name=="trundle":
        panel(4,13,24,12)
        rect(5,10,22,6,linen)
        rect(5,8,8,6,light)
        rect(14,11,12,7,cape)
        panel(8,20,21,8)
        rect(15,23,7,2,dark)
    elif name=="stool":
        for x in [8,21]:rect(x,16,3,12,oak)
        rect(6,10,3,12,plank)
        rect(23,10,3,12,plank)
        rect(9,9,14,4,grain)
        rect(7,16,18,6,oak)
        rect(8,15,16,4,cape)
    elif name=="quilt":
        for x in range(4):
            for y in range(4):
                rect(x*5+6,y*5+6,5,5,[cape,green,linen][(x+y*y)%3])
        for x in range(7,26,3):rect(x,26,1,2,grain)
    elif name=="resident":
        rect(10,22,5,6,oak)
        rect(17,22,5,6,oak)
        poly([(13,13),(20,13),(23,23),(8,23)],glass)
        oval(11,5,11,10,grain)
        rect(18,9,2,2,ink)
        poly([(7,9),(8,3),(18,4),(23,9)],rouge)
        line([(9,16),(15,19),(23,18)],linen,3)
        rect(19,16,8,6,plank)
        rect(20,13,6,4,cream)
    elif name=="candle":
        oval(5,21,22,7,plank)
        rect(13,12,6,12,linen)
        oval(11,5,10,10,rouge)
        poly([(15,6),(13,12),(18,12)],gold)
        rect(10,21,12,3,oak)
    elif name=="scrolls":
        panel(7,15,18,13)
        for i in [0,1,2]:
            x=10+i*5
            rect(x,6+i*2,4,13,linen)
            rect(x-1,5+i*2,6,3,plank)
        rect(6,16,20,4,cape)
    else:
        rect(6,5,3,23,oak)
        rect(5,7,21,3,grain)
        poly([(17,9),(22,9),(28,24),(12,24)],cape)
        rect(18,11,2,14,rouge)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["garretglow."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["interior","attic","household",name],
        theme=["village","medieval"], file=f"portable/garretglow/{name}.png",
        preview=f"portable/garretglow/{name}.png", version="0.1.0", style="pixel-art",
        source="source/garretglow.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"garretglow.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Garretglow   /   Attic household     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"garretglow-v0.1.0-contact-sheet.png")

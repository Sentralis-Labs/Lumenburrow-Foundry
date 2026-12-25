"""Draw sixteen leadvine sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/leadvine")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["glazier","pliers","iron","cutter","strips","came","bench","warmer","solder","flux","mallet","pattern","rose","fish","comet","bell"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    def line(points,c,width=2):
        draw.line(points,c,width=width)
    def pane():
        poly([(5,28),(5,12),(10,6),(16,3),(22,6),(26,12),(26,28)],ink)
        poly([(7,26),(7,12),(12,7),(16,5),(20,7),(24,12),(24,26)],shadow)
        line([(7,13),(16,6),(24,13)],teal,1)
        rect(4,27,24,2,wood)
        rect(6,27,20,1,gold)
    if name=="glazier":
        rect(10,10,11,9,gold)
        rect(11,13,2,2,ink)
        rect(17,13,2,2,ink)
        rect(9,6,13,5,red)
        rect(12,4,8,3,wood)
        rect(7,9,14,2,light)
        rect(8,17,15,8,teal)
        rect(10,25,5,3,ink)
        rect(17,25,5,3,ink)
        rect(12,17,8,9,wood)
        rect(13,21,6,2,gold)
        rect(22,12,3,10,gold)
        rect(23,6,2,9,ink)
        rect(21,6,6,3,sky)
    elif name=="pliers":
        for s in (-1,1):
            line([(16+s*8,26),(16+s*5,18),(16-s*6,9),(16-s*4,5)],shadow,4)
            line([(16+s*8,26),(16+s*5,19)],red,3)
            rect(15-s*5,5,4,4,teal)
        oval(13,12,6,6,gold)
        rect(15,14,2,2,ink)
    elif name=="iron":
        line([(5,26),(24,7)],teal,5)
        line([(10,20),(23,7)],sky,2)
        line([(5,25),(15,15)],wood,5)
        line([(14,13),(18,17)],gold,3)
        poly([(18,10),(26,4),(27,9),(22,14)],red)
        rect(24,6,3,3,gold)
    elif name=="cutter":
        line([(8,23),(22,8)],teal,5)
        line([(13,16),(22,7)],sky,2)
        oval(4,18,10,10,wood)
        oval(6,20,6,6,gold)
        rect(8,22,2,2,wood)
        rect(20,4,6,6,red)
        rect(20,8,5,2,gold)
    elif name=="strips":
        for i,c in enumerate([teal,red,gold,sky]):
            x=4+i*6
            poly([(x,26),(x+1,8+i%3*3),(x+5,4+i%3*3),(x+4,24)],c)
            rect(x+2,10+i%3*3,1,8,light)
        rect(3,20,25,4,wood)
        rect(6,21,19,1,gold)
    elif name=="came":
        for i in range(3):
            y=13+i*6
            line([(6,y),(25,y-7)],ink,4)
            line([(6,y-1),(25,y-8)],sky,1)
            rect(4,y-2,5,2,teal)
            rect(4,y+1,5,2,teal)
    elif name=="bench":
        for x in (6,22):
            rect(x,15,4,13,wood)
        rect(6,22,20,2,ink)
        rect(3,13,26,5,wood)
        rect(3,12,26,2,gold)
        rect(7,8,11,4,teal)
        rect(8,8,6,1,sky)
        rect(20,10,6,9,shadow)
        rect(22,15,2,6,light)
    elif name=="warmer":
        rect(13,17,6,10,wood)
        rect(8,25,16,3,ink)
        poly([(4,12),(27,12),(23,20),(9,20)],shadow)
        oval(5,10,22,6,red)
        for i in range(3):
            oval(8+i*6,9-i%2*3,5,5,gold)
        line([(17,13),(25,4)],ink,3)
    elif name=="solder":
        oval(5,7,20,20,ink)
        for i in (0,3,6):
            draw.ellipse((6+i,8+i,23-i,25-i),outline=sky,width=2)
        line([(17,25),(26,25),(27,18)],teal)
    elif name=="flux":
        rect(12,7,8,10,teal)
        oval(6,12,20,16,teal)
        oval(8,16,16,10,sky)
        rect(11,5,10,5,wood)
        rect(12,6,8,1,gold)
        rect(10,17,4,3,light)
    elif name=="mallet":
        line([(8,26),(19,10)],wood,5)
        line([(8,24),(17,11)],gold)
        poly([(8,10),(13,3),(27,12),(22,19)],wood)
        line([(11,5),(25,14)],gold,3)
        line([(23,18),(27,12)],ink,3)
    elif name=="pattern":
        rect(7,6,18,20,gold)
        rect(8,7,15,18,light)
        for y in (5,24):
            rect(5,y,20,4,wood)
        line([(10,16),(15,10),(21,16),(15,21),(10,16)],red)
        rect(14,14,3,3,teal)
    elif name=="rose":
        pane()
        rect(15,17,2,9,sky)
        for x,y in [(12,10),(9,14),(16,14),(12,17)]:
            oval(x,y,7,6,red)
        oval(14,15,4,4,gold)
    elif name=="fish":
        pane()
        poly([(9,14),(14,17),(9,21)],gold)
        oval(12,14,11,8,sky)
        rect(19,16,2,2,ink)
        rect(13,23,9,1,teal)
    elif name=="comet":
        pane()
        poly([(10,19),(20,9),(19,14),(23,13),(15,22)],red)
        oval(9,17,8,7,gold)
        rect(11,18,3,3,light)
        rect(11,12,2,2,sky)
    elif name=="bell":
        pane()
        oval(14,20,4,5,red)
        oval(11,11,10,10,gold)
        rect(11,16,10,5,gold)
        rect(9,20,14,2,light)
        rect(15,10,2,2,red)
        rect(13,14,2,4,light)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["leadvine."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["glazing","craft","workshop",name],
        theme=["medieval","craft"], file=f"portable/leadvine/{name}.png",
        preview=f"portable/leadvine/{name}.png", version="0.1.0", style="pixel-art",
        source="source/leadvine.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"leadvine.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Leadvine   /   Glazier studio     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"leadvine-v0.1.0-contact-sheet.png")

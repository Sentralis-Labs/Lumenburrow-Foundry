"""Draw sixteen rainpocket sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/rainpocket")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["curb","grille","culvert","barrier","sedge","basin","cascade","walk","gauge","worker","boots","shovel","rake","drop","warning","outflow"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink = "#202337"
    green,lime,grey = "#488653","#b7db56","#8f9caa"
    def line(points,c,width=2):
        draw.line(points,c,width=width)
    def bed():
        poly([(3,17),(16,10),(28,16),(28,21),(16,28),(3,22)],ink)
        poly([(3,17),(16,10),(28,16),(16,23)],teal)
        line([(5,18),(16,24),(27,18)],green)
    if name=="curb":
        poly([(3,18),(23,9),(28,13),(28,20),(9,28),(3,24)],ink)
        poly([(3,18),(23,9),(28,13),(9,22)],sky)
        line([(4,17),(23,8),(26,9)],grey,4)
        line([(12,18),(24,13)],teal)
    elif name=="grille":
        rect(3,8,26,18,grey)
        rect(5,10,22,14,ink)
        for i in range(6):
            rect(7+3*i,11,1,12,teal)
        rect(5,16,22,2,grey)
        rect(4,8,24,1,light)
    elif name=="culvert":
        rect(4,8,24,18,grey)
        oval(7,9,18,18,shadow)
        oval(10,12,12,13,ink)
        poly([(12,20),(20,20),(25,28),(6,28)],teal)
        line([(14,20),(12,25),(10,25)],sky)
        rect(3,6,26,3,light)
    elif name=="barrier":
        for x in (7,21):
            rect(x,8,4,20,teal)
        for y in (11,16,21):
            rect(4,y,24,4,wood)
            rect(4,y,21,1,gold)
            oval(23,y,5,4,light)
    elif name=="sedge":
        bed()
        for i in range(5):
            x=6+i*5
            y=6+(i*3)%7
            line([(14+i,20),(x,y)],green,2)
            rect(x-1,y-2,3,5,gold)
    elif name=="basin":
        bed()
        oval(7,13,18,8,sky)
        oval(10,14,13,5,teal)
        for x,y in [(6,12),(11,8),(19,9),(24,12)]:
            oval(x-2,y,6,6,green)
            rect(x,y,3,2,lime)
    elif name=="cascade":
        for i in range(3):
            y=6+i*6
            rect(8-i*2,y,16+i*4,9,grey)
            rect(12-i,y,8+i*2,9,teal)
            rect(12-i,y,8+i*2,2,sky)
            rect(9-i*2,y,3,4,shadow)
        oval(6,24,20,4,sky)
    elif name=="walk":
        for x in (6,22):
            rect(x,10,3,18,shadow)
        rect(4,18,24,4,ink)
        for i in range(5):
            rect(4+i*5,15,4,7,wood)
            rect(4+i*5,15,4,4,gold)
        rect(5,9,21,2,ink)
        rect(5,6,21,3,green)
    elif name=="gauge":
        rect(8,25,16,3,grey)
        rect(14,9,4,18,teal)
        rect(12,10,8,13,light)
        for i in range(4):
            rect(12,11+i*3,6-i%2*2,2,red)
        poly([(8,4),(23,4),(18,10),(13,10)],teal)
        rect(8,4,16,2,sky)
    elif name=="worker":
        rect(10,21,5,7,grey)
        rect(17,21,5,7,grey)
        rect(9,13,14,10,red)
        rect(10,18,12,2,light)
        rect(14,13,4,10,teal)
        rect(11,7,10,8,gold)
        rect(17,10,2,2,ink)
        oval(9,3,14,8,green)
        rect(9,8,17,2,lime)
        rect(22,16,5,4,gold)
        rect(25,9,2,19,wood)
    elif name=="boots":
        for x,y,c in [(6,6,teal),(14,10,green)]:
            rect(x,y,8,15,c)
            rect(x,y+11,13,6,c)
            rect(x,y+15,14,3,ink)
            rect(x,y,9,3,gold)
            rect(x+4,y+4,2,6,lime)
    elif name=="shovel":
        line([(11,20),(23,8)],wood,3)
        line([(19,6),(24,3),(27,7),(22,11),(19,6)],red)
        poly([(5,22),(10,16),(17,22),(11,27),(5,28)],grey)
        line([(7,25),(12,20)],light)
    elif name=="rake":
        line([(12,19),(25,5)],wood,4)
        for i in range(5):
            line([(6+i*4,26),(12,16)],teal)
        rect(8,21,12,2,green)
        rect(11,15,5,4,grey)
    elif name=="drop":
        poly([(15,3),(24,17),(6,17)],teal)
        oval(6,10,19,18,teal)
        oval(9,13,7,8,sky)
        rect(11,14,2,3,light)
    elif name=="warning":
        rect(14,16,4,12,grey)
        poly([(16,3),(29,23),(3,23)],ink)
        poly([(16,6),(26,21),(6,21)],gold)
        rect(15,11,3,6,ink)
        rect(15,18,3,2,ink)
    elif name=="outflow":
        bed()
        rect(5,8,15,11,ink)
        oval(14,8,10,11,grey)
        oval(16,10,7,8,shadow)
        line([(19,14),(23,15),(25,21)],sky,3)
        oval(16,21,12,4,teal)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["rainpocket."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["rain","drainage","park",name],
        theme=["modern","urban"], file=f"portable/rainpocket/{name}.png",
        preview=f"portable/rainpocket/{name}.png", version="0.1.0", style="pixel-art",
        source="source/rainpocket.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"rainpocket.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Rainpocket   /   Rain garden     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"rainpocket-v0.1.0-contact-sheet.png")

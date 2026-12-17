"""Draw sixteen cloverow sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/cloverow")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["peppers","tower","saffron","bark","root","scoops","roller","block","screen","mill","sort","weight","hammer","pouch","stall","vendor"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    soot,bark,oak,clay,copper,biscuit,cream,plum,ruby,hot,ginger,sun,pine,green,stone="#322131","#5e3030","#89432f","#b36237","#cd8646","#e9b668","#f9dfa4","#652038","#a43133","#e74f2b","#f28720","#f8c62e","#194642","#378074","#5b6373"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def cone(x,y,c):
        oval(x-6,y-2,13,8,pine)
        rect(x-6,y-1,13,3,biscuit)
        poly([(x-5,y-1),(x,y-11),(x+5,y-1)],c)
    def chili(x,y):
        rect(x,y-3,2,4,green)
        poly([(x-2,y),(x+2,y),(x+2,y+4),(x-3,y+7),(x-3,y+6),(x-1,y+3)],hot)
    if name=="peppers":
        rect(4,4,24,3,copper)
        for x in (8,16,24):
            rect(x,6,1,13,biscuit)
            chili(x,9)
            chili(x,19)
    elif name=="tower":
        cone(16,14,sun)
        cone(9,22,hot)
        cone(22,22,ginger)
    elif name=="saffron":
        oval(7,11,18,17,pine)
        oval(5,10,22,9,green)
        oval(7,11,18,7,plum)
        for x in range(8,25,3):
            line([(x,14),(x-2,10),(x+1,5+x%4)],hot if x%2 else ginger,2)
        rect(10,22,12,3,copper)
    elif name=="bark":
        for x,y in [(6,11),(14,6),(19,12),(11,13)]:
            rect(x,y,7,27-y,clay)
            oval(x,y-2,7,6,copper)
            oval(x+2,y,4,3,bark)
        rect(6,18,20,4,biscuit)
    elif name=="root":
        line([(7,24),(24,15)],copper,8)
        for x,y in [(7,20),(15,16),(22,13)]:
            line([(x+3,y+2),(x,y-6)],biscuit,5)
            oval(x-2,y-7,5,4,clay)
    elif name=="scoops":
        for x in (7,16,25):
            rect(x-1,10,3,14,copper)
            oval(x-4,5,9,9,green)
            oval(x-3,6,6,5,pine)
        rect(3,19,26,9,oak)
        rect(3,21,26,2,biscuit)
    elif name=="roller":
        rect(4,16,24,12,stone)
        rect(3,12,26,4,oak)
        rect(7,8,17,12,soot)
        rect(9,10,13,3,stone)
        oval(18,8,8,12,pine)
        rect(21,12,8,4,biscuit)
    elif name=="block":
        rect(6,12,20,16,oak)
        oval(6,9,20,9,biscuit)
        line([(6,11),(25,16)],clay,4)
        line([(11,20),(21,5)],stone,3)
        line([(18,9),(22,4)],soot,4)
    elif name=="screen":
        rect(4,8,24,20,oak)
        for y in (10,14,18,22):rect(6,y,20,3,biscuit)
        for x in (9,16,23):chili(x,14+x%3)
    elif name=="mill":
        rect(7,18,18,10,oak)
        rect(9,20,14,6,copper)
        rect(14,22,4,2,bark)
        oval(5,12,22,8,stone)
        poly([(8,10),(24,10),(20,16),(12,16)],clay)
        line([(16,12),(16,6),(27,6)],copper)
        rect(25,3,4,6,hot)
    elif name=="sort":
        rect(3,9,26,18,copper)
        for x,c in [(5,ruby),(17,pine)]:
            rect(x,11,10,14,c)
            for y in [13,17,21]:
                rect(x+2,y,2,2,sun)
                rect(x+6,y+1,2,2,biscuit)
    elif name=="weight":
        oval(6,12,20,16,pine)
        oval(10,5,12,12,green)
        oval(13,8,6,6,soot)
        rect(5,24,22,4,green)
        rect(13,18,6,3,sun)
    elif name=="hammer":
        line([(9,26),(19,10)],copper,4)
        poly([(9,4),(26,10),(24,18),(6,11)],oak)
        for x,y in [(9,4),(26,10)]:line([(x,y),(x-2,y+7)],stone,4)
    elif name=="pouch":
        oval(6,11,20,17,biscuit)
        poly([(8,5),(24,5),(16,15)],copper)
        rect(10,10,12,3,bark)
        chili(16,17)
    elif name=="stall":
        for x in (5,25):rect(x,10,3,18,bark)
        for j in range(6):rect(4+4*j,6,4,6,plum if j%2 else copper)
        rect(4,20,24,8,green)
        for x in (9,16,23):oval(x-3,16,7,6,sun)
    else:
        for x in (8,15):rect(x,22,5,6,bark)
        rect(8,12,12,12,pine)
        oval(9,4,12,11,copper)
        oval(6,3,16,7,ruby)
        rect(18,10,2,2,soot)
        line([(10,17),(14,21),(24,19)],green,3)
        oval(19,15,10,6,biscuit)
        poly([(19,17),(24,10),(28,17)],ginger)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["cloverow."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["market","spices","grinding",name],
        theme=["medieval","market"], file=f"portable/cloverow/{name}.png",
        preview=f"portable/cloverow/{name}.png", version="0.1.0", style="pixel-art",
        source="source/cloverow.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"cloverow.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Cloverow   /   Spice quarter     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"cloverow-v0.1.0-contact-sheet.png")

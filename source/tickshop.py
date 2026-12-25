"""Draw sixteen tickshop sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/tickshop")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["key","bear","duck","frog","owl","mouse","snail","gear","spring","drum","kit","pendulum","counter","driver","oiler","button"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,soil,wood,cream,sun,pink,red,berry,sage,moss,teal,plum="#452130","#6e3741","#b66845","#ffe8b8","#ffb834","#ff9696","#e84455","#941c4b","#95b545","#438660","#2a5856","#894168"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    def windup(f):
        oval(8,19,16,9,soil)
        rect(13,10,6,14,sun)
        w=[10,8,5,2,4,7,9,11][f]
        for s in (-1,1):
            x=16+s*w//2
            oval(x-w//2,5,w+1,10,wood)
            oval(x-w//2,4,w+1,9,sun)
            if w>=5: oval(x-w//2+2,6,w-3,5,soil)
        rect(14,10,4,6,cream)
    def pair(y):
        for x in (10,19): rect(x,y,3,3,ink)
    if name=="key": windup(0)
    elif name=="bear":
        for x in (6,19): oval(x,4,7,8,soil)
        oval(6,6,20,15,wood)
        pair(11)
        oval(13,14,6,4,cream)
        rect(7,20,18,8,red)
        rect(6,19,20,3,sun)
        for x in (8,22): line([(x,23),(16,17)],soil)
    elif name=="duck":
        oval(7,13,19,12,sun)
        oval(5,5,14,14,sun)
        rect(4,12,8,4,red)
        rect(10,9,3,3,ink)
        oval(15,14,10,6,cream)
        for x in (9,19): rect(x,24,6,3,wood)
    elif name=="frog":
        for x in (4,17): oval(x,16,11,10,moss)
        oval(5,9,22,14,sage)
        for x in (7,16): oval(x,5,9,10,moss)
        pair(8)
        rect(10,17,12,2,teal)
        rect(6,24,20,3,teal)
    elif name=="owl":
        rect(6,24,20,4,wood)
        oval(6,5,21,20,teal)
        for x in (6,16):
            oval(x,7,10,11,sun)
            oval(x+2,9,6,7,ink)
        draw.polygon([(13,17),(19,17),(16,21)],wood)
    elif name=="mouse":
        line([(21,18),(27,11),(21,5)],pink)
        oval(7,11,17,15,moss)
        for x in (5,14):
            oval(x,7,9,9,teal)
            oval(x+2,9,5,5,pink)
        rect(7,17,4,3,ink)
        rect(4,21,4,3,red)
    elif name=="snail":
        for x in (8,20): oval(x,21,6,7,ink)
        rect(5,18,22,5,moss)
        oval(11,6,16,16,berry)
        oval(14,9,10,10,pink)
        oval(17,12,5,5,red)
        rect(6,12,5,9,sage)
        rect(5,9,3,6,soil)
    elif name=="gear":
        for x,y in ((13,4),(13,22),(4,13),(22,13)): rect(x,y,6,6,wood)
        oval(6,6,20,20,sun)
        oval(10,10,12,12,wood)
        oval(13,13,6,6,cream)
    elif name=="spring":
        for y in range(6,25,5):
            line([(7,y+4),(24,y),(7,y)],soil)
            rect(9,y,9,1,cream)
    elif name=="drum":
        rect(6,10,20,16,berry)
        for x in (7,15): line([(x,12),(x+4,23),(x+8,12)],sun)
        oval(5,6,22,9,wood)
        oval(7,7,18,6,cream)
        rect(5,24,22,3,wood)
    elif name=="kit":
        rect(6,5,20,22,teal)
        rect(8,8,16,16,cream)
        oval(10,10,12,12,red)
        rect(14,13,4,6,sun)
    elif name=="pendulum":
        line([(14,8),(20,24)],wood)
        oval(16,20,9,8,sun)
        oval(5,3,18,18,soil)
        oval(7,5,14,14,cream)
        line([(14,7),(14,12),(19,14)],berry)
    elif name=="counter":
        rect(4,9,24,18,soil)
        rect(6,11,20,11,moss)
        for x in (9,15,21): oval(x-2,14,5,6,sun)
        rect(3,7,26,4,wood)
    elif name=="driver":
        line([(6,26),(24,6)],teal,3)
        line([(16,15),(25,6)],red,6)
        rect(4,23,5,5,teal)
    elif name=="oiler":
        line([(8,17),(4,9)],soil,3)
        oval(7,11,19,16,red)
        rect(14,7,4,6,ink)
        rect(11,5,10,3,wood)
        rect(10,16,4,6,pink)
    else:
        oval(5,6,22,21,plum)
        for x in (11,18):
            for y in (12,18): rect(x,y,3,3,cream)
        line([(12,13),(19,19)],sun)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["tickshop."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["toy","shop","clockwork",name],
        theme=["cozy","shop"], file=f"portable/tickshop/{name}.png",
        preview=f"portable/tickshop/{name}.png", version="0.1.0", style="pixel-art",
        source="source/tickshop.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




winding=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    windup(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'key.png').tobytes()
    unique.add(cell.tobytes())
    winding.paste(cell,(32*frame,0))
assert len(unique)==8
winding.save(out/"winding.png")
records["tickshop.key"]["animations"]={"windup":dict(file="portable/tickshop/winding.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"tickshop.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Windup Toy Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"tickshop-v0.1.0-contact-sheet.png")

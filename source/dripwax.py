"""Draw sixteen dripwax sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/dripwax")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["drop","wall","gate","bridge","altar","worker","queen","beetle","grub","mite","scout","key","pollen","wax","sting","cocoon"]):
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
    black,core,wax,nectar,glass,iris="#21182b","#743440","#e57820","#ffdc47","#72e0ce","#8a538e"
    def hexagon(x,y,c):
        poly([(x-6,y-3),(x,y-6),(x+6,y-3),(x+6,y+3),(x,y+6),(x-6,y+3)],c)
    def drip(f):
        rect(3,4,26,6,core)
        for x in (4,12,20):
            rect(x,7,7,4,wax)
            rect(x+2,11,3,3 if x!=12 else 2,nectar)
        if f<6:
            y=[11,12,13,15,18,21][f]
            if f<4: rect(15,11,2,y-10,nectar)
            oval(13,y,6,6,nectar)
            rect(14,y+1,2,2,cream)
        oval(6,24,20,4,wax)
        if f>=6:
            for x in (6,22): rect(x,19+(f-6)*3,3,3,nectar)
            rect(10,23,12,3,nectar)
    if name=="drop": drip(0)
    elif name=="wall":
        for x,y in [(9,10),(22,10),(16,21)]:
            hexagon(x,y,wax)
            rect(x-3,y-3,7,7,core)
    elif name=="gate":
        for x in (4,22):
            rect(x,7,6,21,core)
            for y in (13,21): rect(x,y,6,3,nectar)
        rect(5,6,21,6,wax)
        hexagon(16,9,nectar)
    elif name=="bridge":
        for y in (6,12,18,24): rect(5,y,22,4,wood)
        for x in (4,24):
            rect(x,5,4,22,core)
            for y in (5,14,23): rect(x,y,4,4,nectar)
    elif name=="altar":
        rect(4,21,24,5,core)
        rect(7,17,18,4,wax)
        rect(11,10,10,7,wood)
        hexagon(16,10,nectar)
        rect(14,7,4,5,core)
    elif name=="worker":
        for x in (4,16): oval(x,5,12,11,glass)
        rect(6,13,20,11,black)
        for x in (13,20): rect(x,13,4,11,sun)
        rect(8,16,3,3,cream)
    elif name=="queen":
        oval(6,11,20,17,iris)
        poly([(6,5),(12,9),(16,3),(20,9),(26,5),(24,14),(8,14)],wax)
        for x in (10,19): rect(x,16,4,5,nectar)
        rect(14,9,4,5,glass)
    elif name=="beetle":
        for y in (13,18,23): rect(4,y,24,3,black)
        oval(7,8,18,20,teal)
        rect(15,13,2,14,glass)
        line([(10,5),(16,10),(22,5)],core,4)
    elif name=="grub":
        for i in range(4): oval(3+i*5,8+i*2,11-i,12-i,sun if i%2 else wax)
        rect(6,11,4,4,black)
        rect(5,5,2,5,core)
    elif name=="mite":
        for y in (7,13,19): line([(4,y+4),(9,y),(23,y),(28,y+4)],core,3)
        oval(7,5,18,22,iris)
        hexagon(16,13,glass)
        for x in (11,18): rect(x,21,3,3,nectar)
    elif name=="scout":
        line([(7,20),(23,21),(26,9),(17,6)],core,4)
        oval(5,13,14,13,wax)
        rect(6,15,5,4,black)
        poly([(13,8),(18,4),(21,9)],sun)
    elif name=="key":
        rect(6,17,5,10,nectar)
        rect(7,21,13,4,wax)
        rect(17,11,4,14,wax)
        hexagon(19,10,nectar)
        rect(17,8,5,5,core)
    elif name=="pollen":
        for x,y in [(4,17),(11,11),(19,18),(9,21),(5,5),(20,5)]: oval(x,y,7,7,nectar)
    elif name=="wax":
        poly([(4,14),(12,6),(27,6),(22,14)],nectar)
        rect(4,14,19,12,wax)
        poly([(22,14),(27,6),(27,19),(22,25)],core)
    elif name=="sting":
        poly([(3,27),(12,9),(21,17)],black)
        line([(9,20),(16,13)],glass,2)
        hexagon(21,10,wax)
    else:
        oval(7,5,18,23,iris)
        for i in range(4): rect(9,9+i*4,14,2,glass)
        rect(14,3,4,6,core)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["dripwax."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["hive","honey","dungeon",name],
        theme=["hive","honey"], file=f"portable/dripwax/{name}.png",
        preview=f"portable/dripwax/{name}.png", version="0.1.0", style="pixel-art",
        source="source/dripwax.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




drizzle=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    drip(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'drop.png').tobytes()
    unique.add(cell.tobytes())
    drizzle.paste(cell,(32*frame,0))
assert len(unique)==8
drizzle.save(out/"drizzle.png")
records["dripwax.drop"]["animations"]={"drip":dict(file="portable/dripwax/drizzle.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"dripwax.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Amber Hive Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"dripwax-v0.1.0-contact-sheet.png")

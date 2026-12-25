"""Draw sixteen podrake sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/podrake")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["rake","tree","seedling","blossom","pods","split","hook","hamper","box","beans","awning","sieve","sack","ledger","pallet","sign"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,earth,wood,ochre,sun,cream,red,fire,teal,leaf,mint="#462332","#793838","#ac5639","#dc8543","#ffc34c","#ffe8af","#bc3040","#ed6730","#215655","#589444","#82c895"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    def pod(x,y,c):
        oval(x,y,10,16,ink)
        oval(x+1,y+1,8,13,c)
        rect(x+4,y+2,2,10,sun)
        rect(x+4,y-2,2,3,earth)
    def sweep(f):
        rect(4,13,24,14,ink)
        rect(5,14,22,10,wood)
        for i in range(5):
            for j in range(3):
                rect(6+i*4+((j+f//3)%2),15+j*3,3,2,earth if (i+j)%2 else ochre)
        x=[8,10,14,19,23,21,16,11][f]
        line([(x,19),(16,4)],earth,5)
        line([(x,19),(16,4)],sun,2)
        rect(x-4,17,9,3,sun)
        for j in (-3,0,3): rect(x+j,20,2,3,cream)
    if name=="rake":
        sweep(0)
    elif name=="tree":
        rect(13,8,5,20,earth)
        for x,y in [(3,6),(15,7),(9,3)]:
            oval(x,y,14,10,teal)
            oval(x+2,y,9,6,leaf)
        oval(10,17,6,9,fire)
        oval(16,14,5,9,sun)
    elif name=="seedling":
        line([(16,22),(16,9)],teal)
        oval(5,6,12,8,leaf)
        oval(15,4,12,7,mint)
        rect(9,17,14,10,wood)
        rect(7,16,18,4,ochre)
    elif name=="blossom":
        for x,y in [(5,8),(12,3),(19,8),(17,17),(8,17)]:
            oval(x,y,9,10,cream)
            oval(x+3,y+4,4,5,fire)
        oval(11,10,10,10,red)
        oval(13,12,6,6,sun)
    elif name=="pods":
        pod(6,7,red)
        pod(16,12,fire)
    elif name=="split":
        oval(5,4,15,24,fire)
        oval(7,6,11,20,earth)
        for y in (9,14,19):
            for x in (9,13): oval(x,y,4,5,ochre)
        oval(19,17,8,10,earth)
    elif name=="hook":
        line([(7,26),(23,10)],wood,4)
        line([(22,12),(25,7),(21,4),(14,6),(12,11)],mint,3)
        line([(13,18),(16,21)],sun)
    elif name=="hamper":
        draw.arc((8,4,23,24),180,360,teal,3)
        oval(5,10,11,15,red)
        oval(15,10,10,14,sun)
        rect(5,16,22,11,wood)
        for y in (16,20,24): rect(4,y,24,2,ochre)
        for x in (8,15,22): rect(x,17,2,10,earth)
    elif name=="box":
        for i in range(3):
            x=4+i*8
            rect(x,7+i*5,8,20-i*5,wood)
            rect(x,6+i*5,8,3,earth)
            rect(x+2,11+i*5,4,3,cream)
    elif name=="beans":
        for x,y in [(6,15),(11,5),(18,16)]:
            oval(x,y,9,12,earth)
            oval(x+1,y+1,6,9,ochre)
            line([(x+3,y+2),(x+6,y+6),(x+4,y+9)],ink,1)
    elif name=="awning":
        for x in (6,24): rect(x,10,3,18,earth)
        for i in range(6):
            rect(4+i*4,7,4,9,cream if i%2 else fire)
        rect(4,5,24,3,teal)
        rect(7,20,18,4,ochre)
    elif name=="sieve":
        oval(3,10,26,15,wood)
        oval(4,8,24,13,sun)
        oval(6,9,20,10,earth)
        for i in range(4):
            rect(9+4*i,10,1,8,ochre)
        for i in (12,15): rect(7,i,18,1,ochre)
    elif name=="sack":
        oval(6,9,20,19,ochre)
        oval(9,12,13,13,sun)
        rect(10,5,12,6,wood)
        rect(9,9,14,3,teal)
        oval(13,15,6,8,earth)
    elif name=="ledger":
        rect(6,5,20,22,earth)
        rect(9,6,15,19,cream)
        for y in (9,13,17,21):
            rect(11,y,6,2,wood)
            rect(19,y,3,2,teal)
        rect(6,4,3,23,teal)
    elif name=="pallet":
        rect(4,23,24,4,earth)
        for x,y in [(5,15),(16,15),(10,7)]:
            oval(x,y,11,9,wood)
            oval(x+1,y+1,9,7,sun)
            rect(x+4,y+1,2,7,earth)
    else:
        rect(14,6,4,21,ink)
        rect(5,6,22,13,teal)
        rect(9,11,12,3,cream)
        line([(17,8),(21,12),(17,16)],cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["podrake."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["cacao","harvest","orchard",name],
        theme=["tropical","farm"], file=f"portable/podrake/{name}.png",
        preview=f"portable/podrake/{name}.png", version="0.1.0", style="pixel-art",
        source="source/podrake.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




raking=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    sweep(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'rake.png').tobytes()
    unique.add(cell.tobytes())
    raking.paste(cell,(32*frame,0))
assert len(unique)==8
raking.save(out/"raking.png")
records["podrake.rake"]["animations"]={"sweep":dict(file="portable/podrake/raking.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"podrake.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Cacao Harvest Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"podrake-v0.1.0-contact-sheet.png")

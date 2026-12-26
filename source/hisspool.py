"""Draw sixteen hisspool sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/hisspool")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["geyser","terraces","cones","twins","basalt","crossing","spring","sulfur","mist","newt","snail","crab","heron","toad","tortoise","egg"]):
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
    blue,mint,clay,ochre,jade,coral="#196585","#86e4cf","#a34830","#e69732","#18978f","#ee5143"
    def well(x,y,w):
        oval(x,y+2,w,8,clay)
        oval(x,y,w,8,ochre)
        oval(x+2,y+1,w-4,5,jade)
        oval(x+4,y+2,w-8,3,mint)
    def erupt(f):
        well(3,18,26)
        h=[5,9,13,16,12,8,6,4][f]
        rect(13,21-h,6,h+1,jade)
        rect(14,21-h,3,h,mint)
        oval(10,20-h,12,5,mint)
        for x in (7,22):rect(x,22-h+f%3,3,3,blue)
    if name=="geyser":erupt(0)
    elif name=="terraces":
        for i in range(3):well(3+i*2,18-i*6,26-5*i)
    elif name=="cones":
        for x,y in [(5,11),(17,5),(11,16)]:
            poly([(x-3,26),(x,y),(x+7,y),(x+11,26)],clay)
            rect(x-1,y,9,3,ochre)
            rect(x+1,y,5,2,ink)
    elif name=="twins":
        well(3,7,17)
        well(12,16,16)
    elif name=="basalt":
        for i in range(6):
            h=7+i%3*3
            rect(4+i*4,h,4,22-h,berry if i%2 else plum)
            rect(4+i*4,h,4,2,ochre)
        well(5,18,22)
    elif name=="crossing":
        well(3,13,26)
        for j in range(3):
            oval(4+8*j,12+(j%2)*5,7,6,clay)
            oval(4+8*j,11+(j%2)*5,7,4,cream)
    elif name=="spring":
        well(3,12,26)
        oval(11,13,10,5,blue)
    elif name=="sulfur":
        for x,y in [(4,13),(11,5),(18,11)]:
            poly([(x,24),(x,y+6),(x+5,y),(x+9,y+6),(x+9,24)],ochre)
            rect(x+3,y+5,3,19-y,sun)
    elif name=="mist":
        for i in (6,14,22):line([(i,24),(i+3,17),(i-1,12),(i+2,5)],mint,3)
    elif name=="newt":
        line([(5,22),(17,21),(24,15),(18,10)],blue,5)
        oval(12,13,8,10,jade)
        for x in (9,19):rect(x,17,4,3,mint)
        for y in (6,10,14):rect(4,y,21,2,coral)
        oval(8,5,13,12,jade)
        for x in (10,17):rect(x,9,2,3,ink)
    elif name=="snail":
        oval(4,19,24,7,jade)
        oval(4,8,17,16,ochre)
        oval(7,11,11,10,cream)
        oval(10,13,6,6,clay)
        for x in (21,26):
            rect(x,11,2,12,jade)
            rect(x-1,9,4,4,mint)
            rect(x,10,2,2,ink)
    elif name=="crab":
        for y in (15,19,23):rect(5,y,22,2,clay)
        oval(7,11,18,13,coral)
        for x in (3,22):
            oval(x,6,7,10,coral)
            rect(x+3,6,2,4,ochre)
        for x in (11,19):rect(x,13,2,3,ink)
    elif name=="heron":
        for x in (11,17):rect(x,17,2,11,ochre)
        oval(6,12,15,9,blue)
        rect(18,6,4,11,mint)
        oval(16,4,9,7,jade)
        rect(22,8,7,2,ochre)
        rect(21,6,2,2,ink)
    elif name=="toad":
        oval(3,13,26,12,sage)
        oval(6,9,20,14,jade)
        oval(10,16,12,6,ochre)
        for x in (7,18):
            oval(x,6,7,8,mint)
            rect(x+2,8,3,4,ink)
    elif name=="tortoise":
        for x in (6,17):rect(x,19,4,6,blue)
        oval(20,13,9,8,jade)
        rect(25,15,2,2,ink)
        oval(3,10,20,12,clay)
        for x in (5,10,15):poly([(x,14),(x+3,5+abs(x-10)),(x+6,14)],ochre)
    else:
        oval(8,5,16,21,blue)
        oval(10,6,12,17,mint)
        for x,y in [(13,15),(17,10),(17,18)]:rect(x,y,3,3,jade)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["hisspool."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["geothermal","spring","wildlife",name],
        theme=["geothermal","spring"], file=f"portable/hisspool/{name}.png",
        preview=f"portable/hisspool/{name}.png", version="0.1.0", style="pixel-art",
        source="source/hisspool.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




erupting=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    erupt(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'geyser.png').tobytes()
    unique.add(cell.tobytes())
    erupting.paste(cell,(32*frame,0))
assert len(unique)==8
erupting.save(out/"erupting.png")
records["hisspool.geyser"]["animations"]={"erupt":dict(file="portable/hisspool/erupting.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"hisspool.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Thermal Spring Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"hisspool-v0.1.0-contact-sheet.png")

"""Draw sixteen broomjar sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/broomjar")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["kettle","hat","dream","guard","basket","chase","kitten","stool","hearth","book","potion","hutch","drawers","moon","wand","broom"]):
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
    coal,cape,plumrose,honey,brew,mint,rose="#24192e","#633772","#a56ac1","#ffbe52","#43894b","#b3ed5e","#ff9469"
    def simmer(f):
        oval(5,11,22,17,coal)
        rect(7,24,4,5,cape)
        rect(21,24,4,5,cape)
        line([(17,15),(26,4)],wood,3)
        oval(3,9,26,9,cape)
        oval(6,10,20,6,brew)
        for j in range(3):
            k=(f+3*j)%8
            oval(8+6*j,12-k,4 if k<6 else 2,4 if k<6 else 2,mint)
        rect(14,18,3,7,honey)
        rect(12,20,7,2,honey)
    def cat(c,sleep=False):
        poly([(6,18),(6,6),(12,10),(20,10),(25,6),(25,18),(21,23),(11,23)],c)
        for j in (9,19):
            rect(j,14,4,1 if sleep else 4,mint)
            if not sleep:rect(j+1,14,1,4,coal)
        rect(14,18,3,2,rose)
        for x in (3,22):
            rect(x,18,7,1,cream)
            rect(x,20,7,1,cream)
    if name=="kettle":simmer(0)
    elif name=="hat":
        cat(cape)
        poly([(9,10),(18,2),(22,10)],plumrose)
        rect(4,9,24,3,coal)
        rect(14,8,5,4,honey)
    elif name=="dream":
        oval(3,17,26,11,plumrose)
        cat(wood,True)
    elif name=="guard":
        cat(wood)
        rect(8,22,16,4,teal)
        oval(13,22,6,7,honey)
    elif name=="basket":
        cat(cape)
        rect(6,21,20,7,wood)
        rect(5,21,22,2,honey)
        for x in (9,18):oval(x,20,5,4,cream)
    elif name=="chase":
        cat(soil)
        oval(21,3,7,7,brew)
        oval(22,3,4,4,mint)
        oval(22,12,6,11,rose)
    elif name=="kitten":
        cat(coal)
        for j in range(3):rect(4+j,21+3*j,22,3,plumrose if j%2 else berry)
    elif name=="stool":
        for x in (7,14,22):rect(x,14,3,13,wood)
        oval(4,7,24,12,coal)
        oval(4,5,24,11,cape)
        for x in (9,15,21):rect(x,10,2,2,honey)
    elif name=="hearth":
        rect(4,7,24,20,cape)
        rect(9,9,14,17,coal)
        poly([(10,24),(13,15),(15,19),(18,11),(22,24)],red)
        poly([(13,24),(17,17),(20,24)],honey)
        rect(3,5,26,4,wood)
    elif name=="book":
        rect(3,10,26,15,berry)
        for x in (4,16):
            rect(x,7,11,15,cream)
            for j in range(4):rect(x+2,9+3*j,7,1,cape)
        rect(15,7,2,19,rose)
    elif name=="potion":
        rect(13,4,6,12,plumrose)
        rect(12,3,8,4,wood)
        oval(6,11,20,18,cape)
        oval(8,14,16,13,brew)
        rect(9,15,14,4,mint)
        rect(12,19,3,4,cream)
    elif name=="hutch":
        rect(5,6,22,21,coal)
        for y in (5,16,25):rect(4,y,24,3,cape)
        for j,c in enumerate((rose,mint,plumrose)):
            x=8+6*j
            rect(x+1,10,2,4,c)
            rect(x,13,4,3,c)
        rect(8,20,16,5,wood)
        rect(14,21,4,2,honey)
    elif name=="drawers":
        rect(4,7,24,20,coal)
        for x in (6,17):
            for y in (9,15,21):
                rect(x,y,9,5,plumrose)
                rect(x+3,y+1,3,2,honey)
        rect(3,5,26,4,wood)
    elif name=="moon":
        poly([(22,3),(13,4),(6,10),(5,20),(11,27),(21,28),(27,22),(17,23),(11,17),(13,9)],honey)
        rect(20,9,3,9,plumrose)
        rect(17,12,9,3,plumrose)
    elif name=="wand":
        line([(5,27),(21,11)],wood,3)
        poly([(21,2),(24,8),(29,9),(25,13),(26,19),(21,16),(15,19),(16,13),(12,9),(19,8)],honey)
        oval(18,9,6,6,rose)
    else:
        line([(11,20),(26,4)],wood,3)
        poly([(3,24),(10,14),(18,21),(8,29)],honey)
        line([(10,15),(17,22)],berry,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["broomjar."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["witch","cat","kitchen",name],
        theme=["witch","cat"], file=f"portable/broomjar/{name}.png",
        preview=f"portable/broomjar/{name}.png", version="0.1.0", style="pixel-art",
        source="source/broomjar.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




simmering=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    simmer(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'kettle.png').tobytes()
    unique.add(cell.tobytes())
    simmering.paste(cell,(32*frame,0))
assert len(unique)==8
simmering.save(out/"simmering.png")
records["broomjar.kettle"]["animations"]={"simmer":dict(file="portable/broomjar/simmering.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"broomjar.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Witch Kitchen Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"broomjar-v0.1.0-contact-sheet.png")

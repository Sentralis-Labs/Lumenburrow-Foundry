"""Draw sixteen roseloop sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/roseloop")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["rose","bunch","shears","urn","ribbon","tag","packet","can","arch","wreath","barrow","apron","basket","sprig","stand","sign"]):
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
    def bloom(x,y,r):
        oval(x-r,y-r,2*r+1,2*r+1,berry)
        oval(x-r+1,y-r,2*r-1,r+2,red)
        rect(x-r+2,y-r+1,r,2,pink)
        rect(x,y-1,2,2,sun)
    def unfurl(f):
        r=[3,4,6,7,8,7,5,4][f]
        x=[14,14,15,16,17,18,17,15][f]
        line([(16,27),(x,11)],moss,3)
        oval(6,17,10,6,teal)
        oval(16,20,10,5,sage)
        bloom(x,11,r)
        rect(x-1,12,3,2,red)
    if name=="rose":
        unfurl(0)
    elif name=="bunch":
        for x,y in [(8,12),(23,11),(16,7),(16,15)]:
            line([(x,y),(16,27)],moss,2)
            bloom(x,y,5)
        draw.polygon([(7,16),(22,17),(18,27),(13,27)],fill=wood)
        rect(11,21,10,3,sun)
    elif name=="shears":
        line([(9,24),(21,4)],teal,3)
        line([(23,24),(9,6)],sage,3)
        for x in (5,17):
            draw.ellipse((x,18,x+9,27),outline=red,width=3)
        rect(14,13,4,4,sun)
    elif name=="urn":
        oval(8,11,16,15,wood)
        rect(7,8,18,6,soil)
        rect(9,8,14,2,sun)
        rect(9,25,14,3,wood)
        rect(11,14,3,7,cream)
    elif name=="ribbon":
        oval(4,7,20,18,plum)
        oval(8,10,12,12,pink)
        oval(11,13,6,6,berry)
        rect(17,20,11,5,red)
        rect(24,24,4,4,berry)
    elif name=="tag":
        draw.polygon([(7,11),(14,5),(25,5),(25,26),(7,26)],fill=cream,outline=soil,width=2)
        line([(3,5),(13,11)],teal)
        rect(12,14,10,3,red)
        rect(12,20,7,2,soil)
    elif name=="packet":
        rect(7,5,18,22,berry)
        rect(9,10,14,15,cream)
        rect(9,6,14,2,pink)
        oval(13,17,8,5,moss)
        bloom(15,15,4)
    elif name=="can":
        draw.ellipse((19,11,28,22),outline=teal,width=3)
        line([(14,22),(5,11)],moss,4)
        rect(3,9,6,3,teal)
        rect(10,13,13,14,teal)
        rect(12,15,3,10,sage)
        draw.arc((11,5,22,16),180,360,teal,2)
    elif name=="arch":
        draw.arc((4,4,27,27),180,360,wood,4)
        for x in (4,24): rect(x,14,4,14,wood)
        for x,y in [(6,18),(9,10),(16,6),(23,10),(25,18)]:
            bloom(x,y,3)
    elif name=="wreath":
        draw.ellipse((4,4,27,27),outline=moss,width=6)
        for x,y in [(7,21),(15,6),(24,15),(18,24),(7,13)]:
            bloom(x,y,4)
    elif name=="barrow":
        rect(3,15,21,8,wood)
        rect(22,16,7,3,cream)
        oval(6,19,11,10,soil)
        oval(9,22,5,4,sun)
        rect(20,21,3,7,wood)
        for x in (7,13,19): bloom(x,12,4)
    elif name=="apron":
        draw.arc((11,3,20,12),180,360,pink,3)
        rect(10,8,12,12,plum)
        rect(6,16,20,11,plum)
        rect(10,17,12,7,pink)
        rect(15,17,2,7,berry)
    elif name=="basket":
        draw.arc((7,4,24,25),180,360,soil,3)
        rect(5,14,22,13,wood)
        for y in (16,21): rect(5,y,22,2,sun)
        for x in (8,15,22): rect(x,14,2,12,soil)
    elif name=="sprig":
        line([(8,27),(22,6)],teal,3)
        oval(7,10,8,10,moss)
        oval(15,15,11,6,sage)
        oval(18,4,8,9,red)
        rect(20,4,4,4,pink)
    elif name=="stand":
        for x in (7,23): rect(x,7,3,20,soil)
        rect(5,18,22,10,teal)
        for i in range(6): rect(4+4*i,6,4,7,red if i%2 else wood)
        for x in (10,16,22): bloom(x,17,3)
    else:
        rect(7,6,18,19,wood)
        rect(9,8,14,15,teal)
        for x in (7,22): rect(x,25,3,3,soil)
        bloom(16,13,4)
        rect(11,19,10,2,cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["roseloop."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["flowers","shop","rose",name],
        theme=["village","garden"], file=f"portable/roseloop/{name}.png",
        preview=f"portable/roseloop/{name}.png", version="0.1.0", style="pixel-art",
        source="source/roseloop.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




blooming=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    unfurl(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'rose.png').tobytes()
    unique.add(cell.tobytes())
    blooming.paste(cell,(32*frame,0))
assert len(unique)==8
blooming.save(out/"blooming.png")
records["roseloop.rose"]["animations"]={"unfurl":dict(file="portable/roseloop/blooming.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"roseloop.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Florist Shop Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"roseloop-v0.1.0-contact-sheet.png")

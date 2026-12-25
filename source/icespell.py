"""Draw sixteen icespell sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/icespell")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["spell","diadem","seal","throne","scepter","mantle","harp","sled","mirror","goblet","gate","shards","key","scroll","wisp","gem"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,soil,wood,cream,sun,pink,red,berry,sage,moss,teal,plum="#172940","#304563","#728ca0","#ffe8b8","#f9c145","#9ad9ee","#9e63bd","#5b378b","#d6ebee","#2181ac","#194679","#894168"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    def jewel(x,y,r,a,b):
        draw.polygon([(x,y-r),(x+r,y),(x,y+r),(x-r,y)],a)
        draw.polygon([(x,y-r),(x,y+1),(x-r,y)],b)
    def crystal(f):
        r=[6,8,10,11,10,9,8,7][f]
        for u,v in [(1,0),(0,1),(-1,0),(0,-1)]:
            def p(a,b): return 16+u*a+v*b,16+v*a-u*b
            line([p(0,0),p(r,0)],moss,3)
            for s in (-1,1): line([p(r-5,0),p(r-2,3*s)],pink)
            jewel(*p(r,0),2,berry if f<4 else red,sage)
        jewel(16,16,r//2,red,sage)
    if name=="spell": crystal(0)
    elif name=="diadem":
        for x in (7,16,25):
            line([(x,19),(x,8)],sun,4)
            jewel(x,9,4,berry,pink)
        rect(6,16,21,7,sun)
        jewel(16,19,5,red,sage)
    elif name=="seal":
        oval(5,5,22,22,teal)
        oval(7,7,18,18,moss)
        line([(10,16),(16,10),(22,16),(16,22),(10,16)],sage)
        rect(15,13,3,6,sun)
    elif name=="throne":
        rect(9,7,15,21,teal)
        for x in (8,15,22): rect(x,4 if x==15 else 6,4,14,moss)
        rect(11,9,10,11,berry)
        rect(7,19,19,5,red)
        for x in (5,23): rect(x,16,5,9,pink)
        jewel(16,12,3,sun,cream)
    elif name=="scepter":
        line([(6,26),(21,11)],sun,4)
        jewel(21,10,6,berry,red)
        jewel(21,10,3,moss,sage)
        rect(5,24,5,4,teal)
    elif name=="mantle":
        draw.polygon([(11,8),(21,8),(28,27),(4,27)],berry)
        draw.polygon([(16,8),(23,25),(9,25)],red)
        rect(8,6,17,5,pink)
        jewel(16,10,3,sun,cream)
    elif name=="harp":
        for x in (10,14,18): rect(x,9,2,15,sun)
        line([(6,8),(21,23),(23,7),(16,6),(12,9),(6,8)],teal,4)
        rect(9,23,17,4,moss)
    elif name=="sled":
        for y in (14,21): line([(5,y),(8,y+3),(27,y+3)],moss,3)
        rect(9,12,16,5,red)
        rect(10,16,3,7,teal)
        rect(21,16,3,7,teal)
        rect(22,6,4,10,berry)
    elif name=="mirror":
        rect(14,16,4,12,sun)
        oval(7,4,18,19,berry)
        oval(9,6,14,15,pink)
        line([(12,15),(18,9)],sage)
        rect(12,25,8,3,red)
    elif name=="goblet":
        rect(14,15,4,11,teal)
        rect(9,24,14,3,moss)
        oval(7,5,18,15,moss)
        rect(7,6,18,4,sun)
        jewel(16,14,4,berry,pink)
    elif name=="gate":
        for x in (5,22):
            rect(x,9,5,18,teal)
            rect(x-1,22,7,5,moss)
        rect(5,8,22,5,pink)
        rect(10,6,12,4,moss)
        jewel(16,8,5,red,sage)
    elif name=="shards":
        for x,y in ((4,16),(19,13),(11,5)):
            draw.polygon([(x,26),(x,y+5),(x+4,y),(x+8,y+4),(x+8,26)],teal)
            rect(x+2,y+4,3,20-y,pink)
        rect(5,24,22,3,moss)
    elif name=="key":
        line([(8,24),(20,12)],sun,4)
        for x in (7,11): line([(x,23-x+7),(x+4,27-x+7)],sun,2)
        jewel(21,10,7,berry,red)
        rect(19,8,4,4,pink)
    elif name=="scroll":
        rect(9,6,14,20,sage)
        for y in (5,23): rect(6,y,20,4,teal)
        for y in (10,13,16): rect(12,y,8,2,moss)
        jewel(21,20,5,berry,red)
    elif name=="wisp":
        oval(7,10,18,17,teal)
        oval(10,8,13,16,moss)
        line([(16,15),(12,10),(18,4)],pink,3)
        for x in (12,18): rect(x,16,2,4,sage)
    else:
        draw.polygon([(4,12),(16,5),(28,12),(16,26)],berry)
        draw.polygon([(4,12),(16,5),(28,12)],pink)
        draw.polygon([(10,12),(22,12),(16,26)],red)
        rect(12,9,6,2,sage)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["icespell."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["frost","court","palace",name],
        theme=["ice","fantasy"], file=f"portable/icespell/{name}.png",
        preview=f"portable/icespell/{name}.png", version="0.1.0", style="pixel-art",
        source="source/icespell.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




pulse=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    crystal(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'spell.png').tobytes()
    unique.add(cell.tobytes())
    pulse.paste(cell,(32*frame,0))
assert len(unique)==8
pulse.save(out/"pulse.png")
records["icespell.spell"]["animations"]={"crystal":dict(file="portable/icespell/pulse.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"icespell.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Frost Court Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"icespell-v0.1.0-contact-sheet.png")

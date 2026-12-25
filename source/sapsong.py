"""Draw sixteen sapsong sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/sapsong")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["samara","leaf","stump","trail","cakes","butter","mold","jug","flight","ticket","banner","urn","fork","fudge","waffle","basket"]):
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
    def drift(f):
        x=[16,19,21,19,16,13,11,13][f]
        y=7+2*f
        for s in (-1,1):
            d=[10,8,5,3,7,9,6,4][f]
            line([(x,y+3),(x+s*d,y-3)],wood,3)
            line([(x+2*s,y+1),(x+s*d,y-4)],sun if s>0 else red,3)
            oval(x+s*2-2,y,5,6,soil)
    def leaf(x,y):
        draw.polygon([(x,y-9),(x+3,y-3),(x+8,y-6),(x+6,y),(x+10,y+2),(x+4,y+5),(x+4,y+7),(x-4,y+7),(x-4,y+5),(x-10,y+2),(x-6,y),(x-8,y-6),(x-3,y-3)],red)
        line([(x,y-4),(x,y+10)],wood)
        line([(x-5,y),(x,y+4),(x+5,y)],sun)
    if name=="samara": drift(0)
    elif name=="leaf": leaf(16,15)
    elif name=="stump":
        rect(7,13,18,14,soil)
        oval(6,8,20,12,wood)
        oval(8,10,16,8,sun)
        oval(11,12,10,4,wood)
        line([(17,15),(13,6)],moss)
        oval(8,4,8,5,sage)
    elif name=="trail":
        rect(14,4,4,24,soil)
        draw.polygon([(6,8),(21,8),(27,14),(21,19),(6,19)],wood)
        line([(10,13),(21,13)],cream)
        line([(18,10),(21,13),(18,16)],cream)
    elif name=="cakes":
        oval(4,16,24,12,teal)
        for j in range(3):
            oval(5,14-4*j,22,11,soil)
            oval(5,13-4*j,22,10,sun)
        rect(12,7,7,4,cream)
        rect(20,11,3,9,wood)
    elif name=="butter":
        draw.polygon([(4,17),(11,11),(27,13),(23,23),(5,22)],teal)
        rect(9,10,14,9,wood)
        rect(9,8,14,8,sun)
        rect(10,9,7,2,cream)
    elif name=="mold":
        rect(4,4,24,24,wood)
        rect(5,5,22,21,soil)
        leaf(16,15)
    elif name=="jug":
        oval(15,9,13,13,soil)
        oval(17,11,9,9,cream)
        oval(5,11,17,17,wood)
        rect(10,6,8,10,wood)
        rect(9,4,10,4,soil)
        rect(7,17,12,6,sun)
    elif name=="flight":
        rect(4,20,24,6,soil)
        for x,c in [(5,sun),(13,wood),(21,berry)]:
            rect(x,9,6,12,moss)
            rect(x+1,13,4,7,c)
            rect(x,9,6,2,teal)
    elif name=="ticket":
        rect(4,9,24,14,berry)
        rect(5,10,22,11,sun)
        for y in range(10,22,3): rect(19,y,1,2,berry)
        oval(8,12,8,8,red)
    elif name=="banner":
        for x in (5,25): rect(x,6,3,22,soil)
        line([(5,7),(16,12),(26,7)],wood)
        for x,y,c in [(6,8,sun),(13,11,red),(20,8,sage)]: draw.polygon([(x,y),(x+6,y),(x+3,y+8)],c)
    elif name=="urn":
        rect(8,24,16,3,ink)
        rect(12,17,8,8,soil)
        oval(7,6,18,15,wood)
        rect(7,5,18,4,sun)
        rect(14,3,5,3,soil)
        rect(4,14,9,3,sun)
        rect(4,16,3,4,red)
    elif name=="fork":
        for x in (10,15,20): rect(x,5,3,10,ink)
        rect(10,13,13,4,teal)
        rect(14,15,5,12,wood)
    elif name=="fudge":
        for x,y in [(4,15),(17,15),(10,6)]:
            rect(x,y,10,11,soil)
            rect(x,y,10,7,wood)
            rect(x+1,y+1,7,2,sun)
    elif name=="waffle":
        oval(5,5,22,22,wood)
        for x in (10,15,20):
            for y in (10,15,20): rect(x,y,3,3,sun)
    else:
        oval(5,12,22,14,wood)
        for x in (9,16,23): line([(16,20),(x,7)],red,3)
        rect(4,14,24,4,soil)
        rect(11,18,10,6,sun)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["sapsong."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["maple","festival","autumn",name],
        theme=["autumn","farm"], file=f"portable/sapsong/{name}.png",
        preview=f"portable/sapsong/{name}.png", version="0.1.0", style="pixel-art",
        source="source/sapsong.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




fall=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    drift(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'samara.png').tobytes()
    unique.add(cell.tobytes())
    fall.paste(cell,(32*frame,0))
assert len(unique)==8
fall.save(out/"fall.png")
records["sapsong.samara"]["animations"]={"drift":dict(file="portable/sapsong/fall.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"sapsong.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Maple Festival Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"sapsong-v0.1.0-contact-sheet.png")

"""Draw sixteen flockfeed sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/flockfeed")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["goose","hatch","flight","track","gate","rail","house","pool","feeder","grain","clutch","egg","quill","reed","basket","rake"]):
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
    feather,beak,hay,pond,bark="#fff9df","#fc8136","#ebb456","#60c3ba","#823d35"
    def neck(f):
        h=[9,8,6,4,3,5,7,10][f]
        for x in (11,17):rect(x,23,3,5,beak)
        poly([(3,14),(13,19),(8,21)],feather)
        oval(5,14,18,11,feather);oval(7,15,11,7,cream)
        line([(8,17),(14,19),(10,19)],wood,1)
        rect(18,h+3,5,15-h,feather)
        oval(17,h,9,8,feather);rect(22,h+2,2,2,ink)
        rect(24,h+4,5,2,beak)
        rect(24,h+(8 if f in (3,4,5) else 6),4,1,beak)
    def roof():
        poly([(3,14),(16,3),(29,14)],teal)
        line([(4,14),(16,5),(28,14)],moss)
    def straw():
        oval(3,13,26,15,bark);oval(4,13,24,10,hay)
        for i in range(4):line([(6+i*5,20),(11+i*5,24)],wood)
    if name=="goose":neck(0)
    elif name=="hatch":
        oval(5,13,19,12,hay);oval(13,6,12,13,sun)
        rect(23,11,5,4,beak);rect(20,9,2,2,ink);oval(6,14,10,7,cream)
    elif name=="flight":
        for s in (-1,1):
            poly([(16,18),(16+s*13,4),(16+s*12,17),(16,23)],feather)
            for j in range(3):rect(15+s*(6+j*3),13-j,2,5,cream)
        oval(12,8,8,18,feather);rect(14,5,4,5,beak)
    elif name=="track":
        poly([(5,9),(12,14),(16,3),(20,14),(27,9),(16,27)],beak)
        line([(16,9),(16,25)],hay)
    elif name=="gate":
        for x in (4,23):rect(x,7,5,21,bark)
        rect(3,8,26,4,wood);rect(10,5,12,10,teal)
        oval(12,9,7,4,feather);rect(17,7,2,5,feather)
    elif name=="rail":
        for x in (4,23):rect(x,4,4,23,wood)
        for y in (9,20):rect(3,y,26,4,hay)
        line([(6,11),(16,22),(24,11)],bark)
    elif name=="house":
        rect(6,13,20,14,wood);rect(11,15,10,12,bark);roof()
    elif name=="pool":
        oval(3,5,26,20,wood);oval(5,6,22,16,pond)
        for i in range(3):rect(10,18+i*4,12,3,hay)
        rect(9,11,6,2,feather)
    elif name=="feeder":
        oval(3,18,26,10,bark);oval(5,18,22,7,hay)
        poly([(7,12),(25,12),(20,22),(12,22)],teal);roof()
    elif name=="grain":
        for i in range(4):
            for j in range(3):oval(4+i*5+j,7+6*j+i%2,4,5,hay if i%2 else sun)
    elif name=="clutch":
        straw()
        for x in (7,13,19):oval(x,8+x%3,7,11,feather)
    elif name=="egg":
        oval(7,4,18,24,cream);oval(10,5,13,18,feather)
        line([(8,14),(12,18),(17,14),(21,17),(24,13)],bark)
    elif name=="quill":
        poly([(6,24),(10,8),(27,3),(23,19)],teal)
        poly([(7,23),(11,9),(26,4),(22,18)],feather)
        line([(5,27),(22,10)],wood)
        for i in range(2):line([(14+i*4,21-i*4),(23+i*2,19-i*4)],cream,1)
    elif name=="reed":
        for i in range(3):
            rect(8+i*7,10+i*2,2,16-i*2,moss)
            oval(7+i*7,4+i*2,4,10,bark)
        rect(4,25,24,3,pond)
    elif name=="basket":
        line([(7,19),(7,10),(13,4),(19,4),(25,10),(25,19)],wood)
        straw()
    else:
        for x in (4,14,24):rect(x,13,4,14,beak)
        rect(4,12,24,4,beak);rect(14,4,4,11,wood);rect(12,4,8,3,bark)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["flockfeed."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["goose","meadow","farm",name],
        theme=["goose","meadow"], file=f"portable/flockfeed/{name}.png",
        preview=f"portable/flockfeed/{name}.png", version="0.1.0", style="pixel-art",
        source="source/flockfeed.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




honking=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    neck(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'goose.png').tobytes()
    unique.add(cell.tobytes())
    honking.paste(cell,(32*frame,0))
assert len(unique)==8
honking.save(out/"honking.png")
records["flockfeed.goose"]["animations"]={"neck":dict(file="portable/flockfeed/honking.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"flockfeed.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Goose Meadow Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"flockfeed-v0.1.0-contact-sheet.png")

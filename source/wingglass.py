"""Draw sixteen wingglass sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/wingglass")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["moth","emperor","comet","ember","frost","dusk","perch","altar","niche","gate","lamp","pool","cocoon","shards","dust","moon"]):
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
    lead,stone,glass,amber,wine,iris="#221837","#80708c","#33b6a3","#ebad60","#b32959","#6766b7"
    def wings(w,h,c,b,tail,peak):
        for s in (-1,1):
            u=16+s*w
            v=16+s*(w*2//3)
            poly([(16,15),(v,peak),(u,peak+2),(u-s,13),(16,18)],c)
            poly([(16,16),(v,14),(v+s,h),(16+s*3,h+tail),(16,21)],b)
            line([(16,16),(u,peak+2)],lead,1)
            rect(v-1,9,3,3,cream)
        rect(14,9,4,14,lead)
        oval(13,8,6,6,amber)
        for s in (-1,1):line([(16,10),(16+s*4,6)],amber,1)
    def beat(f):
        w=(12,10,8,5,4,6,9,11)[f]
        wings(w,21,glass,iris,4,4)
    def plinth():
        rect(9,24,14,4,stone)
        rect(13,9,6,17,lead)
        rect(5,7,22,4,stone)
        rect(6,10,20,2,amber)
    def jewel(x,y,c):
        poly([(x,y-5),(x+4,y),(x,y+5),(x-4,y)],c)
        rect(x-1,y-2,2,3,cream)
    if name=="moth":beat(0)
    elif name=="emperor":
        wings(10,24,wine,red,1,4)
        for x in (8,21):oval(x,17,5,5,amber)
    elif name=="comet":
        wings(12,19,iris,glass,9,6)
    elif name=="ember":
        wings(8,21,amber,wine,1,3)
        for s in (-1,1):poly([(16+s*5,13),(16+s*12,17),(16+s*5,21)],red)
    elif name=="frost":
        wings(12,22,stone,iris,2,6)
        for x in (6,20):oval(x,8,7,7,glass);oval(x+1,9,5,5,lead)
    elif name=="dusk":
        wings(11,18,iris,wine,9,7)
        for s in (-1,1):line([(16+s*3,20),(16+s*4,27)],amber,1)
    elif name=="perch":
        plinth()
        for x in (9,23):jewel(x,15,glass)
    elif name=="altar":
        plinth()
        for x in (9,21):line([(x,25),(16,10)],stone,3)
        jewel(16,18,wine)
    elif name=="niche":
        line([(6,18),(6,10),(16,3),(26,10),(26,18)],iris,3)
        rect(5,17,22,4,stone);rect(13,21,6,7,lead)
        jewel(16,12,glass)
    elif name=="gate":
        line([(5,27),(5,11),(16,4),(27,11),(27,27)],stone,4)
        for x in (6,25):jewel(x,19,glass)
    elif name=="lamp":
        rect(14,16,4,12,stone)
        rect(8,7,16,13,lead);jewel(16,13,glass)
        poly([(6,8),(16,3),(26,8)],iris)
    elif name=="pool":
        oval(3,6,26,21,stone);oval(5,8,22,17,glass)
        for x,y in ((6,16),(16,9),(25,16),(16,23)):line([(16,16),(x,y)],amber)
    elif name=="cocoon":
        oval(9,3,14,25,glass)
        for j in range(4):line([(10,10+4*j),(21,7+4*j)],lead,2)
    elif name=="shards":
        for x,y,c in ((7,18,glass),(15,10,wine),(23,20,iris)):jewel(x,y,c)
    elif name=="dust":
        for x,y in ((6,9),(14,20),(19,5),(24,15),(7,25)):
            rect(x-3,y,7,1,amber);rect(x,y-3,1,7,iris)
    else:
        oval(4,4,24,24,iris);oval(8,5,18,17,lead);jewel(17,13,amber)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["wingglass."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["moth","glass","sanctuary",name],
        theme=["moth","glass"], file=f"portable/wingglass/{name}.png",
        preview=f"portable/wingglass/{name}.png", version="0.1.0", style="pixel-art",
        source="source/wingglass.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flutter=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    beat(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'moth.png').tobytes()
    unique.add(cell.tobytes())
    flutter.paste(cell,(32*frame,0))
assert len(unique)==8
flutter.save(out/"flutter.png")
records["wingglass.moth"]["animations"]={"beat":dict(file="portable/wingglass/flutter.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"wingglass.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Stained Glass Moth Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"wingglass-v0.1.0-contact-sheet.png")

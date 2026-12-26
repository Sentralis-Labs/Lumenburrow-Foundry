"""Draw sixteen lostpage sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/lostpage")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["folio","reading","chain","font","stacks","rails","passage","key","reliquary","tube","vessel","dial","quill","inkwell","scroll","seal"]):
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
    stone,slate,shadow,gold,ruby,sea,foam,page="#797384","#514962","#231c36","#efbc6e","#ba345a","#237c83","#60dbbf","#ffe8c2"
    def waves(f=0):
        for j in range(6):
            rect(4+4*j,20+(j+f)%3,4,6,sea)
            rect(4+4*j,20+(j+f)%3,4,1,foam)
    def book(u,v):
        rect(u,v,16,17,ruby);rect(u,v,3,17,slate)
        for h in (2,13):rect(u,v+h,16,2,gold)
        poly([(u+5,v+8),(u+9,v+5),(u+13,v+8),(u+9,v+11)],foam)
    def surface(f):
        book(8,(12,9,6,4,3,5,8,11)[f]);waves(f);rect(4,24,24,5,sea)
    def deck():
        waves()
        for u in (4,22):rect(u,14,6,11,stone)
        rect(7,16,18,5,slate)
    def arch():
        line([(6,21),(6,11),(16,4),(25,11),(25,21)],stone,4)
        rect(14,4,5,6,gold)
    if name=="folio":surface(0)
    elif name=="reading":
        deck();arch();rect(12,12,8,9,gold)
    elif name=="chain":
        deck()
        for u in (6,23):rect(u,5,3,15,slate)
        for j in range(4):rect(7,7+j*3,17,1,gold)
    elif name=="font":
        deck()
        for u in (4,19):
            oval(u,8,9,8,stone);oval(u,7,9,5,foam)
    elif name=="stacks":
        deck()
        rect(5,5,22,13,shadow)
        for j in range(6):rect(7+3*j,6+j%3,2,9-j%3,(gold,ruby,foam)[j%3])
    elif name=="rails":
        deck()
        for u in range(6,27,4):rect(u,8,2,10,stone)
        rect(4,8,24,2,gold)
    elif name=="passage":
        deck();arch()
        line([(11,17),(11,12),(16,9),(21,12),(21,17)],slate)
    elif name=="key":
        oval(9,3,14,14,gold);oval(12,6,8,8,shadow)
        rect(15,12,3,16,gold);rect(17,19,6,3,ruby);rect(17,24,4,3,ruby)
    elif name=="reliquary":
        rect(9,10,14,12,sea)
        for u in (10,15,20):rect(u,10,2,12,gold)
        poly([(6,10),(16,3),(26,10)],slate);rect(6,21,20,6,stone)
    elif name=="tube":
        rect(4,10,24,10,sea)
        for u in (5,9,20,24):rect(u,9,2,12,gold)
        oval(12,12,8,8,ruby)
    elif name=="vessel":
        oval(7,11,18,16,slate);rect(13,6,6,10,slate)
        rect(12,6,8,3,gold);oval(13,3,6,5,foam);rect(11,15,3,6,foam)
    elif name=="dial":
        oval(4,4,24,24,gold);oval(7,7,18,18,sea)
        line([(11,22),(21,9)],ruby,3);oval(13,13,6,6,foam)
    elif name=="quill":
        line([(6,26),(24,5)],gold)
        poly([(8,23),(12,6),(27,3),(23,16)],slate)
        poly([(10,20),(14,8),(25,5),(21,14)],page)
        line([(10,20),(21,10)],slate,1)
    elif name=="inkwell":
        rect(8,12,16,15,slate);rect(11,7,10,6,stone)
        oval(10,5,12,7,shadow);rect(10,16,12,5,sea)
    elif name=="scroll":
        rect(7,6,18,20,slate);rect(8,6,16,20,page)
        for v in (5,23):rect(5,v,22,4,gold)
        for j in range(3):rect(10,11+4*j,11-j*2,2,slate)
    else:
        oval(4,4,24,24,ruby)
        poly([(16,6),(23,16),(16,25),(9,16)],gold)
        oval(13,12,6,8,sea)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["lostpage."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["gothic","archive","relic",name],
        theme=["gothic","archive"], file=f"portable/lostpage/{name}.png",
        preview=f"portable/lostpage/{name}.png", version="0.1.0", style="pixel-art",
        source="source/lostpage.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




surfacing=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    surface(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'folio.png').tobytes()
    unique.add(cell.tobytes())
    surfacing.paste(cell,(32*frame,0))
assert len(unique)==8
surfacing.save(out/"surfacing.png")
records["lostpage.folio"]["animations"]={"surface":dict(file="portable/lostpage/surfacing.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"lostpage.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Drowned Archive Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"lostpage-v0.1.0-contact-sheet.png")

"""Draw sixteen reelcrop sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/reelcrop")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["combine","tractor","silo","auger","wagon","wheat","bale","dryer","moisture","elevator","scale","sprayer","sack","stubble","diesel","seeder"]):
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
    steel,tire,leaf,hull,grain,glass,light="#7d8898","#242637","#7fb547","#26624c","#f8bd52","#7fd7d5","#ffefbe"
    def spin(f):
        rect(4,7,11,12,hull)
        rect(4,5,12,4,leaf)
        rect(15,6,8,14,leaf)
        rect(16,7,6,7,glass)
        rect(14,4,10,3,light)
        rect(4,15,18,3,leaf)
        for x,y,r in [(4,17,8),(11,15,12)]:
            oval(x,y,r,r,tire)
            oval(x+2,y+2,r-4,r-4,grain)
        oval(20,15,10,10,tire)
        for j in (0,2,4,6):
            x,y=[(0,-4),(3,-3),(4,0),(3,3),(0,4),(-3,3),(-4,0),(-3,-3)][(j+f)%8]
            line([(24,20),(24+x,20+y)],red if j==0 else grain,2)
        rect(22,25,8,2,wood)
    if name=="combine":spin(0)
    elif name=="tractor":
        rect(5,14,22,8,leaf)
        rect(6,6,12,12,hull)
        rect(8,7,8,8,glass)
        rect(4,4,16,3,light)
        rect(23,7,2,8,tire)
        for x,y,r in [(3,14,14),(19,18,10)]:
            oval(x,y,r,r,tire)
            oval(x+3,y+3,r-6,r-6,grain)
    elif name=="silo":
        rect(7,9,18,19,steel)
        poly([(5,10),(16,3),(27,10)],red)
        for y in range(11,27,4):rect(7,y,18,2,light)
        rect(19,9,2,19,tire)
    elif name=="auger":
        line([(6,24),(24,6)],red,6)
        line([(6,26),(16,16),(24,26)],steel)
        rect(22,4,6,9,steel)
        rect(3,19,10,4,grain)
    elif name=="wagon":
        poly([(3,7),(28,7),(23,21),(9,21)],red)
        rect(3,6,26,3,grain)
        rect(6,20,22,2,tire)
        oval(10,17,11,11,tire)
        oval(13,20,5,5,steel)
    elif name=="wheat":
        line([(7,27),(25,6)],wood)
        for i in range(4):
            x,y=9+4*i,22-4*i
            oval(x-4,y-7,5,8,grain)
            oval(x+1,y,7,5,grain)
        oval(22,3,6,6,grain)
    elif name=="bale":
        rect(10,6,12,20,wood)
        oval(14,6,15,20,grain)
        oval(3,6,16,20,grain)
        oval(6,9,10,14,wood)
        oval(8,11,6,10,grain)
        rect(20,6,2,20,hull)
    elif name=="dryer":
        rect(4,7,24,20,red)
        for x in (6,19):rect(x,3,7,5,steel)
        for y in (9,12):rect(5,y,22,2,light)
        for x in (5,17):
            oval(x,16,10,10,tire)
            line([(x+2,18),(x+7,23)],steel)
            line([(x+2,23),(x+7,18)],steel)
    elif name=="moisture":
        poly([(16,3),(25,17),(7,17)],glass)
        oval(7,11,18,18,glass)
        line([(11,17),(12,22),(16,24)],light)
    elif name=="elevator":
        for x in (7,16):
            rect(x,6,7,21,steel)
            for y in range(10,26,5):rect(x,y,7,2,tire)
        rect(5,4,20,5,red)
        line([(21,8),(28,19)],steel,3)
        rect(4,25,22,3,tire)
    elif name=="scale":
        rect(4,20,24,6,steel)
        rect(6,8,3,14,tire)
        rect(4,5,17,9,tire)
        for i in (6,11,16):rect(i,7,3,5,leaf)
    elif name=="sprayer":
        for x in (9,20):rect(x,15,4,11,tire)
        rect(8,7,16,13,hull)
        rect(10,9,12,6,light)
        rect(3,16,26,3,leaf)
        for x in (4,15,26):rect(x,19,2,4,glass)
    elif name=="sack":
        oval(5,9,22,20,wood)
        rect(8,4,16,6,wood)
        rect(10,9,12,3,tire)
        oval(11,15,10,9,light)
        rect(15,16,2,6,leaf)
    elif name=="stubble":
        rect(3,22,26,5,soil)
        for i in range(5):
            x=6+5*i
            line([(x,22),(x-2,11-i%3*3)],grain)
            line([(x,22),(x+2,15)],wood)
    elif name=="diesel":
        rect(6,9,21,19,red)
        rect(7,5,6,5,tire)
        rect(16,4,10,3,steel)
        rect(24,5,2,5,steel)
        line([(11,13),(22,24)],wood,3)
        line([(11,24),(22,13)],wood,3)
    else:
        rect(5,11,22,14,hull)
        rect(4,8,24,5,leaf)
        for i in range(4):rect(7+5*i,16,3,11,steel)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["reelcrop."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["grain","machinery","harvest",name],
        theme=["grain","machinery"], file=f"portable/reelcrop/{name}.png",
        preview=f"portable/reelcrop/{name}.png", version="0.1.0", style="pixel-art",
        source="source/reelcrop.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




reap=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    spin(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'combine.png').tobytes()
    unique.add(cell.tobytes())
    reap.paste(cell,(32*frame,0))
assert len(unique)==8
reap.save(out/"reap.png")
records["reelcrop.combine"]["animations"]={"spin":dict(file="portable/reelcrop/reap.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"reelcrop.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Grain Farm Machinery Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"reelcrop-v0.1.0-contact-sheet.png")

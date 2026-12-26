"""Draw sixteen mallcard sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/mallcard")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["terminal","bag","till","price","dress","hanger","sneaker","mirror","shirt","map","receipt","divider","planter","entry","parcel","card"]):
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
    slate,navy,glass,ocean,coral,ivory="#62718d","#262239","#a7e1e2","#267087","#ec5250","#fff1da"
    def reader(f):
        rect(4,7,18,22,navy)
        rect(6,9,14,8,glass)
        for x in (7,11,15):
            for y in (19,23):rect(x,y,3,3,coral if x==15 else ivory)
        y=(14,10,6,3,4,8,13,17)[f]
        rect(18,y,11,11,ocean)
        rect(18,y+2,11,3,navy)
        rect(21,y+7,4,2,sun)
        if f in (3,4,5):
            line([(9,12),(12,15),(17,10)],moss,2)
    if name=="terminal":reader(0)
    elif name=="bag":
        oval(9,3,14,16,navy)
        oval(12,6,8,11,cream)
        rect(5,10,22,18,coral)
        rect(21,10,6,18,berry)
        rect(9,15,8,5,ivory)
    elif name=="till":
        rect(6,3,20,13,navy)
        rect(8,5,16,9,ocean)
        for j in range(3):rect(10,6+3*j,6+j*2,2,glass)
        rect(13,16,6,4,slate)
        rect(3,20,26,8,navy)
        rect(9,22,14,2,ivory)
    elif name=="price":
        poly([(3,14),(14,3),(27,4),(28,16),(15,28)],coral)
        oval(19,7,5,5,navy)
        line([(10,14),(17,21)],ivory,3)
        rect(10,19,3,3,sun)
        rect(15,13,3,3,sun)
    elif name=="dress":
        poly([(10,4),(13,4),(16,8),(19,4),(22,4),(20,14),(27,26),(5,26),(12,14)],berry)
        poly([(14,16),(18,16),(22,26),(10,26)],coral)
        rect(11,13,10,3,sun)
    elif name=="hanger":
        line([(12,7),(14,4),(19,4),(20,8),(16,11),(16,14)],navy,2)
        line([(16,13),(4,21),(4,24),(28,24),(28,21),(16,13)],ocean,3)
    elif name=="sneaker":
        poly([(3,9),(10,12),(15,7),(21,15),(28,18),(28,24),(3,24)],ocean)
        rect(3,22,26,4,ivory)
        rect(4,17,8,3,coral)
        for j in range(3):rect(12+j*2,12+j*3,5,2,glass)
    elif name=="mirror":
        rect(6,3,20,24,navy)
        rect(9,5,14,20,glass)
        for x in (5,24):
            for j in range(4):rect(x,5+6*j,3,3,sun)
        for y in (8,13):line([(12,y+6),(19,y)],ivory)
    elif name=="shirt":
        poly([(3,11),(10,5),(14,5),(16,8),(19,5),(22,5),(28,11),(24,16),(21,14),(21,27),(10,27),(10,14),(7,16)],ocean)
        rect(10,17,12,4,glass)
        rect(16,11,4,3,ivory)
    elif name=="map":
        rect(6,3,20,24,navy)
        rect(8,5,16,17,ivory)
        for j in range(3):
            rect(10,6+j*5,4,4,coral)
            rect(16,6+j*5,7,4,slate if j else sun)
        rect(4,27,24,2,slate)
    elif name=="receipt":
        rect(7,3,18,23,ivory)
        for j in range(3):rect(7+j*6,25,3,3,ivory)
        for j in range(4):rect(10,6+j*4,12-2*j,2,slate)
        rect(17,21,5,2,coral)
    elif name=="divider":
        rect(4,10,24,13,glass)
        rect(4,14,24,2,ivory)
        for x in (3,15,26):rect(x,7,3,19,slate)
        rect(3,6,26,4,navy)
    elif name=="planter":
        for x,y in ((4,7),(12,3),(19,9)):
            oval(x,y,9,12,moss)
            rect(x+4,y+2,3,12,sage)
        rect(3,16,26,4,slate)
        rect(5,20,22,7,ivory)
    elif name=="entry":
        for x in (4,22):
            rect(x,8,6,20,ocean)
            for j in range(3):rect(x+1,12+j*5,4,2,glass)
        rect(3,4,26,7,navy)
        for x in (10,15,20):rect(x,6,3,3,sun)
    elif name=="parcel":
        rect(4,7,24,20,wood)
        rect(4,7,24,6,sun)
        rect(13,7,5,20,cream)
        rect(19,17,6,4,ivory)
    else:
        rect(3,7,26,18,ocean)
        rect(3,10,26,4,navy)
        rect(6,17,7,5,sun)
        for x in (17,21,25):rect(x,20,2,2,glass)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["mallcard."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["mall","shopping","fashion",name],
        theme=["mall","shopping"], file=f"portable/mallcard/{name}.png",
        preview=f"portable/mallcard/{name}.png", version="0.1.0", style="pixel-art",
        source="source/mallcard.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




swipe=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    reader(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'terminal.png').tobytes()
    unique.add(cell.tobytes())
    swipe.paste(cell,(32*frame,0))
assert len(unique)==8
swipe.save(out/"swipe.png")
records["mallcard.terminal"]["animations"]={"reader":dict(file="portable/mallcard/swipe.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"mallcard.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Mall Shopping Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"mallcard-v0.1.0-contact-sheet.png")

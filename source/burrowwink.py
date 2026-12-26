"""Draw sixteen burrowwink sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/burrowwink")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["rabbit","lop","lookout","digger","kit","gatherer","door","window","pantry","cot","hearth","bench","carrot","clover","basket","jam"]):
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
    honey,toffee,bark,linen,blush,leaf="#eead62","#b76a40","#582e3c","#fff4d9","#ff948f","#81ad49"
    def face(x,y,c,asleep=False):
        oval(x-8,y,17,13,c)
        for q in (-4,4):
            if asleep: rect(x+q-1,y+6,3,1,bark)
            else: rect(x+q-1,y+4,2,4,bark)
        oval(x-4,y+7,9,5,linen)
        rect(x-1,y+7,3,2,blush)
    def hop(f):
        d=[0,1,3,5,4,2,1,0][f]
        oval(10,17,13,12,honey)
        oval(8,25,7,4,linen)
        oval(18,25,7,4,linen)
        oval(10,3,5,13,honey)
        rect(12,5,2,8,blush)
        line([(19,14),(21+d,4+d)],honey,5)
        line([(19,14),(21+d,5+d)],blush,2)
        face(16,10,honey)
        rect(14,17,5,4,linen)
        rect(15,17+f%3,3,2,blush)
    if name=="rabbit": hop(0)
    elif name=="lop":
        oval(5,11,23,16,toffee)
        oval(3,9,14,6,honey)
        oval(17,9,12,6,honey)
        face(14,12,honey,True)
        for x in (7,17): oval(x,22,6,5,linen)
    elif name=="lookout":
        for x in (10,18): oval(x,2,5,12,linen)
        oval(10,16,13,13,linen)
        face(16,10,linen)
        rect(9,21,15,4,moss)
        rect(19,23,4,6,leaf)
    elif name=="digger":
        oval(12,9,17,16,toffee)
        oval(22,7,7,7,cream)
        for x in (4,13): oval(x,6,6,12,honey)
        face(12,12,honey)
        for x in (4,15): oval(x,22,8,5,bark)
    elif name=="kit":
        for x in (9,18):
            oval(x-1,4,8,12,honey)
            oval(x,5,6,10,linen)
        oval(7,10,19,15,honey)
        face(16,11,linen)
        rect(6,21,20,7,toffee)
        rect(4,20,24,3,honey)
        oval(12,21,8,6,leaf)
    elif name=="gatherer":
        for x in (6,19): oval(x,3,7,12,toffee)
        face(15,9,honey)
        for x in (6,13,20): oval(x,17,7,7,red)
        rect(6,22,21,6,wood)
        rect(5,22,23,2,honey)
    elif name=="door":
        oval(3,4,26,25,leaf)
        rect(3,15,26,14,moss)
        oval(7,9,18,17,bark)
        rect(7,17,18,12,bark)
        rect(11,17,10,12,ink)
    elif name=="window":
        oval(5,3,22,22,wood)
        oval(8,6,16,16,teal)
        rect(15,6,2,16,cream)
        rect(8,13,16,2,cream)
        rect(4,24,24,4,bark)
        for x in (5,21): oval(x,18,6,6,leaf)
    elif name=="pantry":
        rect(4,4,24,24,bark)
        for y in (7,17):
            for x,c in ((6,blush),(13,leaf),(20,sun)):
                rect(x,y,5,7,c)
                rect(x,y,5,2,cream)
            rect(4,y+7,24,3,honey)
    elif name=="cot":
        for x in (3,25):
            rect(x,11,4,17,wood)
            oval(x-1,7,6,6,honey)
        rect(6,20,20,4,bark)
        rect(6,16,20,4,linen)
        oval(6,12,9,6,cream)
        rect(14,14,11,7,leaf)
        rect(16,14,2,7,cream)
    elif name=="hearth":
        rect(6,7,20,20,soil)
        rect(4,10,24,4,honey)
        rect(9,14,14,12,ink)
        poly([(11,24),(12,18),(15,20),(18,14),(21,24)],red)
        oval(14,20,5,6,sun)
        rect(3,26,26,3,wood)
    elif name=="bench":
        rect(5,5,22,4,wood)
        for x in (7,14,21): rect(x,7,3,4,honey)
        rect(4,19,24,4,bark)
        for x in (6,21): rect(x,22,4,6,wood)
        rect(11,13,5,6,blush)
        rect(16,16,4,3,blush)
    elif name=="carrot":
        poly([(4,28),(10,11),(17,9),(23,15),(21,21)],gold)
        line([(9,19),(13,21)],wood)
        line([(13,14),(17,16)],wood)
        for x,y in ((18,3),(25,5),(28,11)): line([(20,12),(x,y)],leaf,3)
    elif name=="clover":
        line([(15,15),(16,22),(11,28)],moss,3)
        for x,y in ((5,4),(16,4),(5,14),(16,14)): oval(x,y,11,10,leaf)
        oval(13,11,6,6,moss)
    elif name=="basket":
        oval(6,3,20,24,wood)
        oval(9,6,14,17,(0,0,0,0))
        poly([(3,13),(29,13),(25,28),(7,28)],toffee)
        for y in (14,19,24): rect(6,y,20,2,honey)
    else:
        oval(7,8,18,21,berry)
        rect(7,14,18,10,red)
        rect(9,5,14,6,honey)
        rect(8,5,16,2,wood)
        oval(11,14,10,10,cream)
        oval(13,16,6,6,blush)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["burrowwink."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["rabbit","burrow","home",name],
        theme=["rabbit","burrow"], file=f"portable/burrowwink/{name}.png",
        preview=f"portable/burrowwink/{name}.png", version="0.1.0", style="pixel-art",
        source="source/burrowwink.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




twitch=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    hop(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'rabbit.png').tobytes()
    unique.add(cell.tobytes())
    twitch.paste(cell,(32*frame,0))
assert len(unique)==8
twitch.save(out/"twitch.png")
records["burrowwink.rabbit"]["animations"]={"hop":dict(file="portable/burrowwink/twitch.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"burrowwink.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Rabbit Burrow Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"burrowwink-v0.1.0-contact-sheet.png")

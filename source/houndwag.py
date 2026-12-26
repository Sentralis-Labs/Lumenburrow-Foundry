"""Draw sixteen houndwag sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/houndwag")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["dog","mastiff","tracker","runner","puppy","shepherd","spaniel","lodge","rail","gate","collar","hurdle","bowl","bone","whistle","tag"]):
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
    black,tan="#261f31","#da9351"
    def muzzle(x,y,c,flop=True):
        oval(x-6,y-5,13,12,c)
        for a in (-7,4):
            if flop: oval(x+a,y-4,4,9,soil)
            else: poly([(x+a,y),(x+a,y-8),(x+a+4,y-4)],soil)
        for a in (-3,2): rect(x+a,y,2,2,black)
        oval(x-3,y+2,7,5,cream)
        rect(x-1,y+2,3,2,black)
    def wag(f):
        line([(20,18),([24,26,27,25,21,18,17,20][f],[9,11,14,10,7,8,9,8][f])],tan,4)
        oval(7,13,16,10,tan)
        for x in (8,18): rect(x,20,4,7,wood)
        rect(7,15,9,3,red)
        muzzle(10,10,tan)
    if name=="dog": wag(0)
    elif name=="mastiff":
        rect(6,8,20,16,wood)
        rect(7,23,18,4,red)
        muzzle(15,14,tan)
        rect(14,25,4,4,sun)
    elif name=="tracker":
        line([(21,16),(26,5)],tan,3)
        oval(9,9,14,11,soil)
        rect(19,18,4,9,tan)
        muzzle(10,20,tan)
    elif name=="runner":
        line([(5,26),(14,15),(24,19),(27,26)],teal,3)
        oval(9,13,16,7,teal)
        muzzle(10,10,teal,False)
    elif name=="puppy":
        oval(7,14,19,13,wood)
        muzzle(16,11,tan)
        for x in (6,20): oval(x,23,6,5,tan)
    elif name=="shepherd":
        oval(7,12,18,15,soil)
        rect(8,19,16,3,moss)
        muzzle(16,12,tan,False)
    elif name=="spaniel":
        oval(9,13,20,11,tan)
        rect(4,22,17,4,wood)
        muzzle(10,16,cream)
    elif name=="lodge":
        rect(6,13,20,14,wood)
        rect(12,16,8,11,black)
        poly([(3,15),(16,3),(28,15)],red)
        rect(11,12,10,3,sun)
    elif name=="rail":
        for x in range(6,27,4): rect(x,6,2,20,teal)
        for y in (8,21): rect(4,y,24,3,wood)
    elif name=="gate":
        for x in range(4,29,5): rect(x,6,4,20,wood)
        line([(5,22),(26,10)],soil,3)
        rect(22,15,7,3,sun)
    elif name=="collar":
        oval(4,5,24,18,red)
        oval(7,8,18,11,(0,0,0,0))
        oval(13,20,7,8,sun)
    elif name=="hurdle":
        for x in (4,24): rect(x,6,4,21,wood)
        rect(6,13,21,4,red)
        for x in (10,18): rect(x,13,4,4,cream)
    elif name=="bowl":
        poly([(3,11),(28,11),(24,24),(7,24)],teal)
        oval(4,7,24,10,wood)
        for x in (7,14,20): oval(x,10,4,4,soil)
    elif name=="bone":
        line([(8,23),(24,8)],tan,6)
        for x,y in [(4,17),(9,22),(17,4),(22,9)]: oval(x,y,7,7,tan)
    elif name=="whistle":
        rect(12,10,16,6,teal)
        oval(4,10,15,15,teal)
        oval(7,13,9,9,black)
        rect(20,10,3,3,sun)
    else:
        oval(10,4,12,10,soil)
        oval(13,6,6,6,(0,0,0,0))
        oval(6,11,20,17,sun)
        rect(14,15,4,9,wood)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["houndwag."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["hound","kennel","castle",name],
        theme=["hound","kennel"], file=f"portable/houndwag/{name}.png",
        preview=f"portable/houndwag/{name}.png", version="0.1.0", style="pixel-art",
        source="source/houndwag.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




wagging=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    wag(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'dog.png').tobytes()
    unique.add(cell.tobytes())
    wagging.paste(cell,(32*frame,0))
assert len(unique)==8
wagging.save(out/"wagging.png")
records["houndwag.dog"]["animations"]={"wag":dict(file="portable/houndwag/wagging.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"houndwag.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Castle Kennel Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"houndwag-v0.1.0-contact-sheet.png")

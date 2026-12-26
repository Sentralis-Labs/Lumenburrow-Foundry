"""Draw sixteen saffronpot sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/saffronpot")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["scoop","saffron","silk","pottery","dates","tea","balance","fox","ibis","hare","cat","goat","toad","sack","rug","jug"]):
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
    rust,sand,jade,leaf,rose,gold="#ae4534","#f98b42","#146169","#61b678","#e33263","#ffba39"
    def spill(f):
        line([(6,11),(21,6),(26,6)],rust,3)
        oval(4,7,12,7,sand)
        rect(5,9,10,2,gold)
        for j in range(4):
            rect(8+j*2,13+(f+j*2)%8,2,2,rose if j%2 else rust)
        oval(5,22,20,6,rust)
        poly([(7,24),(14,18),(23,24)],gold)
    def stall(c):
        rect(5,11,3,16,rust)
        rect(24,11,3,16,rust)
        rect(4,21,24,6,sand)
        for i in range(6):rect(4+i*4,6,4,7,c if i%2 else gold)
    def animal(c,d):
        poly([(7,28),(11,16),(21,16),(25,28)],d)
        rect(10,23,12,2,gold)
        oval(7,6,18,15,c)
        for x in (11,19):rect(x,11,2,3,ink)
    def jug(x,y,c):
        oval(x,y+3,8,8,c)
        rect(x+2,y,4,5,c)
        rect(x,y+7,8,2,gold)
    if name=="scoop":spill(0)
    elif name=="saffron":
        stall(rose)
        for x,y in [(6,16),(13,14),(20,17)]:poly([(x,21),(x+3,y),(x+7,21)],rust)
    elif name=="silk":
        rect(3,6,26,3,rust)
        for j,c in enumerate((jade,rose,gold)):
            x=5+j*8
            rect(x,8,6,17,c)
            rect(x,10,6,2,cream)
            rect(x,21,6,2,cream)
    elif name=="pottery":
        rect(4,11,24,16,rust)
        for x in (7,17):jug(x,4,jade)
        rect(3,15,26,12,sand)
        for x in (4,12,20):jug(x,14,rose)
    elif name=="dates":
        stall(jade)
        for x in (9,19):
            rect(x+1,12,3,6,leaf)
            oval(x,15,6,6,berry)
    elif name=="tea":
        oval(7,12,16,13,jade)
        rect(10,9,10,4,gold)
        line([(20,18),(27,10)],rust,3)
        oval(5,24,21,3,sand)
    elif name=="balance":
        rect(15,5,3,22,rust)
        rect(5,7,23,3,gold)
        for x in (8,24):
            rect(x,10,1,10,rust)
            oval(x-5,17,10,5,gold)
        rect(9,25,14,3,jade)
    elif name=="fox":
        for x in (7,17):poly([(x,10),(x+2,3),(x+7,10)],rust)
        animal(sand,jade)
        poly([(9,14),(22,14),(16,20)],cream)
        rect(15,15,3,2,ink)
    elif name=="ibis":
        animal(cream,rose)
        rect(7,5,18,5,jade)
        poly([(15,13),(27,17),(27,22),(15,16)],rust)
    elif name=="hare":
        animal(gold,jade)
        for x in (10,18):
            oval(x,2,5,10,sand)
            rect(x+2,3,2,6,rose)
        rect(14,15,4,2,rose)
        jug(12,18,rose)
    elif name=="cat":
        for x in (7,17):poly([(x,10),(x+3,3),(x+7,10)],ink)
        animal(rust,jade)
        for x in (5,21):rect(x,15,6,1,cream)
        rect(14,15,3,2,pink)
    elif name=="goat":
        for x in (7,19):line([(x+2,11),(x,4)],soil,3)
        animal(cream,rust)
        poly([(12,16),(19,16),(16,23)],sand)
    elif name=="toad":
        animal(leaf,rust)
        for x in (8,17):
            oval(x,5,8,10,jade)
            rect(x+3,7,2,4,cream)
        rect(10,16,12,2,ink)
    elif name=="sack":
        oval(6,9,20,18,sand)
        rect(9,6,14,6,gold)
        rect(9,10,14,3,rust)
        oval(13,15,6,6,rose)
    elif name=="rug":
        rect(6,5,20,22,jade)
        poly([(8,16),(16,6),(23,16),(16,25)],gold)
        oval(12,12,8,8,rose)
        for x in range(7,27,3):rect(x,26,1,3,rust)
    else:
        oval(15,9,13,13,rust)
        oval(17,11,9,9,cream)
        oval(5,10,17,17,jade)
        rect(10,6,7,9,jade)
        rect(8,5,11,3,gold)
        rect(6,18,15,3,gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["saffronpot."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["bazaar","canyon","trade",name],
        theme=["bazaar","canyon"], file=f"portable/saffronpot/{name}.png",
        preview=f"portable/saffronpot/{name}.png", version="0.1.0", style="pixel-art",
        source="source/saffronpot.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




pouring=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    spill(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'scoop.png').tobytes()
    unique.add(cell.tobytes())
    pouring.paste(cell,(32*frame,0))
assert len(unique)==8
pouring.save(out/"pouring.png")
records["saffronpot.scoop"]["animations"]={"spill":dict(file="portable/saffronpot/pouring.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"saffronpot.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Canyon Bazaar Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"saffronpot-v0.1.0-contact-sheet.png")

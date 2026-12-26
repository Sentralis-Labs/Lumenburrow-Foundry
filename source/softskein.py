"""Draw sixteen softskein sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/softskein")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["yarn","lookout","graze","cria","pack","rest","fence","shed","gate","hay","water","fleece","bell","shears","brush","blanket"]):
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
    bark,ochre,yellow,snow,fern,leaf,denim="#4c3036","#c78046","#f8c677","#fff6d7","#32877b","#91bd5a","#264960"
    def roll(f):
        from math import sin,cos,pi
        oval(5,5,22,22,berry)
        oval(6,5,19,19,red)
        line([(16,25),(25,25),(28,27)],berry)
        t=f*pi/4
        for j in (-4,0,4):
            x,y=15-j*sin(t),15+j*cos(t)
            line([(round(x-7*cos(t)),round(y-7*sin(t))),(round(x+7*cos(t)),round(y+7*sin(t)))],pink)
        oval(round(15+8*cos(t)),round(15+8*sin(t)),3,3,cream)
    def head(x,y,c):
        for j in (0,10):oval(x+j,y,4,8,c)
        oval(x,y+4,14,12,c)
        oval(x+3,y+9,8,6,yellow)
        for j in (3,9):rect(x+j,y+8,2,2,bark)
        rect(x+6,y+11,2,2,bark)
    if name=="yarn":roll(0)
    elif name=="lookout":
        oval(9,10,14,18,snow)
        head(9,2,snow)
        rect(9,18,14,4,fern)
        oval(13,20,6,6,sun)
    elif name=="graze":
        oval(10,6,18,14,ochre)
        for x in (14,23):rect(x,16,4,10,bark)
        head(3,10,ochre)
        line([(4,28),(9,26),(15,28)],leaf)
    elif name=="cria":
        oval(6,10,19,17,yellow)
        head(9,5,snow)
        for x in (8,19):rect(x,23,4,5,bark)
    elif name=="pack":
        oval(7,11,22,14,wood)
        head(3,3,wood)
        rect(16,14,11,11,denim)
        rect(15,14,13,4,fern)
        rect(20,16,3,5,sun)
        for x in (9,22):rect(x,24,4,4,bark)
    elif name=="rest":
        oval(5,14,23,12,ochre)
        head(4,6,yellow)
        rect(9,24,15,3,bark)
    elif name=="fence":
        for y in (10,16,22):rect(3,y,26,4,ochre)
        for x in (5,23):
            rect(x,7,4,21,bark)
            poly([(x,6),(x+2,3),(x+4,6)],wood)
    elif name=="shed":
        rect(5,12,22,15,wood)
        rect(9,14,14,13,bark)
        poly([(2,12),(8,5),(23,5),(29,12)],fern)
        for j in range(6):rect(4+j*4,12,4,3,red if j%2 else snow)
    elif name=="gate":
        for x in (5,23):rect(x,5,4,23,bark)
        rect(3,7,26,4,ochre)
        rect(11,5,10,8,fern)
        rect(14,7,4,4,snow)
    elif name=="hay":
        for i in range(6):line([(10+i*2,20),(5+i*4,6+i%3)],sun,3)
        for x in (6,13,20):rect(x,12,4,16,wood)
        for y in (13,20):rect(3,y,26,3,bark)
    elif name=="water":
        rect(5,13,22,12,fern)
        rect(4,12,24,6,sky)
        line([(8,14),(8,5),(16,5),(16,9)],denim,3)
        for x in (7,21):rect(x,24,4,4,bark)
    elif name=="fleece":
        for x,y in [(5,11),(10,6),(17,7),(20,13)]:
            oval(x-1,y-1,11,12,ochre)
            oval(x,y,9,11,snow)
        rect(6,17,21,11,wood)
        for y in (18,24):rect(5,y,23,2,yellow)
    elif name=="bell":
        oval(12,4,8,8,bark)
        oval(8,7,16,16,sun)
        oval(12,20,8,8,wood)
        rect(5,19,22,5,ochre)
        rect(11,10,3,5,cream)
    elif name=="shears":
        line([(5,4),(22,22)],denim,3)
        line([(26,4),(10,22)],denim,3)
        for x in (5,17):
            oval(x,18,10,10,red)
            oval(x+3,21,4,4,snow)
        rect(14,13,4,4,sun)
    elif name=="brush":
        rect(4,13,24,8,wood)
        rect(11,7,10,6,bark)
        for x in range(5,28,4):rect(x,21,3,6,ochre)
    else:
        rect(4,8,24,14,fern)
        for x in range(5,27,4):rect(x,21,2,5,denim)
        for j in range(4):rect(6+j*6,11,3,8,cream if j%2 else red)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["softskein."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["alpaca","pasture","wool",name],
        theme=["alpaca","pasture"], file=f"portable/softskein/{name}.png",
        preview=f"portable/softskein/{name}.png", version="0.1.0", style="pixel-art",
        source="source/softskein.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




spin=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    roll(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'yarn.png').tobytes()
    unique.add(cell.tobytes())
    spin.paste(cell,(32*frame,0))
assert len(unique)==8
spin.save(out/"spin.png")
records["softskein.yarn"]["animations"]={"roll":dict(file="portable/softskein/spin.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"softskein.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Alpaca Pasture Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"softskein-v0.1.0-contact-sheet.png")

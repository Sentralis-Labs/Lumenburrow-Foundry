"""Draw sixteen tallycoin sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/tallycoin")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["coin","portal","teller","vault","mural","marble","coffer","exchange","balance","beads","chest","registry","drawers","purse","key","charter"]):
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
    gilt,oak,pine,painted,brass,slate,white="#ffbe43","#633739","#18535a","#28957a","#ba6d32","#34304d","#fff1cd"
    def turn(f):
        w=[22,17,10,4,3,6,12,19][f]
        u=16-w//2
        oval(u-1,5,w+1,23,brass);oval(u,4,w,22,gilt)
        if w>=10:
            oval(u+2,6,w-4,17,brass)
            poly([(16,7),(16+w//3,15),(16,22),(16-w//3,15)],white if f<4 else painted)
        else:rect(u,8,2,11,white)
    def wall():
        for u in (4,23):rect(u,5,5,22,oak);rect(u,21,5,5,slate)
        rect(3,4,26,5,wood);rect(3,6,26,1,gilt)
    def desk():
        for u in (6,23):rect(u,17,3,10,oak)
        rect(4,15,24,5,wood);rect(5,19,22,2,pine)
    if name=="coin":turn(0)
    elif name=="portal":
        wall()
        for u in (8,19):rect(u,9,5,4,pine)
        oval(12,4,8,8,gilt)
    elif name=="teller":
        wall()
        for u in range(10,23,3):rect(u,9,1,10,gilt)
        rect(8,18,16,9,pine);rect(7,17,18,2,brass)
    elif name=="vault":
        wall();rect(8,9,16,18,pine)
        for v in (12,22):rect(8,v,16,2,slate)
        oval(12,13,8,8,gilt);rect(15,16,2,4,oak)
    elif name=="mural":
        wall();rect(9,9,14,18,white);rect(15,12,2,13,pine)
        rect(10,12,12,2,oak)
        for u in (10,19):rect(u,14,1,6,brass);oval(u-1,18,4,4,gilt)
    elif name=="marble":
        rect(4,4,24,24,slate)
        for j in range(6):
            for k in range(6):rect(4+j*4,4+k*4,4,4,white if (j+k)%2 else slate)
        for v in (5,25):rect(5,v,21,1,gilt);rect(v,5,1,21,gilt)
    elif name=="coffer":
        rect(4,4,24,24,wood)
        for u in (5,15,25):rect(u,4,2,24,oak)
        for v in (4,12,19,26):rect(4,v,24,2,oak)
        for u in (9,19):
            for v in (7,14,22):oval(u,v,4,4,gilt)
    elif name=="exchange":
        desk()
        for j in range(4):
            for k in range(j+1):rect(6+j*5,13-3*k,4,3,gilt if k%2 else brass)
    elif name=="balance":
        desk();rect(15,4,2,13,gilt);rect(7,5,18,2,brass)
        for u in (8,21):rect(u,7,2,6,oak);oval(u-2,10,7,4,gilt)
    elif name=="beads":
        rect(4,6,24,20,oak);rect(7,8,18,15,white)
        for k in range(4):
            rect(6,10+3*k,20,1,wood)
            for j in range(4):rect(8+3*j+(5 if j>k else 0),9+3*k,2,3,berry if j>k else pine)
    elif name=="chest":
        oval(5,6,22,13,oak);rect(4,12,24,13,painted)
        for u in (8,20):rect(u,8,3,17,slate)
        oval(12,13,8,8,gilt)
    elif name=="registry":
        desk();poly([(5,6),(15,9),(25,6),(25,15),(15,18),(5,15)],white)
        rect(15,9,1,9,oak)
        for u in (7,18):rect(u,11,5,1,oak);rect(u,13,5,1,oak)
    elif name=="drawers":
        rect(5,3,22,25,oak)
        for j in range(3):
            for k in range(4):
                rect(7+6*j,5+k*5,5,4,pine);rect(9+6*j,6+k*5,2,2,gilt)
    elif name=="purse":
        oval(6,10,20,18,wood);rect(10,5,12,8,oak);rect(8,10,16,3,gilt);oval(12,16,8,8,gilt)
    elif name=="key":
        line([(9,22),(22,9)],brass,4);oval(15,3,13,13,gilt);oval(18,6,7,7,oak)
        line([(8,21),(13,26)],gilt,4);line([(12,17),(16,21)],gilt,3)
    else:
        rect(7,4,18,22,white)
        for v in (7,10,13):rect(10,v,12,1,oak)
        oval(15,16,12,12,berry);rect(19,19,4,5,gilt)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["tallycoin."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["medieval","counting","exchange",name],
        theme=["medieval","counting"], file=f"portable/tallycoin/{name}.png",
        preview=f"portable/tallycoin/{name}.png", version="0.1.0", style="pixel-art",
        source="source/tallycoin.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




turning=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    turn(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'coin.png').tobytes()
    unique.add(cell.tobytes())
    turning.paste(cell,(32*frame,0))
assert len(unique)==8
turning.save(out/"turning.png")
records["tallycoin.coin"]["animations"]={"turn":dict(file="portable/tallycoin/turning.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"tallycoin.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Medieval Counting House Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"tallycoin-v0.1.0-contact-sheet.png")

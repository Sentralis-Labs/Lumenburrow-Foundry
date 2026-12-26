"""Draw sixteen crownwrit sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/crownwrit")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["treaty","coin","ledger","purse","abacus","stall","caravan","tariff","fabric","weights","amphora","clasp","wheat","deed","chest","diamond"]):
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
    soot,paper,seal="#16141e","#fff2cb","#bc3036"
    def keyline():
        for x,y in [(x,y) for x in range(2,30) for y in range(2,30)
                    if cell.getpixel((x,y))[3]==0 and any(cell.getpixel((x+a,y+b))[3] for a,b in ((1,0),(-1,0),(0,1),(0,-1)))]:
            rect(x,y,1,1,paper)
    def hatch(x,y,w,h):
        for i in range(0,w-2,3):
            line([(x+i,y+h),(x+i+2,y)],paper,1)
    def feather(f):
        rect(5,5,19,23,soot)
        for y in (9,13,17):rect(8,y,10,1,paper)
        u=[0,1,2,4,5,7,8,9][f]
        line([(8,23),(10,20),(11,23),(12+u,22)],seal)
        line([(12+u,22),(18+u,10)],seal,3)
    if name=="treaty": feather(0)
    elif name=="coin":
        oval(4,4,24,24,soot);oval(7,7,18,18,paper);oval(9,9,14,14,soot)
        poly([(16,10),(20,16),(16,22),(12,16)],seal)
    elif name=="ledger":
        rect(4,5,24,22,soot);rect(14,6,2,19,seal)
        for j in range(4):
            rect(6,9+j*4,6,1,paper);rect(18,9+j*4,7,1,paper)
    elif name=="purse":
        oval(5,11,22,17,soot)
        poly([(8,3),(16,6),(24,3),(20,14),(12,14)],soot)
        rect(9,10,14,3,seal);hatch(9,19,12,5)
    elif name=="abacus":
        rect(4,4,24,24,soot);rect(7,7,18,18,paper)
        for j in range(3):
            rect(6,9+6*j,20,1,soot)
            for i in range(3):rect(8+5*i+2*j,8+6*j,3,4,seal if i==0 else soot)
    elif name=="stall":
        rect(6,8,20,20,soot);rect(9,13,14,8,paper)
        for i in range(6):rect(4+4*i,5,4,9,seal if i%2 else soot)
        hatch(11,22,11,3)
    elif name=="caravan":
        oval(4,5,19,18,soot);rect(4,13,24,7,soot)
        for x in (6,18):
            oval(x,18,9,9,seal);oval(x+2,20,5,5,soot)
        hatch(7,9,12,6)
    elif name=="tariff":
        rect(5,4,5,24,soot);rect(4,24,24,4,soot)
        line([(8,15),(25,6)],seal,5)
        for i in range(3):rect(11+i*5,12-i*3,2,4,paper)
    elif name=="fabric":
        poly([(4,9),(23,4),(28,19),(10,27)],soot)
        line([(8,10),(13,23),(25,17)],paper)
        rect(14,9,7,8,seal)
    elif name=="weights":
        rect(14,6,4,21,soot);rect(9,25,14,3,soot)
        for x in (8,23):
            line([(x-4,18),(x,8),(x+4,18)],soot)
            oval(x-5,16,11,6,seal)
        rect(5,6,22,3,soot)
    elif name=="amphora":
        oval(4,7,24,12,soot);oval(6,9,20,8,paper)
        poly([(10,4),(22,4),(19,10),(24,16),(18,27),(13,27),(8,16),(13,10)],soot)
        rect(10,14,12,4,seal)
    elif name=="clasp":
        for x in (3,14):
            oval(x,8,15,16,soot);oval(x+3,11,9,10,paper)
        rect(11,14,10,4,seal)
    elif name=="wheat":
        line([(15,6),(15,28)],soot)
        for i in range(4):
            for s in (-1,1):
                x=15+7*s
                line([(15,10+4*i),(x,5+4*i)],seal if i==2 else soot,4)
    elif name=="deed":
        rect(7,3,18,24,soot);hatch(10,6,12,5)
        poly([(13,18),(19,18),(23,28),(17,25),(11,28)],seal)
        oval(11,12,10,9,paper);oval(13,14,6,5,seal)
    elif name=="chest":
        oval(4,5,24,16,soot);rect(4,12,24,14,soot)
        for x in (8,22):rect(x,8,2,16,paper)
        rect(5,14,22,2,paper);rect(13,12,6,8,seal)
    else:
        poly([(3,12),(9,5),(22,5),(28,12),(16,27)],soot)
        line([(5,12),(26,12)],paper)
        poly([(10,14),(21,14),(16,23)],seal)
    keyline()
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["crownwrit."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["ink","kingdom","trade",name],
        theme=["ink","kingdom"], file=f"portable/crownwrit/{name}.png",
        preview=f"portable/crownwrit/{name}.png", version="0.1.0", style="pixel-art",
        source="source/crownwrit.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




signing=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    feather(frame)
    keyline()
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'treaty.png').tobytes()
    unique.add(cell.tobytes())
    signing.paste(cell,(32*frame,0))
assert len(unique)==8
signing.save(out/"signing.png")
records["crownwrit.treaty"]["animations"]={"feather":dict(file="portable/crownwrit/signing.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"crownwrit.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Ink Kingdom Trade Icons   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"crownwrit-v0.1.0-contact-sheet.png")

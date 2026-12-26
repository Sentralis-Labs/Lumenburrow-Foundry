"""Draw sixteen thornbud sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/thornbud")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["moonflower","gate","pillar","bench","well","niche","steps","bells","thorn","pitcher","pods","fern","vine","rose","key","raven"]):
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
    jade,leaf,stone,ash,ruby,violet,gilt="#1f5a57","#39a58a","#564d66","#a599a4","#c83250","#835a9b","#f2b76e"
    def openbud(f):
        from math import sin,cos,pi
        rect(15,13,2,15,jade)
        poly([(15,23),(6,17),(7,22),(15,26)],leaf)
        poly([(16,21),(24,16),(23,21),(16,24)],jade)
        r=[2,4,5,7,8,7,5,4][f]
        for j in range(6):
            a=j*pi/3+f*pi/12
            x=round(r*cos(a))
            y=round(r*sin(a))
            line([(16,13),(16+x,13+y)],gilt if j%2 else cream,3)
            oval(13+x,10+y,6,6,cream if j%2 else gilt)
        oval(13,10,6,6,ruby)
        rect(15,11,2,2,gilt)
    if name=="moonflower":openbud(0)
    elif name=="gate":
        for x in (5,22):
            rect(x,12,5,16,ash)
            rect(x-1,24,7,4,stone)
            poly([(x-1,11),(x+2,4),(x+5,11)],ash)
        line([(7,13),(16,4),(24,13)],ash,3)
        line([(6,24),(10,20),(6,17),(9,13)],jade)
    elif name=="pillar":
        rect(10,9,12,16,ash)
        rect(7,24,18,4,stone)
        for j in range(3):rect(10+4*j,9-2*j,3,16+2*j,stone)
        line([(16,24),(10,19),(19,13),(13,8)],leaf)
    elif name=="bench":
        rect(5,10,22,9,stone)
        rect(3,16,26,5,ash)
        for x in (6,22):rect(x,21,4,6,stone)
        line([(8,23),(5,16),(10,12)],leaf)
    elif name=="well":
        oval(3,10,26,16,stone)
        oval(3,7,26,13,ash)
        oval(7,9,18,8,jade)
        rect(9,12,8,2,leaf)
        for x in (6,13,21):rect(x,18,2,6,ink)
    elif name=="niche":
        poly([(6,27),(6,12),(16,3),(26,12),(26,27)],stone)
        rect(10,12,12,14,ink)
        oval(12,14,8,9,ruby)
        rect(14,11,4,5,gilt)
        rect(5,24,22,4,ash)
    elif name=="steps":
        for i in range(5):
            rect(10-i*2,6+i*4,12+i*4,4,stone)
            rect(10-i*2,6+i*4,12+i*4,2,ash)
    elif name=="bells":
        rect(15,5,2,23,jade)
        for i in range(4):
            x=7 if i%2 else 19
            y=5+i*4
            rect(min(15,x+3),y,8,2,leaf)
            poly([(x,y+6),(x+4,y),(x+8,y+6)],violet)
            rect(x,y+6,9,2,pink)
    elif name=="thorn":
        rect(14,9,4,19,berry)
        for y in (10,16,22):
            for s in (-1,1):poly([(16,y+4),(16+s*10,y-2),(16+s*6,y+4)],ruby)
        oval(12,4,8,8,pink)
    elif name=="pitcher":
        oval(8,9,16,18,violet)
        oval(6,7,20,9,pink)
        oval(9,8,14,6,ink)
        rect(15,4,2,8,gilt)
    elif name=="pods":
        for x,y in [(5,15),(12,5),(20,10)]:
            rect(x+3,y,2,27-y,jade)
            oval(x,y,8,10,ruby)
            rect(x,y+5,8,2,gilt)
    elif name=="fern":
        rect(15,5,2,23,jade)
        for i in range(5):
            for s in (-1,1):line([(16,7+i*5),(16+s*(4+i*2),4+i*4)],leaf,3)
    elif name=="vine":
        line([(8,27),(19,18),(10,10),(19,4)],jade,3)
        for x,y in [(6,8),(16,16),(7,22)]:oval(x,y,7,5,ruby)
    elif name=="rose":
        for x,y in [(6,6),(14,5),(16,13),(7,15)]:oval(x,y,11,11,ruby)
        oval(10,10,12,12,berry)
        oval(12,12,7,7,pink)
    elif name=="key":
        oval(9,4,14,12,stone)
        oval(12,6,8,8,gilt)
        rect(14,15,4,13,stone)
        for y in (20,25):rect(17,y,6,3,stone)
    else:
        poly([(4,25),(14,6),(22,7),(18,20)],ink)
        oval(13,5,11,10,stone)
        rect(22,9,6,3,gilt)
        rect(19,7,2,2,pink)
        rect(13,20,3,7,ink)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["thornbud."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["gothic","ruins","garden",name],
        theme=["gothic","ruins"], file=f"portable/thornbud/{name}.png",
        preview=f"portable/thornbud/{name}.png", version="0.1.0", style="pixel-art",
        source="source/thornbud.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flowering=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    openbud(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'moonflower.png').tobytes()
    unique.add(cell.tobytes())
    flowering.paste(cell,(32*frame,0))
assert len(unique)==8
flowering.save(out/"flowering.png")
records["thornbud.moonflower"]["animations"]={"openbud":dict(file="portable/thornbud/flowering.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"thornbud.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Thornwood Ruin Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"thornbud-v0.1.0-contact-sheet.png")

"""Draw sixteen sunpulse sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/sunpulse")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["cell","panel","array","relay","plug","inverter","chargevan","bike","sweeper","spider","drone","meter","sunlight","fuse","tool","flash"]):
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
    baseplate,uv,cyan,coral,core="#202038","#6d4fae","#4aebf2","#f75f81","#ffba38"
    def charge(f):
        rect(6,6,20,22,baseplate)
        rect(11,3,10,4,uv)
        for j in range(8):
            rect(9,24-2*j,14,1,cyan if j<=f else uv)
    if name=="cell":charge(0)
    elif name=="panel":
        rect(14,13,4,13,uv)
        rect(8,25,16,3,baseplate)
        for j in range(4):
            for k in range(2):
                rect(3+j*7,6+k*7,6,6,uv)
                rect(3+j*7,10+k*7,6,1,cyan)
    elif name=="array":
        from math import sin,cos,pi
        for j in range(8):
            x,y=round(13+10*cos(pi*j/4)),round(13+10*sin(pi*j/4))
            oval(x,y,6,6,uv)
        oval(11,11,10,10,core)
    elif name=="relay":
        rect(13,10,6,18,uv)
        for j in range(3):rect(6+j*2,20-4*j,20-j*4,2,cyan)
        oval(11,3,10,9,core)
    elif name=="plug":
        for x in (10,20):rect(x,4,3,11,uv)
        rect(6,11,20,10,baseplate)
        rect(14,20,5,9,coral)
    elif name=="inverter":
        for j in range(6):rect(5+j*4,5,2,10,uv)
        rect(3,12,26,14,baseplate)
        for j in range(3):oval(5+8*j,15,6,6,core)
    elif name=="chargevan":
        rect(3,12,25,11,coral)
        rect(11,8,17,8,coral)
        rect(4,13,7,5,teal)
        rect(10,5,19,3,uv)
        for x in (5,19):oval(x,20,7,7,baseplate)
    elif name=="bike":
        for x in (3,19):oval(x,17,10,10,baseplate)
        line([(7,21),(11,11),(16,19),(24,21),(19,12),(11,11)],coral)
        rect(17,8,12,4,uv)
    elif name=="sweeper":
        rect(8,5,16,15,uv)
        rect(10,8,12,6,baseplate)
        for x in (12,18):rect(x,10,2,3,cyan)
        rect(4,18,24,8,teal)
        for x in range(5,27,5):rect(x,18,2,8,cyan)
    elif name=="spider":
        for j in range(3):
            for s in (-1,1):
                line([(16,14),(16+s*(6+2*j),9+5*j),(16+s*(8+2*j),15+6*j)],uv)
        oval(10,10,12,12,cyan)
        rect(12,14,8,3,baseplate)
    elif name=="drone":
        for x in (3,21):rect(x,9,8,15,uv)
        rect(7,14,17,4,baseplate)
        oval(11,10,10,12,coral)
    elif name=="meter":
        oval(4,4,24,24,uv)
        oval(7,7,18,18,cream)
        line([(15,17),(22,10)],red,3)
        oval(13,14,6,6,baseplate)
    elif name=="sunlight":
        for j in (0,1):
            line([(4,4+j*23),(27,27-j*23)],core)
        rect(14,2,3,28,core)
        rect(2,14,28,3,core)
        oval(7,7,18,18,core)
        oval(10,10,12,12,cream)
    elif name=="fuse":
        rect(4,12,24,8,teal)
        for x in (3,23):rect(x,10,6,12,uv)
        line([(9,16),(13,13),(17,18),(22,15)],cyan)
    elif name=="tool":
        line([(6,25),(21,10)],uv,6)
        oval(13,3,15,15,baseplate)
        poly([(21,3),(19,11),(27,10),(27,3)],cream)
    else:
        poly([(17,3),(6,18),(15,18),(11,29),(27,12),(18,12),(23,3)],core)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["sunpulse."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["power","solar","energy",name],
        theme=["power","solar"], file=f"portable/sunpulse/{name}.png",
        preview=f"portable/sunpulse/{name}.png", version="0.1.0", style="pixel-art",
        source="source/sunpulse.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




charging=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    charge(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'cell.png').tobytes()
    unique.add(cell.tobytes())
    charging.paste(cell,(32*frame,0))
assert len(unique)==8
charging.save(out/"charging.png")
records["sunpulse.cell"]["animations"]={"charge":dict(file="portable/sunpulse/charging.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"sunpulse.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Solar Power Station Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"sunpulse-v0.1.0-contact-sheet.png")

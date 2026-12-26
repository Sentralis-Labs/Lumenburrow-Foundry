"""Draw sixteen chimeday sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/chimeday")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["clock","tower","bell","weights","gallery","arch","key","gear","pendulum","spring","peacock","falcon","heron","duck","rooster","cuckoo"]):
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
    copper,gold,night,stone,pearl,glow,teal="#bf652d","#ffbe4f","#28253c","#686478","#fff1b8","#69dfc7","#23716a"
    rubyred='#e94845'
    def turn(f):
        from math import sin,cos,pi
        a=f*pi/4
        rect(5,4,22,24,night)
        rect(4,5,24,22,night)
        rect(6,6,20,20,gold)
        rect(7,7,18,18,pearl)
        for x,y in [(15,7),(15,23),(7,15),(23,15)]:rect(x,y,2,2,stone)
        line([(16,16),(12,14)],stone,3)
        line([(16,16),(16+round(7*sin(a)),16-round(7*cos(a)))],night)
        rect(14,14,4,4,copper)
    if name=="clock":turn(0)
    elif name=="tower":
        rect(8,10,16,19,stone)
        for i in range(4):rect(4+i*3,9-i*2,24-6*i,3,teal)
        rect(10,13,12,11,night)
        rect(12,14,8,7,gold)
        rect(14,15,2,4,night)
    elif name=="bell":
        rect(13,4,6,6,night)
        rect(12,21,8,6,copper)
        for j in range(4):rect(10-j*2,8+j*4,12+j*4,4,gold)
        rect(4,21,24,3,copper)
    elif name=="weights":
        rect(4,4,24,3,night)
        for j in range(3):
            rect(7+7*j,7,2,6+j*3,stone)
            rect(5+7*j,13+j*3,6,8,copper)
            rect(6+7*j,14+j*3,2,5,gold)
    elif name=="gallery":
        for x in (6,23):rect(x,7,3,18,night)
        for x in range(10,23,3):rect(x,17,2,8,teal)
        for y in (4,24):rect(4,y,24,4,stone)
        rect(6,16,20,3,gold)
    elif name=="arch":
        rect(4,5,24,6,stone)
        for x in (4,22):
            rect(x,10,6,18,night)
            for y in (12,17,22):rect(x,y,6,2,stone)
        rect(13,6,6,7,gold)
    elif name=="key":
        rect(14,11,4,17,copper)
        rect(18,21,5,4,copper)
        rect(6,5,20,11,gold)
        for x in (8,18):rect(x,8,6,5,night)
    elif name=="gear":
        for i in (4,13,22):
            for j in (4,13,22):rect(i,j,6,6,copper)
        rect(7,7,18,18,gold)
        rect(12,12,8,8,night)
    elif name=="pendulum":
        rect(6,4,20,4,teal)
        line([(16,6),(22,23)],copper,3)
        rect(17,18,10,10,gold)
        rect(20,21,4,4,copper)
    elif name=="spring":
        for j in range(5):
            rect(7,5+4*j,18,2,stone)
            if j<4:rect(7+16*(j%2),7+4*j,2,2,night)
        rect(5,23,22,4,teal)
    else:
        if name=="peacock":
            for j in range(-3,4):
                rect(14+4*j,4+abs(j)*2,4,15-abs(j)*2,teal)
                rect(15+4*j,5+abs(j)*2,2,3,gold)
        if name=="falcon":
            for j in range(4):
                for x in (10-2*j,18+2*j):rect(x,14-2*j,3,8,stone)
        for x in (12,18):rect(x,21,2,6,copper)
        rect(10,15,14,8,teal if name!="cuckoo" else rubyred)
        rect(11,16,7,5,gold)
        y=5 if name=="heron" else 9
        rect(10,y,9,11,stone)
        rect(10,y,9,7,pearl)
        rect(12,y+1,3,3,night)
        rect(3 if name=="heron" else 6,y+4,8 if name=="heron" else 5,3,gold)
        if name=="duck":
            rect(8,7,13,2,night)
            rect(10,3,9,5,night)
            rect(4,14,7,3,copper)
        elif name=="rooster":
            for i in range(3):rect(10+3*i,4+i,2,5,rubyred)
            rect(23,10,4,10,copper)
        elif name=="cuckoo":
            rect(24,16,4,3,gold)
            rect(26,13,2,9,gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["chimeday."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["clock","tower","mechanical",name],
        theme=["clock","tower"], file=f"portable/chimeday/{name}.png",
        preview=f"portable/chimeday/{name}.png", version="0.1.0", style="pixel-art",
        source="source/chimeday.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




tick=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    turn(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'clock.png').tobytes()
    unique.add(cell.tobytes())
    tick.paste(cell,(32*frame,0))
assert len(unique)==8
tick.save(out/"tick.png")
records["chimeday.clock"]["animations"]={"turn":dict(file="portable/chimeday/tick.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"chimeday.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Clock Tower Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"chimeday-v0.1.0-contact-sheet.png")

"""Draw sixteen reedjam sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/reedjam")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["frog","pad","lotus","reed","mike","drum","flute","accordion","banjo","shakers","pipes","harp","seat","lamp","fly","splash"]):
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
    waterblue='#279bcb'
    pond,leaf,dew,petal,honey="#286659","#8bc748","#d5e68b","#f58492","#eea53d"
    def sing(f):
        from math import sin,cos,pi
        h=round(3+2*cos(f*pi/4))
        oval(5,10,22,17,leaf)
        for x in (6,18):
            oval(x,6,8,10,leaf)
            oval(x+1,7,6,7,cream)
            rect(x+3,9,2,4,ink)
        oval(10,16,12,7,dew)
        oval(12,16,8,h+1,ink)
        x=22+round(2*sin(f*pi/4))
        y=7-round(2*cos(f*pi/4))
        oval(x-1,y,4,3,petal)
        rect(x+2,y-3,1,4,petal)
    if name=="frog":sing(0)
    elif name=="pad":
        oval(3,9,26,15,pond)
        oval(3,7,26,14,leaf)
        poly([(15,14),(26,9),(25,15)],pond)
    elif name=="lotus":
        oval(3,17,26,10,pond)
        for j in range(5):oval(4+4*j,6+abs(j-2)*2,8,12,petal if j%2 else pink)
        oval(12,14,8,7,sun)
    elif name=="reed":
        for j in range(3):
            x=8+j*8
            y=[7,3,10][j]
            rect(x-1,y+4,2,23-y,leaf)
            oval(x-3,y,6,10,wood)
        rect(4,25,24,3,pond)
    elif name=="mike":
        rect(14,10,4,17,teal)
        oval(9,4,14,14,ink)
        rect(10,10,12,2,petal)
        rect(8,25,16,3,teal)
    elif name=="drum":
        rect(5,13,22,11,red)
        oval(5,19,22,8,red)
        oval(5,8,22,10,wood)
        oval(7,9,18,7,cream)
        line([(4,3),(14,13)],soil)
    elif name=="flute":
        line([(5,26),(26,5)],wood,5)
        for j in range(4):rect(9+j*4,21-j*4,2,2,ink)
    elif name=="accordion":
        rect(5,9,22,15,ink)
        for j in range(4):rect(9+4*j,7,2,19,plum)
        rect(4,8,5,17,red)
        rect(23,8,5,17,red)
    elif name=="banjo":
        line([(11,21),(26,6)],wood,5)
        oval(3,12,17,17,soil)
        oval(5,14,13,13,cream)
        line([(10,22),(26,6)],honey,1)
    elif name=="shakers":
        for s in (-1,1):
            line([(16+s*5,10),(16-s*6,27)],wood,3)
            oval(11+s*7,4,10,12,red if s==1 else sun)
            rect(12+s*7,9,8,2,cream)
    elif name=="pipes":
        for i in range(5):
            rect(4+5*i,14-i*3,4,13+i*3,honey)
            rect(5+5*i,15-i*3,2,2,soil)
        rect(4,19,24,3,wood)
    elif name=="harp":
        for j in range(4):rect(10+j*3,11,1,12-j*2,cream)
        line([(7,26),(7,5),(26,12),(7,26)],wood,4)
    elif name=="seat":
        for i in range(3):oval(5+i*7,4,8,14,petal)
        rect(14,16,4,10,pond)
        oval(4,13,24,9,leaf)
        oval(9,24,14,4,moss)
    elif name=="lamp":
        rect(14,10,3,18,teal)
        oval(6,12,20,7,petal)
        oval(9,4,14,13,honey)
        oval(12,6,7,7,cream)
    elif name=="fly":
        for x in (4,17):oval(x,6,11,9,waterblue)
        oval(11,10,10,15,ink)
        rect(11,17,10,3,sun)
    else:
        oval(4,16,24,12,pond)
        oval(7,18,18,7,cream)
        poly([(16,4),(22,17),(16,22),(10,17)],waterblue)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["reedjam."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["pond","frog","concert",name],
        theme=["pond","frog"], file=f"portable/reedjam/{name}.png",
        preview=f"portable/reedjam/{name}.png", version="0.1.0", style="pixel-art",
        source="source/reedjam.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




singing=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    sing(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'frog.png').tobytes()
    unique.add(cell.tobytes())
    singing.paste(cell,(32*frame,0))
assert len(unique)==8
singing.save(out/"singing.png")
records["reedjam.frog"]["animations"]={"sing":dict(file="portable/reedjam/singing.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"reedjam.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Frog Band Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"reedjam-v0.1.0-contact-sheet.png")

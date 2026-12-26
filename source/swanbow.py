"""Draw sixteen swanbow sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/swanbow")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["fan","swan","slipper","tutu","curtain","tiara","wand","feather","lake","lamp","harp","chord","bow","program","rose","stand"]):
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
    lake,ice,pearlwine,lace,blue="#33365d","#a7c1de","#973252","#fffce0","#637cb5"
    def waving(f):
        from math import pi,sin,cos
        a=f*pi/4
        for j in range(-4,5):
            b=j*(.23+.088*sin(a))+.192*cos(a)
            x,y=round(16+13*sin(b)),round(21-13*cos(b))
            line([(16,24),(x,y)],pearlwine if j%2 else pink,3)
            oval(x-1,y-1,3,3,sun)
        oval(14,22,5,5,wood)
    if name=="fan":waving(0)
    elif name=="swan":
        oval(4,16,22,11,ice)
        poly([(4,14),(18,20),(13,23)],lace)
        line([(22,19),(24,10),(20,6),(17,8)],ice,4)
        rect(13,8,5,3,sun)
        rect(18,7,2,2,lake)
    elif name=="slipper":
        line([(10,5),(21,16),(17,25)],pink,3)
        line([(21,5),(10,16),(17,25)],pearlwine,2)
        oval(11,16,12,12,pink)
        rect(14,24,6,4,pearlwine)
    elif name=="tutu":
        poly([(10,4),(16,8),(22,4),(20,15),(29,23),(16,27),(3,23),(12,15)],pink)
        rect(10,14,12,3,pearlwine)
        for x in range(6,27,5):oval(x-2,21,5,5,lace)
    elif name=="curtain":
        rect(5,6,22,21,pearlwine)
        poly([(6,26),(16,8),(25,26)],lake)
        for x in (4,21):rect(x,17,7,3,sun)
        rect(3,4,26,4,sun)
    elif name=="tiara":
        poly([(4,10),(11,17),(16,5),(21,17),(28,10),(24,24),(8,24)],wood)
        rect(8,20,16,3,sun)
        oval(13,13,6,6,pearlwine)
    elif name=="wand":
        line([(6,27),(21,11)],wood,3)
        poly([(21,3),(23,9),(29,11),(23,13),(21,20),(19,13),(12,11),(19,9)],sun)
        oval(19,9,5,5,pink)
    elif name=="feather":
        poly([(8,23),(10,12),(19,5),(27,4),(24,15),(19,16),(20,18)],blue)
        line([(4,28),(23,8)],ice)
    elif name=="lake":
        oval(9,4,14,14,cream)
        for j in range(4):rect(4+2*(j%2),16+3*j,23-2*(j%2),2,ice if j%2 else blue)
    elif name=="lamp":
        oval(7,6,18,17,sun)
        oval(10,8,11,11,lace)
        rect(6,20,20,7,blue)
    elif name=="harp":
        for x in range(10,24,3):rect(x,10,1,15,sun)
        line([(23,25),(23,8),(14,11),(6,6),(11,26),(23,26)],wood,3)
    elif name=="chord":
        for x,y in [(5,20),(18,17)]:
            oval(x,y,9,7,pink)
            rect(x+6,y-13,3,16,pink)
        line([(11,8),(26,5)],pink,3)
    elif name=="bow":
        poly([(5,6),(27,21),(26,6),(5,21)],red)
        for j in (-1,1):line([(16,14),(16+j*6,27)],pearlwine,4)
        oval(12,11,8,8,pink)
    elif name=="program":
        rect(6,4,20,24,lake)
        rect(9,6,15,20,ice)
        for j in range(4):rect(11,9+4*j,10-j,2,blue)
    elif name=="rose":
        line([(9,28),(19,10)],moss)
        oval(5,16,9,5,sage)
        oval(11,4,16,14,pearlwine)
        oval(13,5,10,9,red)
        rect(16,8,4,4,pink)
    else:
        rect(5,23,22,4,wood)
        rect(14,7,4,19,soil)
        rect(6,5,20,13,lake)
        for j in range(3):rect(9,8+j*3,13,1,cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["swanbow."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["ballet","swan","dance",name],
        theme=["ballet","swan"], file=f"portable/swanbow/{name}.png",
        preview=f"portable/swanbow/{name}.png", version="0.1.0", style="pixel-art",
        source="source/swanbow.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flutter=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    waving(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'fan.png').tobytes()
    unique.add(cell.tobytes())
    flutter.paste(cell,(32*frame,0))
assert len(unique)==8
flutter.save(out/"flutter.png")
records["swanbow.fan"]["animations"]={"waving":dict(file="portable/swanbow/flutter.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"swanbow.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Swan Ballet Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"swanbow-v0.1.0-contact-sheet.png")

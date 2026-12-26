"""Draw sixteen worklight sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/worklight")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["sweeper","refuse","tanker","plough","tow","lift","hopper","bin","booth","grate","wheel","spanner","lamp","pump","salt","barrier"]):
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
    steel,night,signal,glass,hull,amber,grass,white="#60768a","#202033","#fa6d26","#37839c","#9eafbf","#ffc646","#558744","#fff5dd"
    def wheel(x,y):
        oval(x,y,7,7,night)
        oval(x+2,y+2,3,3,hull)
    def broom(f):
        from math import pi,cos,sin
        rect(5,9,14,13,signal)
        rect(6,10,10,6,glass)
        rect(5,6,14,3,amber)
        rect(15,11,12,11,hull)
        rect(17,13,9,3,steel)
        wheel(18,19)
        oval(3,17,13,13,steel)
        for k in range(4):
            a=f*pi/4+k*pi/2
            line([(9,23),(9+round(5*cos(a)),23+round(5*sin(a)))],amber if k==0 else night,2)
        rect(8,22,3,3,signal)
    if name=="sweeper": broom(0)
    elif name in ("refuse","tanker","plough","tow","lift"):
        rect(6,12,23,10,steel)
        rect(6,9,10,12,signal if name in ("lift","plough") else white)
        rect(6,10,8,6,glass)
        rect(10,6,4,3,amber)
        if name=="refuse":
            rect(16,6,13,14,grass)
            for x in (18,22,26): rect(x,8,2,10,sage)
        if name=="tanker":
            oval(14,6,15,15,glass)
            rect(20,6,3,15,hull)
        if name=="plough":
            poly([(3,12),(7,20),(7,26),(3,26)],amber)
            poly([(16,10),(29,10),(25,18),(18,18)],signal)
        if name=="tow":
            line([(17,17),(24,5),(27,7),(27,15)],red,3)
            rect(24,15,5,3,night)
        if name=="lift":
            line([(18,15),(18,6),(26,6)],amber,3)
            rect(22,4,7,7,steel)
        wheel(8,19)
        wheel(20,19)
    elif name=="hopper":
        for x in (6,23): rect(x,10,3,18,night)
        poly([(4,8),(28,8),(20,21),(12,21)],hull)
        rect(3,5,26,5,signal)
        rect(12,21,8,4,glass)
    elif name=="bin":
        rect(7,9,18,17,grass)
        rect(5,6,22,5,teal)
        rect(12,3,8,4,teal)
        rect(10,13,12,5,white)
        for x in (8,20): rect(x,24,4,5,night)
    elif name=="booth":
        rect(6,8,20,20,hull)
        rect(6,11,20,8,glass)
        rect(4,4,24,5,teal)
        rect(14,10,3,10,night)
        rect(10,21,13,4,amber)
    elif name=="grate":
        rect(3,6,26,20,steel)
        for x in range(5,28,4): rect(x,9,2,14,night)
        rect(4,14,24,3,hull)
    elif name=="wheel":
        oval(4,4,24,24,night)
        oval(8,8,16,16,hull)
        oval(12,12,8,8,steel)
        for x in (11,19):
            for y in (11,19): rect(x,y,2,2,night)
    elif name=="spanner":
        line([(6,26),(23,9)],hull,6)
        oval(15,3,13,13,steel)
        rect(21,3,8,8,night)
        oval(3,21,8,8,steel)
        oval(5,23,4,4,cream)
    elif name=="lamp":
        line([(8,28),(8,5),(23,5),(23,10)],night,3)
        rect(16,9,13,5,steel)
        oval(19,14,8,6,amber)
    elif name=="pump":
        rect(6,4,16,23,glass)
        rect(8,6,12,9,white)
        rect(4,25,20,4,night)
        line([(22,20),(27,20),(27,10),(24,7)],steel,2)
        rect(9,18,9,4,amber)
    elif name=="salt":
        poly([(3,26),(11,11),(21,11),(29,26)],hull)
        rect(11,5,10,6,steel)
        rect(8,17,16,5,glass)
        rect(13,15,5,9,white)
    else:
        rect(6,21,20,6,steel)
        rect(14,5,4,17,night)
        rect(4,6,24,10,amber)
        for x in (7,14,21): line([(x,13),(x+4,7)],night,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["worklight."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["urban","service","utility",name],
        theme=["urban","service"], file=f"portable/worklight/{name}.png",
        preview=f"portable/worklight/{name}.png", version="0.1.0", style="pixel-art",
        source="source/worklight.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




sweep=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    broom(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'sweeper.png').tobytes()
    unique.add(cell.tobytes())
    sweep.paste(cell,(32*frame,0))
assert len(unique)==8
sweep.save(out/"sweep.png")
records["worklight.sweeper"]["animations"]={"broom":dict(file="portable/worklight/sweep.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"worklight.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Municipal Service Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"worklight-v0.1.0-contact-sheet.png")

"""Draw sixteen servodash sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/servodash")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["walker","fork","auger","scan","claw","tank","sweep","pad","portal","hoist","charge","washer","dispatch","servos","sensor","console"]):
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
    steel,slate,night,orange,gold,glow,cyan,ivory="#5d788f","#324660","#182038","#fb7240","#ffbe44","#94f7e3","#23888d","#fff3cc"
    def march(f):
        stride=(0,2,4,2,0,-2,-4,-2)
        h=f%2
        for s in (-1,1):
            k=10 if s<0 else 20
            x=k+s*(1+stride[f]//2)
            y=26-(2 if s*stride[(f+2)%8]>0 else 0)
            line([(k,15),(k+2,19+h),(x,y)],slate,4)
            rect(k,17+h,5,4,gold)
            rect(x-2,y-1,6,4,steel if s<0 else cyan)
        rect(7,5+h,18,12,orange)
        rect(6,5+h,20,3,ivory)
        rect(10,8+h,15,6,night)
        rect(14,9+h,10,3,glow)
        rect(4,10+h,5,8,cyan)
        rect(9,3+h,4,2,gold)
    if name=="walker": march(0)
    elif name=="fork":
        rect(5,6,15,13,gold)
        rect(10,9,10,5,cyan)
        for x in (6,15): rect(x,18,4,9,steel)
        rect(21,9,3,15,orange)
        rect(18,15,6,4,slate)
        rect(21,23,9,3,ivory)
    elif name=="auger":
        rect(4,6,15,13,red)
        rect(6,9,10,5,glow)
        for x in (6,14): rect(x,19,4,8,steel)
        rect(18,9,10,6,orange)
        poly([(20,15),(27,15),(23,28)],slate)
        for j in range(3): rect(19+j,16+3*j,9-2*j,2,ivory)
    elif name=="scan":
        for x in (9,19): rect(x,16,4,12,steel)
        rect(6,11,20,9,cyan)
        rect(14,6,4,6,slate)
        rect(5,3,22,6,steel)
        for x in (8,20): rect(x,4,4,4,glow)
        rect(11,13,10,4,night)
    elif name=="claw":
        rect(13,3,6,12,steel)
        rect(6,9,20,7,orange)
        for x in (5,22): rect(x,14,5,10,slate)
        for x in (5,18): rect(x,22,9,4,gold)
    elif name=="tank":
        oval(7,3,18,25,steel)
        rect(7,11,18,11,steel)
        for y in (8,20): rect(6,y,20,4,cyan)
        rect(13,3,6,4,night)
        rect(11,12,3,7,glow)
    elif name=="sweep":
        rect(5,7,22,11,orange)
        rect(8,9,16,5,night)
        for x in (5,18):
            rect(x,17,9,5,steel)
            for i in range(3): rect(x+i*4,22,2,5,slate)
    elif name=="pad":
        rect(3,4,26,24,steel)
        rect(6,7,20,18,slate)
        for x in (9,20): rect(x,10,3,12,gold)
        rect(10,15,12,3,gold)
    elif name=="portal":
        rect(4,4,24,23,steel)
        rect(9,10,14,17,night)
        for x in (6,12,18,24): rect(x,6,3,3,gold)
        for x in (5,24): rect(x,15,3,8,glow)
    elif name=="hoist":
        rect(14,3,4,11,steel)
        rect(9,8,14,9,gold)
        for x in (10,16): line([(x,15),(x+4,9)],slate,2)
        line([(16,16),(16,21),(21,21),(21,26),(12,26),(12,23)],steel,3)
    elif name=="charge":
        rect(12,3,8,5,steel)
        rect(7,6,18,22,cyan)
        for y in (9,15,21): rect(10,y,12,4,glow)
    elif name=="washer":
        rect(4,10,10,13,steel)
        rect(13,12,6,9,orange)
        for y in (6,16,26): line([(20,16),(28,y)],cyan,3)
    elif name=="dispatch":
        rect(14,18,4,11,steel)
        rect(9,3,14,21,night)
        oval(12,5,8,8,red)
        oval(12,14,8,8,glow)
    elif name=="servos":
        oval(3,3,26,26,slate)
        oval(6,6,20,20,orange)
        oval(10,10,12,12,night)
        rect(13,13,6,6,steel)
    elif name=="sensor":
        rect(4,8,24,16,steel)
        rect(6,10,20,12,night)
        oval(11,11,10,10,cyan)
        oval(12,12,5,5,glow)
    else:
        rect(7,4,18,24,slate)
        for y in (7,14,21):
            rect(10,y,12,4,steel)
            rect(11,y+1,3,2,gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["servodash."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["industrial","walkers","repair",name],
        theme=["industrial","walkers"], file=f"portable/servodash/{name}.png",
        preview=f"portable/servodash/{name}.png", version="0.1.0", style="pixel-art",
        source="source/servodash.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




step=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    march(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'walker.png').tobytes()
    unique.add(cell.tobytes())
    step.paste(cell,(32*frame,0))
assert len(unique)==8
step.save(out/"step.png")
records["servodash.walker"]["animations"]={"march":dict(file="portable/servodash/step.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"servodash.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Industrial Walker Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"servodash-v0.1.0-contact-sheet.png")

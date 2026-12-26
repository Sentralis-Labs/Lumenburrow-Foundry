"""Draw sixteen lunascan sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/lunascan")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["scanner","dome","beacon","oxygen","solar","dish","hatch","rover","tanker","plow","helmet","core","crater","flag","battery","crystal"]):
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
    navy,grape,iris,cyan,ice,hot,steel="#221846","#573484","#9073da","#14bee3","#87fff1","#fa457b","#68688d"
    def sweep(f):
        oval(3,3,26,26,grape)
        oval(5,5,22,22,navy)
        oval(9,9,14,14,teal)
        oval(10,10,12,12,navy)
        for x,y in ((12,9),(21,17),(10,20)):
            rect(x,y,2,2,hot)
        rim=[(16,5),(23,8),(26,16),(23,23),(16,26),(8,23),(5,16),(8,8)]
        poly([(16,16),rim[f-1],rim[f]],cyan)
        line([(16,16),rim[f]],ice)
        rect(15,15,3,3,cream)
    if name=="scanner": sweep(0)
    elif name=="dome":
        oval(4,5,24,24,cyan)
        oval(8,7,9,5,ice)
        rect(3,16,26,11,grape)
        rect(5,18,22,3,iris)
        rect(11,14,10,14,navy)
        rect(13,17,6,5,sky)
        rect(13,14,6,2,sun)
    elif name=="beacon":
        rect(13,11,6,15,grape)
        for y in (13,18,23): rect(12,y,8,2,hot)
        rect(6,25,20,4,navy)
        oval(11,4,10,9,hot)
        rect(14,5,4,4,cream)
        for x in (4,24): rect(x,7,4,2,sun)
    elif name=="oxygen":
        for x in (3,12,21):
            oval(x,7,8,20,cyan)
            rect(x+2,11,2,8,ice)
            rect(x,19,8,3,grape)
            rect(x+2,4,4,5,sun)
        rect(6,4,20,2,steel)
        rect(3,25,26,4,navy)
    elif name=="solar":
        rect(14,10,4,16,steel)
        rect(9,25,14,3,grape)
        rect(3,5,26,15,navy)
        for i in range(4):
            for j in range(2):
                rect(4+i*6,6+j*7,5,6,grape)
                rect(5+i*6,6+j*7,1,6,cyan)
    elif name=="dish":
        rect(14,14,5,13,steel)
        rect(9,25,15,4,navy)
        poly([(3,18),(24,4),(24,16),(19,22),(12,23)],iris)
        line([(4,19),(25,5)],grape,3)
        line([(17,17),(10,6)],cyan)
        oval(7,3,6,6,sun)
    elif name=="hatch":
        rect(4,4,24,24,grape)
        oval(5,5,22,22,navy)
        oval(8,8,16,16,steel)
        oval(10,10,12,12,teal)
        rect(11,15,10,2,ice)
        for x in (4,25): rect(x,6,3,6,sun)
    elif name in ("rover","tanker","plow"):
        if name=="rover":
            rect(4,15,24,6,sun)
            rect(9,11,4,6,cyan)
            rect(17,9,4,9,grape)
            rect(24,4,2,12,steel)
            rect(18,4,7,4,hot)
            wheels=(5,20)
        elif name=="tanker":
            rect(3,15,26,7,cyan)
            rect(4,9,8,7,grape)
            rect(4,10,5,4,ice)
            oval(12,6,17,12,cream)
            for x in (15,23): rect(x,7,2,10,cyan)
            wheels=(4,13,22)
        else:
            rect(6,14,23,8,sun)
            rect(13,6,12,9,grape)
            rect(14,8,9,6,cyan)
            rect(4,12,4,13,iris)
            rect(2,24,6,3,steel)
            wheels=(9,21)
        for x in wheels:
            oval(x,19,7,8,navy)
            rect(x+2,21,3,4,iris)
    elif name=="helmet":
        oval(4,3,24,24,cream)
        oval(6,6,20,16,navy)
        oval(8,7,16,12,sun)
        rect(10,9,7,3,cream)
        rect(9,25,14,3,steel)
        for x in (3,25): rect(x,12,4,8,iris)
    elif name=="core":
        rect(10,5,12,22,ice)
        for i,c in enumerate((navy,iris,grape,steel)): rect(12,9+4*i,8,4,c)
        for y in (3,25): rect(8,y,16,4,grape)
    elif name=="crater":
        oval(3,9,26,16,steel)
        oval(5,7,22,15,iris)
        oval(7,10,18,10,grape)
        oval(9,13,14,6,navy)
        for x,y in [(5,6),(20,4),(25,25)]: rect(x,y,3,3,steel)
    elif name=="flag":
        oval(4,23,18,6,steel)
        rect(9,4,3,22,navy)
        poly([(12,4),(28,6),(24,11),(28,16),(12,14)],hot)
        rect(15,7,6,5,sun)
        rect(17,7,2,5,cream)
    elif name=="battery":
        rect(6,6,20,22,navy)
        for x in (9,20): rect(x,3,4,4,steel)
        rect(8,9,16,16,grape)
        poly([(16,10),(21,10),(17,16),(21,16),(12,24),(15,18),(11,18)],ice)
    else:
        poly([(7,28),(4,13),(12,5),(17,16),(21,3),(28,9),(23,27)],grape)
        poly([(11,26),(6,13),(12,6),(14,18)],iris)
        poly([(18,24),(19,9),(21,4),(26,10)],cyan)
        rect(20,9,2,8,ice)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["lunascan."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["lunar","survey","space",name],
        theme=["lunar","survey"], file=f"portable/lunascan/{name}.png",
        preview=f"portable/lunascan/{name}.png", version="0.1.0", style="pixel-art",
        source="source/lunascan.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




sweeping=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    sweep(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'scanner.png').tobytes()
    unique.add(cell.tobytes())
    sweeping.paste(cell,(32*frame,0))
assert len(unique)==8
sweeping.save(out/"sweeping.png")
records["lunascan.scanner"]["animations"]={"sweep":dict(file="portable/lunascan/sweeping.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"lunascan.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Lunar Survey Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"lunascan-v0.1.0-contact-sheet.png")

"""Draw sixteen hearthwing sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/hearthwing")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["phoenix","gateway","lantern","volcano","wings","cloud","nest","spark","fledgling","glider","twilight","solar","cinder","egg","feather","medallion"]):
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
    amber,blaze,hot,wine,sky,pearl,plume="#ff9f29","#ffdf58","#ed4238","#9f304f","#3cd8c3","#fff8cf","#7041ae"
    def head(u,v,c):
        oval(u-5,v-5,11,10,c)
        poly([(u+3,v),(u+9,v+2),(u+4,v+4)],amber)
        rect(u+1,v-2,2,3,ink)
    def burn(f):
        from math import cos,pi,sin
        t=f*pi/4
        for k in range(3):
            u=6+3*k+round(3*cos(t+k))
            poly([(15,21),(u,15+round(5*sin(t+k))),(u+1,27),(17,23)],(hot,amber,blaze)[k])
        oval(10,10,12,13,wine)
        poly([(15,17),(5,7+round(4*sin(t))),(8,19),(13,21)],hot)
        poly([(16,10),(14+round(2*cos(t)),4),(19,8),(23,4),(22,11)],blaze)
        head(19,13,hot)
    def altar(c):
        poly([(7,14),(25,14),(22,22),(25,27),(7,27),(10,22)],c)
        rect(5,10,22,6,amber);rect(6,10,20,3,blaze)
    if name=="phoenix":burn(0)
    elif name=="gateway":
        line([(6,19),(3,8),(16,4),(28,8),(25,20)],amber,3)
        oval(12,2,8,8,hot);altar(plume)
    elif name=="lantern":
        altar(hot)
        for u in (10,15,20):rect(u,16,2,10,wine);oval(u-1,18,5,5,blaze)
    elif name=="volcano":
        altar(ink)
        for u in (9,14,19):poly([(u,24),(u+2,16),(u+5,24)],hot if u!=14 else amber)
    elif name=="wings":
        for s in (-1,1):
            for k in range(3):line([(16,23),(16+12*s,5+6*k)],amber if k%2 else hot,3)
        altar(teal)
    elif name=="cloud":
        for u in (3,10,17):oval(u,13,12,13,sky)
        oval(10,15,11,11,pearl);rect(5,10,22,5,amber)
    elif name=="nest":
        altar(soil)
        for u in range(9,22,4):line([(u,25),(u+5,14)],wood,3)
    elif name=="spark":
        oval(8,10,16,16,amber);head(17,12,blaze);rect(15,5,3,4,hot)
    elif name=="fledgling":
        poly([(16,27),(4,10),(16,16),(26,9)],hot);oval(11,12,10,13,amber);head(16,10,amber)
    elif name=="glider":
        poly([(3,8),(16,16),(28,8),(21,19),(16,27),(11,19)],amber)
        oval(12,13,9,11,hot);head(16,11,hot)
    elif name=="twilight":
        poly([(4,4),(15,17),(27,4),(25,16),(16,25),(7,17)],plume)
        oval(12,14,9,13,pink);head(17,13,plume)
    elif name=="solar":
        for u in range(5,28,5):line([(16,22),(u,5)],blaze,4)
        oval(11,13,11,14,wine);head(16,11,hot)
    elif name=="cinder":
        poly([(4,27),(15,9),(27,26)],ink);oval(11,12,10,14,hot);head(17,10,plume)
    elif name=="egg":
        oval(7,4,18,24,wine);oval(8,5,14,17,hot)
        line([(9,18),(15,14),(19,18),(23,14)],blaze)
    elif name=="feather":
        poly([(4,25),(10,10),(28,4),(23,18)],hot);line([(3,28),(23,8)],blaze,3)
    else:
        oval(6,6,20,20,amber);oval(9,9,14,14,hot)
        poly([(16,10),(21,16),(16,22),(11,16)],blaze)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["hearthwing."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["phoenix","flame","sanctuary",name],
        theme=["phoenix","flame"], file=f"portable/hearthwing/{name}.png",
        preview=f"portable/hearthwing/{name}.png", version="0.1.0", style="pixel-art",
        source="source/hearthwing.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




kindling=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    burn(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'phoenix.png').tobytes()
    unique.add(cell.tobytes())
    kindling.paste(cell,(32*frame,0))
assert len(unique)==8
kindling.save(out/"kindling.png")
records["hearthwing.phoenix"]["animations"]={"burn":dict(file="portable/hearthwing/kindling.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"hearthwing.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Phoenix Sanctuary Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"hearthwing-v0.1.0-contact-sheet.png")

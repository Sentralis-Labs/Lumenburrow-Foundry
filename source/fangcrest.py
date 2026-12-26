"""Draw sixteen fangcrest sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/fangcrest")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["bat","fang","casket","clasp","mirror","goblet","bottle","key","portrait","rose","organ","candles","curtain","window","seal","eclipse"]):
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
    ruby,blood,slate,ash,ivory,night,gilt,moon,violet="#dc3758","#842044","#55526f","#95869a","#fff2c7","#20172d","#ecaf5f","#a1d6cd","#9756a2"
    def wings(f):
        from math import cos,sin,pi
        x,y=round(2*cos(f*pi/4)),round(4*sin(f*pi/4))
        for s in (-1,1):
            poly([(16,14+x),(16+s*8,9+y),(16+s*13,12+y),(16+s*10,20+y),(16+s*8,16+x),(16+s*6,21+x),(16,18+x)],violet)
            line([(16,16+x),(16+s*8,9+y),(16+s*13,12+y)],ash)
        oval(12,10+x,8,13,night)
        for u in (13,17):rect(u,13+x,2,2,ruby)
    if name=="bat":wings(0)
    elif name=="fang":
        oval(4,7,24,16,ruby);rect(6,12,20,6,night)
        for u in (8,19):poly([(u,12),(u+5,12),(u+2,24)],ivory)
    elif name=="casket":
        poly([(11,4),(21,4),(26,11),(21,27),(11,27),(6,11)],gilt)
        poly([(12,6),(20,6),(23,11),(19,25),(13,25),(9,11)],blood)
        rect(15,9,2,13,ivory);rect(11,12,10,2,ivory)
    elif name=="clasp":
        for u in (4,19):rect(u,10,9,11,blood)
        poly([(16,5),(23,15),(16,26),(9,15)],gilt);oval(13,11,6,9,ruby)
    elif name=="mirror":
        oval(6,4,20,19,gilt);oval(9,6,14,14,night)
        line([(11,14),(16,9)],slate);rect(14,21,4,6,blood)
    elif name=="goblet":
        rect(14,13,4,12,gilt);rect(8,23,16,4,night)
        oval(6,5,20,14,gilt);oval(7,5,18,7,blood);rect(11,7,6,2,ruby)
    elif name=="bottle":
        rect(13,5,6,13,slate);oval(7,12,18,15,blood);rect(11,4,10,4,gilt)
        rect(10,17,12,5,ruby);rect(11,14,2,5,ivory)
    elif name=="key":
        oval(4,4,14,14,blood);oval(7,7,8,8,gilt)
        line([(14,14),(26,26)],night,4);line([(23,23),(19,27)],night,3)
    elif name=="portrait":
        rect(6,4,20,24,gilt);rect(8,6,16,20,night)
        oval(12,8,9,10,ivory);poly([(9,16),(16,21),(23,16),(23,25),(9,25)],blood)
    elif name=="rose":
        rect(14,12,3,15,moon)
        for u,v in ((6,9),(12,5),(16,10),(10,13)):oval(u,v,10,9,blood)
        oval(12,10,8,8,ruby);rect(14,12,4,3,gilt)
    elif name=="organ":
        for j in range(5):
            v=5+abs(2-j)*3
            rect(4+5*j,v,4,23-v,ash)
        rect(4,18,24,7,blood)
        for u in range(6,26,4):rect(u,19,3,4,ivory)
    elif name=="candles":
        for u,v in ((6,13),(14,9),(22,13)):
            rect(u,v,4,23-v,ivory);oval(u,v-5,4,5,ruby)
        rect(5,22,22,4,gilt)
    elif name=="curtain":
        rect(5,6,22,19,night)
        for s in (-1,1):
            poly([(16,7),(16+s*10,17),(16+s*5,26),(16+s*13,26),(16+s*13,6)],blood)
        rect(3,6,26,3,gilt)
    elif name=="window":
        oval(5,5,22,22,night);oval(7,7,18,18,violet)
        for u,v in ((6,16),(16,6),(10,10),(10,22)):line([(u,v),(32-u,32-v)],night)
        oval(13,13,6,6,ruby)
    elif name=="seal":
        for u in (8,17):rect(u,13,7,14,night)
        oval(6,5,20,18,blood);oval(10,8,12,12,ruby)
        poly([(11,12),(21,12),(16,18)],gilt)
    else:
        oval(5,5,22,22,slate);oval(8,6,18,18,ruby);rect(7,15,17,3,blood)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["fangcrest."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["vampire","manor","gothic",name],
        theme=["vampire","manor"], file=f"portable/fangcrest/{name}.png",
        preview=f"portable/fangcrest/{name}.png", version="0.1.0", style="pixel-art",
        source="source/fangcrest.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flapping=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    wings(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'bat.png').tobytes()
    unique.add(cell.tobytes())
    flapping.paste(cell,(32*frame,0))
assert len(unique)==8
flapping.save(out/"flapping.png")
records["fangcrest.bat"]["animations"]={"wings":dict(file="portable/fangcrest/flapping.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"fangcrest.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Vampire Manor Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"fangcrest-v0.1.0-contact-sheet.png")

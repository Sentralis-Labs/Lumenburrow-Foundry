"""Draw sixteen skyhaunt sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/skyhaunt")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
haunt=Image.new('RGBA',(256,512))
for index, name in enumerate(["wisp","candle","chain","bat","mimic","knight","skull","slime","witch","book","crown","lantern","imp","eye","bell","reaper"]):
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
    def animate(f):
        from math import cos,sin,pi
        navy,shade,veil,ice,flame,cold,purple,coral="#161630","#414274","#7d74e1","#a5fff6","#ff6660","#3fcbc4","#a056ba","#ff8db8"
        a=f*pi/4
        b=round(2*cos(a))
        d=round(3*sin(a))
        y=14+b
        def eyes(h,c=ice):
            for x in (10,18):
                rect(x,h,4,4,navy)
                rect(x+1,h+1,2,2,c)
        def mist(c):
            for j in range(5):
                x=6+4*j
                h=round(24+2*cos(a+j*1.2))
                poly([(x,16+b),(x+4,16+b),(x+4,h-4),(x+2+d,h),(x,h-3)],c)
        def hood(c):
            mist(c)
            oval(6,y-8,20,15,c)
            oval(9,y-4,14,9,navy)
            eyes(y-2)
        if name=="wisp":
            mist(veil)
            oval(6,y-8,20,17,veil)
            oval(10,y-5,12,12,ice)
            eyes(y-2,cream)
        elif name=="candle":
            mist(purple)
            rect(10,y-3,12,9,cream)
            rect(9,y-5,14,4,sky)
            poly([(12,y-5),(16+d,3+b),(20,y-5)],flame)
            eyes(y)
        elif name=="chain":
            hood(shade)
            for j in range(5):
                x=4+5*j
                z=y+4+round(4*sin(a+.6*j))
                oval(x,z,5,5,sky)
                rect(x+2,z+2,1,1,navy)
        elif name=="bat":
            for s in (-1,1):
                poly([(16,y),(16+13*s,11+d*2),(16+11*s,19+d),(16+8*s,16+d),(16+5*s,21)],purple)
                poly([(16+s*3,y),(16+s*8,y-9),(16+s*8,y)],shade)
            oval(8,y-3,16,12,navy)
            eyes(y,flame)
            for x in (12,18):rect(x,y+5,2,3,cream)
        elif name=="mimic":
            mist(cold)
            rect(5,y-6,22,12,navy)
            rect(5,y-7+d,22,5,wood)
            rect(4,y+5,24,4,wood)
            for j in range(4):rect(8+j*5,y-2+d,2,2,cream)
            rect(13,y+4,6,5,sun)
            eyes(y,flame)
        elif name=="knight":
            hood(veil)
            rect(6,y-7,20,6,shade)
            rect(5,y-4,22,2,sky)
            rect(14,y-9,4,7,flame)
            for j in range(4):rect(9+j*4,y+2,2,4,shade)
        elif name=="skull":
            mist(cold)
            oval(5,y-9,22,19,shade)
            oval(6,y-8,20,17,cream)
            for j in range(3):rect(11+j*4,y+6,2,4,cream)
            eyes(y-2,purple)
            rect(15,y+2,2,2,shade)
        elif name=="slime":
            oval(4+d,10+b,23,18-b,cold)
            oval(9+d,12+b,5,3,ice)
            eyes(18+b)
            rect(3,25,26,3,teal)
        elif name=="witch":
            hood(purple)
            poly([(9,y-4),(17+d,3+b),(22,y-4)],navy)
            rect(3,y-6,26,3,shade)
            rect(14,y-7,5,4,sun)
        elif name=="book":
            mist(veil)
            rect(4,y-4,24,12,berry)
            for s in (-1,1):
                x=16+s*12
                poly([(16,y-3),(x,y-6+d),(x,y+4+d),(16,y+7)],cream)
                line([(16+s*3,y+2),(16+s*9,y+d)],purple)
            eyes(y-2,flame)
        elif name=="crown":
            hood(shade)
            poly([(7,y-4),(5,y-10),(12,y-7),(16,y-10),(20,y-7),(27,y-10),(25,y-4)],sun)
            rect(13,y-7,6,4,flame)
        elif name=="lantern":
            mist(flame)
            oval(10,y-9,12,10,navy)
            oval(12,y-7,8,8,ice)
            rect(7,y-5,18,13,sun)
            for k in (-5,6):rect(6,y+k,20,3,shade)
            eyes(y,flame)
        elif name=="imp":
            hood(berry)
            for s in (-1,1):
                poly([(16+6*s,y-4),(16+11*s,y-10),(16+9*s,y)],sun)
                rect(15+12*s,y+2+s*d,3,5,flame)
        elif name=="eye":
            mist(purple)
            oval(5,y-7,22,17,navy)
            oval(7,y-5,18,13,cream)
            oval(11+d,y-4,10,11,flame)
            rect(14+d,y-2,4,7,navy)
        elif name=="bell":
            oval(12+d,21+b,7,7,wood)
            oval(8,y-7,16,16,sun)
            rect(8,y,16,6,sun)
            rect(5,y+5,22,3,wood)
            eyes(y-1)
        else:
            hood(navy)
            rect(24,8+b,2,20,wood)
            poly([(26,6+b),(23,4+b),(15+d,6+b),(12+d,10+b),(21,7+b),(26,10+b)],cold)
            rect(22,y+3,6,3,purple)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["skyhaunt."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["dungeon","spirit","fantasy",name],
        theme=["dungeon","spirit"], file=f"portable/skyhaunt/{name}.png",
        preview=f"portable/skyhaunt/{name}.png", version="0.1.0", style="pixel-art",
        source="source/skyhaunt.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




    unique=set()
    for frame in range(8):
        cell=Image.new("RGBA",(32,32))
        draw=ImageDraw.Draw(cell)
        animate(frame)
        bounds=cell.getbbox()
        assert bounds and min(bounds[:2])>=1 and max(bounds[2:])<=31,(name,frame,bounds)
        if frame==0: assert cell.tobytes()==Image.open(out/(name+".png")).tobytes()
        unique.add(cell.tobytes())
        haunt.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["skyhaunt."+name]["animations"]={"haunt":dict(file="portable/skyhaunt/haunt.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
haunt.save(out/"haunt.png")
atlas.save(out/"atlas.png")
(out/"skyhaunt.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Dungeon Spirit Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"skyhaunt-v0.1.0-contact-sheet.png")

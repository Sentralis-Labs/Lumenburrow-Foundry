"""Draw sixteen dockdance sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/dockdance")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
operate=Image.new('RGBA',(256,512))
for index, name in enumerate(["crane","lock","tide","hoist","spool","drawbridge","buoy","radar","paddle","horn","pump","chute","forklift","gate","beacon","anchor"]):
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
        from math import sin,cos,pi
        a=f*pi/4
        u,v=round(4*sin(a)),round(4*cos(a))
        steel,night,blue,water,amber,white,coral,mint="#62879c","#193458","#206694","#39b9c3","#ffb431","#eaffef","#f35f4c","#8aeabc"
        def cargo(x,y):
            rect(x,y,9,8,wood)
            rect(x+1,y+1,7,6,amber)
            line([(x,y),(x+8,y+7)],soil)
        def waves(y):
            for x in range(3,29):
                rect(x,y+round(2*sin((x+f*2)*pi/8)),1,3,water)
        def arc(r):
            return (15+round(r*cos(a)),15+round(r*sin(a)))
        if name=="crane":
            rect(5,5,4,22,night)
            rect(3,5,26,3,amber)
            line([(7,19),(18,7)],steel)
            rect(20+u,8,2,10+v,night)
            cargo(16+u,17+v)
        elif name=="lock":
            for x in (3,25):rect(x,4,4,23,night)
            rect(7,15+v,18,12-v,blue)
            rect(7,14+v,18,3,water)
            rect(11+u,11+v,9,4,coral)
            rect(12+u,8+v,4,3,white)
        elif name=="tide":
            rect(13,3,6,25,night)
            for y in range(5,27,4):rect(14,y,5,2,white)
            rect(9,15+v,13,4,amber)
            waves(21+u//2)
        elif name=="hoist":
            rect(4,4,24,4,steel)
            for x in (10,20):rect(x,7,2,10+u,night)
            rect(9,14+u,14,3,amber)
            oval(13,15+u,6,6,coral)
            line([(16,19+u),(16+v,23+u),(21+v,21+u)],night)
        elif name=="spool":
            oval(4,4,23,23,night)
            oval(7,7,17,17,amber)
            for i in (5,9):
                draw.arc((i,i,30-i,30-i),f*45,f*45+229,fill=wood,width=2)
            line([(15,15),arc(11)],steel,3)
            oval(12,12,7,7,coral)
        elif name=="drawbridge":
            for x in (3,24):rect(x,14,5,14,night)
            line([(5,18),(15-u//2,11+v)],amber,4)
            line([(27,18),(17-u//2,11+v)],steel,4)
            waves(22)
        elif name=="buoy":
            oval(9+u,14+v,14,8,coral)
            rect(14+u,8+v,4,11,white)
            rect(13+u,7+v,6,4,amber)
            waves(21)
        elif name=="radar":
            oval(3,3,25,25,night)
            draw.ellipse((7,7,23,23),outline=blue,width=2)
            draw.pieslice((4,4,26,26),f*45-46,f*45,fill=water)
            line([(15,15),arc(11)],mint)
            rect(19,18,3,3,white)
        elif name=="paddle":
            oval(4,4,23,23,blue)
            for i in range(6):
                x,y=15+round(10*sin(a+i*pi/3)),15+round(10*cos(a+i*pi/3))
                line([(15,15),(x,y)],steel)
                rect(x-2,y-2,5,5,amber if i else coral)
            waves(23)
        elif name=="horn":
            rect(6,12,10,7,steel)
            poly([(12,12),(18,6),(18,25),(12,19)],amber)
            rect(7,18,4,9,night)
            for j in range(2):
                r=3+(f+4*j)%8
                draw.arc((18-r,15-r,18+r,15+r),300,60,fill=coral if j else water,width=2)
        elif name=="pump":
            rect(5,17,12,11,night)
            rect(10,6+v,3,14-v,steel)
            line([(4,6+v),(22+u,9-v)],coral,3)
            line([(16,18),(24,18),(24,22)],blue,4)
            rect(23,22+f%5,3,3,water)
        elif name=="chute":
            poly([(3,4),(28,4),(19,16),(12,16)],steel)
            rect(11,14,9,4,night)
            for j in range(3):
                rect(11+3*j,17+(f+3*j)%8,3,3,amber)
            rect(7,26,18,3,wood)
        elif name=="forklift":
            rect(4,15,13,10,amber)
            rect(5,7,9,10,night)
            rect(7,9,6,6,water)
            rect(16,4,3,20,night)
            rect(18,17+v,11,3,steel)
            cargo(19,9+v)
            for x in (4,13):oval(x,22,6,6,night)
            rect(6+u//2,15,3,2,white)
        elif name=="gate":
            for x in (4,24):
                rect(x,4,4,23,steel)
                rect(x,5,4,4,coral if f<4 else mint)
            for x in (7-u,16+u):
                rect(x,10,9,15,night)
                line([(x,20),(x+8,13)],amber,3)
            rect(13+v,6,6,2,blue)
        elif name=="beacon":
            poly([(9,28),(13,11),(19,11),(23,28)],white)
            rect(11,19,10,5,coral)
            rect(11,9,10,6,night)
            line([(16,11),(16+u*3,11+v*2)],amber,3)
            oval(13,8,6,6,white)
        else:
            rect(14+u,3,3,18+v,steel)
            rect(9+u,12+v,13,3,amber)
            line([(7+u,18+v),(15+u,24+v),(24+u,18+v)],night,4)
            waves(23)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["dockdance."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["harbor","cargo","machinery",name],
        theme=["harbor","cargo"], file=f"portable/dockdance/{name}.png",
        preview=f"portable/dockdance/{name}.png", version="0.1.0", style="pixel-art",
        source="source/dockdance.py", license="CC0-1.0", dependencies=[],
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
        operate.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["dockdance."+name]["animations"]={"operate":dict(file="portable/dockdance/operate.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
operate.save(out/"operate.png")
atlas.save(out/"atlas.png")
(out/"dockdance.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Harbor Machinery Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"dockdance-v0.1.0-contact-sheet.png")

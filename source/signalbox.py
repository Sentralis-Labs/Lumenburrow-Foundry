"""Draw sixteen signalbox sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/signalbox")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
traffic=Image.new('RGBA',(256,512))
for index, name in enumerate(["lights","crossing","arrow","tram","train","tunnel","bollard","parking","detour","runway","pier","timer","barrier","beacon","lift","camera"]):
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
        from math import pi,sin,cos
        navy,steel,silver,amber,aqua,stop,go,ice="#1e2338","#495170","#a4b2c2","#ffba33","#27cbde","#fd5253","#50eb93","#e6ffff"
        a=f*pi/4
        t=round(3*cos(a))
        def board(x,y,w,h):
            rect(14,y+h-1,4,29-y-h,silver)
            rect(x,y,w,h,steel)
            rect(x+2,y+2,w-4,h-4,navy)
        def dot(x,y,c):
            oval(x-2,y-2,5,5,c)
        if name=="lights":
            board(10,3,12,23)
            for j,c in enumerate((stop,amber,go)):
                dot(16,8+j*6,c if j==(0,0,0,1,2,2,2,1)[f] else steel)
            rect(11,5+f*2,2,4,ice)
        elif name=="crossing":
            board(5,3,22,22)
            dot(16,9,go)
            line([(16,11),(16,16),(16+t,21)],go,2)
            line([(16,16),(16-t,21)],go,2)
            line([(11,13+t),(16,12),(21,13-t)],go,2)
            rect(8,22,2+f*2,1,amber)
        elif name=="arrow":
            board(3,6,26,16)
            for i in range(3):
                x=6+6*i+f%3
                line([(x,10),(x+4,14),(x,18)],(amber,go,ice,steel)[(i-f//2)%4],2)
        elif name=="tram":
            board(6,4,20,20)
            rect(9,9,14,10,amber)
            rect(11,10,10,5,navy)
            for x in (11,19): rect(x,16,2,2,ice)
            rect(9+f,11,3,3,aqua)
            rect(11,19,2,3,silver)
            rect(19,19,2,3,silver)
        elif name=="train":
            line([(6,4),(25,15)],ice,4)
            line([(25,4),(6,15)],ice,4)
            rect(14,9,4,19,silver)
            rect(4,15,24,8,navy)
            for i,x in enumerate((9,22)):
                oval(x-3,16,7,7,(stop,amber,berry,steel,navy,navy,navy,silver)[(f+i*4)%8])
        elif name=="tunnel":
            oval(4,4,24,22,steel)
            rect(4,15,24,12,steel)
            oval(8,8,16,17,navy)
            rect(8,15,16,12,navy)
            for j in range(4):
                y=11+(f+j*4)%16
                rect(10,y,12,2,go if j==0 else silver)
        elif name=="bollard":
            rect(6,23,20,6,steel)
            y=(4,6,10,15,19,16,11,7)[f]
            rect(11,y,10,24-y,navy)
            rect(11,y,10,3,amber)
            rect(11,y+3,10,2,stop)
        elif name=="parking":
            board(6,3,20,22)
            rect(11,7,3,11,ice)
            rect(13,7,7,7,ice)
            rect(13,9,4,3,navy)
            for j in range(8): rect(8+j*2,20,2,2,go if j<=f else stop)
        elif name=="detour":
            rect(3,8,26,16,navy)
            for j in range(3):
                x=6+j*7
                line([(x+4,11),(x,16),(x+4,21)],amber if j!=(f//2)%3 else silver,3)
            rect(25-3*f,5,4,3,stop)
        elif name=="runway":
            poly([(4,28),(12,4),(20,4),(28,28)],steel)
            for i in range(4):
                y=5+i*6
                for s in (-1,1):
                    rect(15+s*(3+2*i),y,3,3,ice if i==f//2 else aqua)
            rect(15,5+f*3,2,3,amber)
        elif name=="pier":
            for i,c in enumerate((ice,stop,ice,stop)): rect(12,12+i*4,8,4,c)
            rect(10,7,12,6,navy)
            rect(8,6,16,2,steel)
            rect(12,8,8,4,amber)
            line([(16,9),(16+round(12*cos(a)),9+round(5*sin(a)))],sun,3)
            rect(7,27,18,2,aqua)
        elif name=="timer":
            board(5,4,22,21)
            for j in range(8):
                x=16+round(6*cos(j*pi/4))
                y=14+round(6*sin(j*pi/4))
                rect(x-1,y-1,3,3,amber if j<=f else steel)
            dot(16,14,stop)
        elif name=="barrier":
            rect(4,18,7,11,steel)
            b=(1.37,1.25,.82,.4,.03,.27,.63,1.12)[f]
            for j in range(6):
                x=7+round(3.66*j*cos(b))
                y=23-round(3.66*j*sin(b))
                rect(x-2,y-2,5,5,stop if j%2 else ice)
            dot(7,23,amber)
        elif name=="beacon":
            rect(9,17,14,11,steel)
            oval(10,9,12,13,stop)
            rect(6,21,20,3,navy)
            for j in range(5):
                b=pi+j*pi/4
                x=16+round(11*cos(b))
                y=16+round(11*sin(b))
                rect(x-1,y-1,3,3,amber if j==f%5 else stop)
            rect(11+f,12,2,6,ice)
        elif name=="lift":
            board(6,4,20,20)
            for j in range(3):
                y=8+5*j
                line([(12,y+3),(16,y),(20,y+3)],go if j==(7-f)//3 else steel,2)
            rect(8,20-2*f,2,3,ice)
        else:
            rect(14,15,4,13,steel)
            rect(4,7,24,13,silver)
            rect(3,6,26,4,navy)
            oval(10+t,10,10,10,navy)
            dot(15+t,15,aqua)
            rect(21,11,3,3,stop if f<4 else steel)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["signalbox."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["modern","urban","signals",name],
        theme=["modern","urban"], file=f"portable/signalbox/{name}.png",
        preview=f"portable/signalbox/{name}.png", version="0.1.0", style="pixel-art",
        source="source/signalbox.py", license="CC0-1.0", dependencies=[],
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
        traffic.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["signalbox."+name]["animations"]={"traffic":dict(file="portable/signalbox/traffic.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
traffic.save(out/"traffic.png")
atlas.save(out/"atlas.png")
(out/"signalbox.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"City Signal Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"signalbox-v0.1.0-contact-sheet.png")

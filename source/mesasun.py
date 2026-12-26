"""Draw sixteen mesasun sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/mesasun")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["tumbleweed","table","needles","arch","hoodoo","ledges","ridge","agave","pear","barrel","aloe","jade","giant","trail","oasis","sunset"]):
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
    dusk,brick,sand,peach,jade,lime,bloom="#733452","#b44434","#ff9642","#ffcb69","#186456","#a5ce46","#ff4978"
    def tumble(f):
        from math import cos,sin,pi
        a=f*pi/4
        for j in range(7):
            b=a+j*2*pi/7
            u,v=round(12*cos(b)),round(12*sin(b))
            line([(16,16),(16+u,16+v)],wood)
            line([(16+round(u*.67),16+round(v*.67)),(16+round(10*cos(b+.57)),16+round(10*sin(b+.57)))],sand)
        draw.ellipse((9,9,23,23),outline=brick,width=2)
        oval(14+round(7*cos(a)),14+round(7*sin(a)),5,5,peach)
    if name=="tumbleweed":tumble(0)
    elif index<7:
        def rock(x,y,w,h):
            poly([(x-w,y+h),(x-w//2,y),(x+w//2,y),(x+w,y+h)],brick)
            rect(x-w//2,y+h//2,w,2,sand)
            oval(x-w,y-2,2*w,5,peach)
        if index==1:
            rock(16,10,12,16)
            rect(5,11,23,4,sand)
        if index==2:
            rock(10,14,6,13)
            rock(20,5,5,22)
        if index==3:
            for x in (8,24):rock(x,11,5,16)
            rect(6,7,20,7,brick)
            oval(4,5,24,6,sand)
        if index==4:
            rock(16,10,6,17)
            oval(3,5,25,10,sand)
            oval(5,5,19,6,peach)
        if index==5:
            for j in range(3):rock(14+j*2,21-j*6,12-j*3,6)
        if index==6:
            for j in range(4):rock(6+j*6,18-4*j,4,9+4*j)
    elif name=="agave":
        for j in range(7):
            x=4+4*j
            poly([(11,24),(x,5+abs(j-3)*4),(20,24)],jade if j%2 else lime)
    elif name=="pear":
        oval(11,14,9,14,jade)
        for x in (5,16):
            oval(x,7,11,12,moss)
            oval(x+3,3,6,6,bloom)
    elif name=="barrel":
        oval(6,8,20,20,jade)
        for j in range(3):oval(8+6*j,9,4,18,moss)
        oval(11,5,10,6,bloom)
    elif name=="aloe":
        rect(14,7,3,21,jade)
        for j in range(4):line([(15,26-j*2),(6+j*6,15-j)],lime,3)
        oval(12,3,7,11,red)
    elif name=="jade":
        rect(14,12,4,16,dusk)
        for x,y in [(4,9),(11,4),(18,8),(10,12)]:oval(x,y,10,10,moss)
    elif name=="giant":
        rect(13,5,6,24,jade)
        for s in (-1,1):
            y=15+3*s
            line([(16,y),(16+10*s,y),(16+10*s,y-8)],moss,4)
        oval(12,3,8,5,bloom)
    elif name=="trail":
        poly([(4,27),(17,16),(11,9),(21,4),(15,10),(24,17),(14,27)],brick)
        line([(7,26),(20,17),(14,10)],sand)
    elif name=="oasis":
        oval(3,16,26,12,jade)
        oval(6,18,20,7,"#56dcdb")
        rect(12,8,3,12,wood)
        for x in (4,8,17,22):line([(13,6),(x,12)],moss,3)
    else:
        oval(8,5,16,16,sand)
        for j in range(3):rect(3+j*2,17+j*4,26-4*j,2,brick)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["mesasun."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["desert","mesa","sandstone",name],
        theme=["desert","mesa"], file=f"portable/mesasun/{name}.png",
        preview=f"portable/mesasun/{name}.png", version="0.1.0", style="pixel-art",
        source="source/mesasun.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




rolling=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    tumble(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'tumbleweed.png').tobytes()
    unique.add(cell.tobytes())
    rolling.paste(cell,(32*frame,0))
assert len(unique)==8
rolling.save(out/"rolling.png")
records["mesasun.tumbleweed"]["animations"]={"tumble":dict(file="portable/mesasun/rolling.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"mesasun.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Desert Mesa Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"mesasun-v0.1.0-contact-sheet.png")

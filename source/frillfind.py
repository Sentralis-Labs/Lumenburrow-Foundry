"""Draw sixteen frillfind sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/frillfind")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["egg","longneck","rex","horns","plates","club","crest","scout","tram","crane","print","fern","lens","bone","camera","sign"]):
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
    mint,violet,pool,lemon,hot="#91dd29","#8547ce","#23d0b3","#ffdf33","#ff6053"
    def hatch(f):
        from math import sin,pi
        t=round(4*(1-cosine(f)))
        oval(6,11,20,17,cream)
        oval(10,10-t//2,12,10,mint)
        for x in (12,18):rect(x,13-t//2,2,3,ink)
        oval(6,10-t,20,8,cream)
        for j in range(3):oval(8+j*5,11-t,4,4,moss)
        line([(7,18),(11,21),(16,18),(21,21),(25,18)],wood,1)
        oval(15,22,6,5,moss)
        rect(14+round(4*sin(f*pi/4)),11-t,2,2,lemon)
    def cosine(f):
        from math import cos,pi
        return cos(f*pi/4)
    if name=="egg":hatch(0)
    elif index<=6:
        col=[ink,mint,hot,violet,pool,wood,pink][index]
        for x in (11,19):rect(x,20,4,8,soil)
        poly([(15,13),(28,19),(19,21)],col)
        oval(8,12,16,12,col)
        y=[0,4,7,12,17,16,7][index]
        line([(12,18),(8,y+4)],col,5)
        if index==3:
            oval(5,7,12,13,pink)
            poly([(8,15),(3,7),(12,13)],cream)
        if index==4:
            for j in range(3):
                x=9+j*5
                poly([(x,14),(x+3,7+j),(x+5,15)],sun)
        if index==5:
            oval(24,15,6,7,soil)
            for j in range(3):oval(10+4*j,11+j%2,5,5,sun)
        if index==6:line([(8,9),(17,4)],plum,3)
        oval(3,y,10,8,col)
        if index==2:
            rect(3,11,9,5,red)
            for x in (4,7):rect(x,15,2,2,cream)
        if index==6:rect(2,12,6,3,sun)
        rect(6,y+2,2,3,ink)
    elif index in (7,8,9):
        if index==7:
            rect(6,10,2,11,moss)
            rect(19,10,2,11,moss)
            rect(4,8,19,3,lemon)
            rect(3,17,25,6,mint)
        if index==8:
            for j in range(4):rect(5+6*j,10,2,11,soil)
            rect(3,8,26,3,hot)
            rect(3,17,26,6,sun)
        if index==9:
            line([(12,20),(22,5)],sun,4)
            line([(22,5),(25,14)],lemon,1)
            oval(23,13,5,5,red)
            rect(3,17,19,6,hot)
            rect(4,10,8,8,teal)
        for x in (5,19 if index!=9 else 14):
            oval(x,20,8,8,ink)
            oval(x+2,22,4,4,lemon)
    elif name=="print":
        oval(9,13,14,14,moss)
        for j in range(3):oval(5+8*j,5+(j-1)**2*3,6,7,moss)
    elif name=="fern":
        for j in range(4):
            line([(16,26),(7+j*6,6+abs(2-j)*4)],moss)
            oval(3+j*6,4+abs(2-j)*4,8,11,mint)
    elif name=="lens":
        line([(18,19),(27,28)],soil,4)
        oval(4,3,19,19,ink)
        oval(6,5,15,15,pool)
        rect(9,8,3,4,cream)
    elif name=="bone":
        line([(8,23),(23,8)],soil,8)
        for x,y in [(4,17),(8,21),(17,4),(21,8)]:oval(x-1,y-1,9,9,soil)
        line([(8,23),(23,8)],cream,5)
        for x,y in [(4,17),(8,21),(17,4),(21,8)]:oval(x,y,7,7,cream)
        line([(10,24),(24,10)],wood,1)
    elif name=="camera":
        rect(4,10,24,16,teal)
        rect(8,7,9,4,ink)
        oval(10,11,13,13,ink)
        oval(13,14,7,7,pool)
        rect(23,12,3,3,lemon)
    else:
        rect(14,16,4,13,wood)
        poly([(3,7),(21,7),(28,14),(21,20),(3,20)],sun)
        line([(8,13),(22,13)],ink)
        line([(17,9),(22,13),(17,17)],ink)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["frillfind."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["safari","dinosaur","park",name],
        theme=["safari","dinosaur"], file=f"portable/frillfind/{name}.png",
        preview=f"portable/frillfind/{name}.png", version="0.1.0", style="pixel-art",
        source="source/frillfind.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




hatching=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    hatch(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'egg.png').tobytes()
    unique.add(cell.tobytes())
    hatching.paste(cell,(32*frame,0))
assert len(unique)==8
hatching.save(out/"hatching.png")
records["frillfind.egg"]["animations"]={"hatch":dict(file="portable/frillfind/hatching.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"frillfind.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Dinosaur Safari Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"frillfind-v0.1.0-contact-sheet.png")

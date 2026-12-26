"""Draw sixteen featherpost sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/featherpost")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["banner","sentry","keeper","herald","scout","medic","sleep","gate","wall","span","trunk","quiver","feather","crest","acorn","nest"]):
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
    bark,oak,leaf,fern,cloth,honey="#442838","#a76036","#96bd43","#326644","#bd3542","#ffcc5f"
    def wave(f):
        from math import sin,pi
        rect(5,5,3,24,bark)
        rect(6,5,1,23,oak)
        oval(4,2,5,5,honey)
        for x in range(19):
            y=round(6+.11*x*sin(f*pi/4-x*.32))
            rect(x+8,y,1,13-x//7,cloth if x<14 else red)
            rect(x+8,y,1,1,sun)
            if 4<=x<=12:
                d=4-abs(x-8)
                rect(x+8,y+6-d,1,1+2*d,honey)
            if 7<=x<=9:rect(x+8,y+5,1,3,bark)
    def owl(c,shut=False):
        rect(9,11,14,14,c if c!=bark else oak)
        rect(11,14,10,9,belly)
        for x in (6,21):
            rect(x,5,5,15,c)
            rect(x+1,15,3,7,bark)
        rect(7,7,18,8,c)
        for x in (9,17):
            rect(x,9,6,5,cream)
            rect(x+2,10,3,1 if shut else 3,bark)
            rect(x,24,5,3,honey)
        rect(15,13,2,3,sun)
    belly="#e8ac61"
    if name=="banner": wave(0)
    elif name=="sentry":
        owl(oak)
        rect(4,7,2,22,belly)
        poly([(5,2),(8,9),(2,9)],sky)
    elif name=="keeper":
        owl(bark)
        rect(8,5,16,3,fern)
        rect(13,2,6,3,leaf)
        rect(20,17,9,11,bark)
        rect(22,19,5,7,honey)
    elif name=="herald":
        owl(oak)
        rect(10,16,12,4,sun)
        poly([(13,18),(5,12),(5,24)],honey)
        rect(4,12,3,13,cloth)
        rect(5,14,2,9,bark)
        rect(7,16,3,4,cream)
    elif name=="scout":
        owl(soil)
        for x in (2,22):
            rect(x,13,8,6,oak)
            for j in range(4):rect(x+2*j,18,2,j+2,wood if j%2 else bark)
    elif name=="medic":
        owl(wood)
        rect(10,17,12,9,fern)
        rect(12,20,8,2,cream)
        rect(15,18,2,6,cream)
    elif name=="sleep":
        owl(bark,True)
        rect(6,15,20,4,cloth)
        rect(20,19,3,6,red)
        rect(4,26,24,3,wood)
    elif name=="gate":
        for x in (5,22):
            rect(x,9,5,19,bark)
            rect(x,13,5,3,sun)
        rect(3,9,26,4,soil)
        rect(5,6,22,3,fern)
        rect(9,3,14,3,leaf)
        rect(13,8,6,6,cloth)
        rect(15,10,2,2,honey)
    elif name=="wall":
        rect(4,11,24,15,bark)
        for x in (4,10,16,22):
            rect(x,6,5,17,wood)
            rect(x,6,5,3,belly)
        rect(4,17,24,3,soil)
    elif name=="span":
        for i in range(9):
            x=3+i*3
            h=5-abs(4-i)
            rect(x,8+h,3,2,belly)
            rect(x,16+h,3,4,wood if i%2 else soil)
        for x in (3,26):
            rect(x,6,4,19,oak)
            rect(x,8,4,2,honey)
        for x in (9,15,21):rect(x,11,1,10,belly)
    elif name=="trunk":
        rect(10,4,12,24,bark)
        rect(12,6,3,22,oak)
        for x in (4,18):
            rect(x,7,10,7,fern)
            rect(x,6,9,5,leaf)
        rect(4,3,24,3,bark)
        rect(7,25,18,3,soil)
    elif name=="quiver":
        for x in (9,15,21):
            rect(x,5,2,14,wood)
            rect(x-1,3,4,6,cloth)
        rect(7,12,18,14,oak)
        for y in (12,23):rect(6,y,20,3,bark)
        rect(13,15,6,8,honey)
    elif name=="feather":
        poly([(6,22),(10,10),(19,4),(27,3),(25,15),(16,23)],oak)
        line([(4,28),(23,7)],belly,3)
        for x in (11,16,21):rect(x,26-x,5,2,cream)
    elif name=="crest":
        poly([(4,5),(27,5),(26,19),(16,28),(5,19)],honey)
        poly([(7,8),(24,8),(23,18),(16,24),(8,18)],cloth)
        for x in (9,18):rect(x,12,5,5,cream)
        rect(14,17,4,3,honey)
    elif name=="acorn":
        oval(7,10,19,18,wood)
        rect(10,14,4,8,belly)
        rect(16,4,3,7,bark)
        rect(18,3,7,4,leaf)
        oval(4,8,24,8,soil)
        for x in range(7,25,5):rect(x,10,3,2,oak)
    else:
        oval(4,7,24,19,fern)
        oval(7,10,18,13,leaf)
        for x in (10,18):oval(x,9,5,11,cream)
        rect(5,18,22,6,oak)
        rect(8,23,16,4,bark)
        for x in (6,13,20):rect(x,20,5,2,belly)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["featherpost."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["owl","voxel","fortress",name],
        theme=["owl","voxel"], file=f"portable/featherpost/{name}.png",
        preview=f"portable/featherpost/{name}.png", version="0.1.0", style="pixel-art",
        source="source/featherpost.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flutter=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    wave(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'banner.png').tobytes()
    unique.add(cell.tobytes())
    flutter.paste(cell,(32*frame,0))
assert len(unique)==8
flutter.save(out/"flutter.png")
records["featherpost.banner"]["animations"]={"wave":dict(file="portable/featherpost/flutter.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"featherpost.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Treetop Fortress Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"featherpost-v0.1.0-contact-sheet.png")

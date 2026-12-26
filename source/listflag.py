"""Draw sixteen listflag sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/listflag")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["pennant","lancer","guard","banner","maul","duelist","victor","horse","unicorn","stag","ram","runner","boar","cup","saddle","shield"]):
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
    iron,silver,blue,brass,green,fir,ruby="#344361","#aec8d5","#394c82","#efb638","#35ad8b","#165965","#b52649"
    def fly(f):
        rect(5,5,3,24,wood)
        oval(4,2,5,5,brass)
        for i in range(20):
            y=6+[0,1,2,1,0,-1,-2,-1][(i//3-f)%8]
            h=15-i*2//3
            y+=(15-h)//2
            rect(8+i,y,1,h,ruby if i<6 or i>10 else brass)
            rect(8+i,y,1,1,cream)
    if name=="pennant": fly(0)
    elif name in ("lancer","guard","banner","maul","duelist","victor"):
        k=["lancer","guard","banner","maul","duelist","victor"].index(name)
        c=[green,ruby,blue,wood,fir,red][k]
        for x in (10,18): rect(x,21,5,8,iron)
        rect(9,12,14,11,c)
        rect(11,15,10,3,brass)
        rect(7,12,18,4,silver)
        oval(10,3,12,12,iron)
        rect(10,5,12,4,c)
        rect(11,10,10,3,silver)
        rect(15,7,2,7,brass)
        if k==0:
            rect(5,5,2,24,wood)
            poly([(3,9),(6,2),(9,9)],silver)
        elif k==1:
            oval(15,12,14,14,brass)
            oval(17,14,10,10,ruby)
            line([(19,20),(22,17),(25,20)],cream)
        elif k==2:
            rect(5,3,2,26,brass)
            rect(3,5,7,13,blue)
            poly([(4,10),(6,7),(9,10),(6,14)],sun)
        elif k==3:
            line([(4,16),(26,24)],wood,3)
            rect(3,10,7,12,iron)
            rect(4,12,5,3,silver)
        elif k==4:
            line([(5,6),(12,23)],silver,2)
            line([(5,19),(14,15)],sun)
            rect(17,2,8,3,green)
        else:
            rect(24,7,3,12,wood)
            poly([(21,4),(29,4),(26,11),(24,11)],sun)
            rect(22,13,7,2,brass)
    elif name in ("horse","unicorn","stag","ram","runner","boar"):
        k=["horse","unicorn","stag","ram","runner","boar"].index(name)
        c=[wood,cream,"#cc8951",cream,green,iron][k]
        for x in ((12,17) if k==4 else (7,20)): rect(x,21,3,7,wood if k in (1,2,3,4) else soil)
        oval(4,12,20,12,c)
        rect(10,12,7,8,ruby)
        rect(10,17,7,2,sun)
        y=[6,7,8,12,5,14][k]
        rect(17,y+2,5,11,c)
        oval(16,y,11,9,c)
        rect(21,y+3,2,2,ink)
        if k==0:
            rect(16,4,3,10,soil)
            rect(25,10,4,4,sun)
            line([(7,15),(3,19),(3,25)],soil,3)
        elif k==1:
            poly([(21,8),(28,2),(25,9)],brass)
            line([(16,8),(13,10),(14,14)],green,3)
            oval(3,12,5,12,green)
        elif k==2:
            for x in (16,22):
                line([(x+2,9),(x,4),(x,2)],brass,2)
                rect(x+1,4,4,2,brass)
        elif k==3:
            oval(13,7,10,10,brass)
            oval(15,9,6,6,wood)
            rect(17,10,3,3,cream)
        elif k==4:
            poly([(25,9),(29,11),(25,13)],sun)
            poly([(9,16),(2,6),(9,10),(12,7)],fir)
        else:
            rect(23,18,6,5,pink)
            rect(21,17,3,5,brass)
            rect(22,16,2,5,cream)
            poly([(13,15),(16,8),(19,14)],ink)
    elif name=="cup":
        oval(3,5,26,13,wood)
        oval(5,7,22,9,(0,0,0,0))
        oval(8,4,16,15,brass)
        rect(8,4,16,5,sun)
        rect(12,7,3,8,cream)
        rect(14,17,4,8,wood)
        rect(8,24,16,4,brass)
    elif name=="saddle":
        rect(6,12,20,12,fir)
        rect(6,21,20,3,sun)
        rect(4,9,24,6,soil)
        for x in (4,23): rect(x,6,5,6,wood)
        rect(15,13,3,12,wood)
        rect(13,24,7,4,brass)
    else:
        poly([(5,4),(27,4),(27,20),(16,29),(5,20)],brass)
        poly([(8,7),(24,7),(24,19),(16,25),(8,19)],blue)
        poly([(10,15),(16,9),(22,15),(16,21)],cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["listflag."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["cavalry","tournament","knight",name],
        theme=["cavalry","tournament"], file=f"portable/listflag/{name}.png",
        preview=f"portable/listflag/{name}.png", version="0.1.0", style="pixel-art",
        source="source/listflag.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flutter=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    fly(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'pennant.png').tobytes()
    unique.add(cell.tobytes())
    flutter.paste(cell,(32*frame,0))
assert len(unique)==8
flutter.save(out/"flutter.png")
records["listflag.pennant"]["animations"]={"fly":dict(file="portable/listflag/flutter.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"listflag.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Tournament Cavalry Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"listflag-v0.1.0-contact-sheet.png")

"""Draw sixteen roseglass sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/roseglass")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["rose","pier","arch","lancet","spire","tomb","book","torch","bell","key","wing","owl","ram","crown","relic","banner"]):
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
    night,stone,silver,wine,gem,indigo="#231d34","#645870","#b4a8ae","#a13152","#28baa1","#494780"
    def rose(f):
        from math import cos,sin,pi
        oval(3,3,26,26,silver)
        oval(5,5,22,22,night)
        for j in range(8):
            x=round(13+8*cos(j*pi/4))
            y=round(13+8*sin(j*pi/4))
            oval(x,y,6,6,[sun,cream,gem,gem,indigo,wine,wine,red][(j-f)%8])
        oval(12,12,8,8,cream)
        oval(14,14,4,4,sun)
    if name=="rose":rose(0)
    elif name=="pier":
        rect(10,6,12,18,stone)
        rect(13,9,3,15,silver)
        for y in (4,23):rect(6,y,20,5,silver)
    elif name=="arch":
        line([(6,27),(6,14),(10,8),(16,4),(22,8),(26,14),(26,27)],silver,5)
        for x in (3,23):rect(x,14,7,3,stone)
    elif name=="lancet":
        for j in range(3):
            x=7+9*j
            poly([(x,5),(x-4,13),(x-4,27),(x+3,27),(x+3,13)],stone)
            poly([(x,9),(x-2,14),(x-2,25),(x+1,25),(x+1,14)],gem if j%2 else wine)
    elif name=="spire":
        poly([(16,3),(10,19),(22,19)],stone)
        rect(10,19,13,9,night)
        rect(8,17,17,4,teal)
        rect(14,10,5,2,sun)
    elif name=="tomb":
        rect(5,13,22,12,stone)
        rect(3,10,26,4,night)
        rect(7,7,17,4,silver)
        for x in (7,14,21):oval(x,16,4,6,teal)
    elif name=="book":
        rect(5,6,22,22,night)
        rect(6,22,20,4,cream)
        rect(5,5,22,18,wine)
        rect(8,5,2,18,sun)
        poly([(17,8),(13,14),(17,20),(21,14)],gem)
    elif name=="torch":
        rect(14,12,4,17,wood)
        poly([(9,17),(16,3),(22,16),(16,20)],red)
        oval(13,10,6,9,sun)
        rect(9,18,14,3,night)
    elif name=="bell":
        oval(12,20,8,8,wood)
        oval(8,6,16,17,sun)
        rect(8,13,16,10,sun)
        rect(5,20,22,4,cream)
        rect(14,3,4,4,wood)
    elif name=="key":
        line([(6,27),(21,11)],sun,4)
        oval(14,3,14,14,sun)
        oval(18,7,6,6,night)
        for x in (7,11):line([(x,33-x-2),(x+3,33-x)],cream)
    elif name=="wing":
        poly([(3,25),(6,9),(26,4),(28,23),(21,16),(17,23),(11,17)],stone)
        for x in (10,19,27):line([(7,10),(x,18)],silver,1)
    elif name=="owl":
        poly([(5,4),(16,10),(27,4),(24,23),(16,28),(8,23)],silver)
        for x in (7,17):
            oval(x,10,8,8,night)
            oval(x+2,12,4,4,sun)
        poly([(13,18),(16,23),(19,18)],wine)
    elif name=="ram":
        for x in (3,17):
            oval(x,5,12,13,night)
            oval(x+3,8,6,7,silver)
        poly([(9,12),(23,12),(20,27),(12,27)],stone)
        for x in (11,18):rect(x,15,3,3,gem)
    elif name=="crown":
        poly([(4,9),(10,16),(16,3),(22,16),(28,9),(24,25),(8,25)],teal)
        rect(8,21,17,3,sun)
        oval(13,13,7,7,gem)
    elif name=="relic":
        poly([(16,3),(5,15),(16,29),(27,15)],night)
        poly([(16,7),(9,15),(16,24),(23,15)],wine)
        rect(14,10,3,6,pink)
    else:
        rect(6,5,20,3,stone)
        poly([(9,7),(23,7),(23,22),(16,28),(9,22)],wine)
        poly([(16,9),(12,16),(16,21),(20,16)],sun)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["roseglass."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["gothic","cloister","abbey",name],
        theme=["gothic","cloister"], file=f"portable/roseglass/{name}.png",
        preview=f"portable/roseglass/{name}.png", version="0.1.0", style="pixel-art",
        source="source/roseglass.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




glowing=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    rose(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'rose.png').tobytes()
    unique.add(cell.tobytes())
    glowing.paste(cell,(32*frame,0))
assert len(unique)==8
glowing.save(out/"glowing.png")
records["roseglass.rose"]["animations"]={"rose":dict(file="portable/roseglass/glowing.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"roseglass.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Abbey Cloister Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"roseglass-v0.1.0-contact-sheet.png")

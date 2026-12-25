"""Draw sixteen wardkey sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/wardkey")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["lock","file","tunnel","tally","ring","ration","bunk","chain","torch","pass","guard","barrier","hatch","note","bucket","rat"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,soil,wood,cream,sun,pink,red,berry,sage,moss,teal,plum="#1d1830","#453954","#b66845","#ffe8b8","#ffb834","#ff9696","#e84455","#941c4b","#a6b7ac","#647587","#2a5856","#894168"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    def turn(f):
        oval(5,5,22,22,ink)
        oval(7,7,18,18,moss)
        oval(10,10,12,12,soil)
        x,y=[(0,-9),(6,-6),(9,0),(6,6),(0,9),(-6,6),(-9,0),(-6,-6)][f]
        line([(16,16),(16+x,16+y)],sun,4)
        oval(12+x,12+y,8,8,sun)
        oval(14+x,14+y,4,4,soil)
        rect(14,14,4,4,cream)
    if name=="lock": turn(0)
    elif name=="file":
        line([(6,26),(17,15)],wood,5)
        line([(13,19),(26,6)],soil,6)
        for i in range(5): line([(13+2*i,17-2*i),(16+2*i,20-2*i)],sage,1)
    elif name=="tunnel":
        oval(4,4,24,24,moss)
        rect(4,15,24,12,moss)
        oval(9,9,14,14,ink)
        rect(9,14,14,13,ink)
        rect(13,4,6,6,wood)
        for x in (6,24): rect(x,14,3,6,sun)
    elif name=="tally":
        rect(5,5,22,22,soil)
        for x in (9,13,17,21): rect(x,9,2,14,cream)
        line([(7,21),(24,10)],red)
    elif name=="ring":
        oval(7,4,16,14,sun)
        oval(10,6,10,10,ink)
        for x in (9,16):
            rect(x,13,3,14,moss)
            rect(x,22,6,4,soil)
    elif name=="ration":
        oval(4,9,24,17,soil)
        oval(4,8,24,11,wood)
        for x in (10,16,22): line([(x,9),(x-4,15)],cream,2)
        rect(8,21,16,4,moss)
    elif name=="bunk":
        for x in (5,24): rect(x,6,3,22,soil)
        for y in (9,20):
            rect(6,y,20,5,wood)
            rect(7,y-2,18,3,sun)
            rect(7,y-3,6,4,cream)
            rect(7,y-3,6,1,wood)
    elif name=="chain":
        for x,y in [(5,17),(12,11),(18,5)]:
            oval(x,y,10,11,moss)
            oval(x+2,y+2,6,7,soil)
            rect(x+2,y+2,3,2,sage)
    elif name=="torch":
        line([(11,26),(17,14)],wood,5)
        draw.polygon([(14,16),(10,8),(16,10),(22,3),(24,12),(19,18)],red)
        oval(15,10,6,7,sun)
        line([(11,16),(20,19)],soil,4)
    elif name=="pass":
        rect(7,4,18,22,wood)
        rect(8,4,16,20,cream)
        for j in range(3): rect(11,8+j*4,10-j,2,soil)
        oval(16,17,10,11,berry)
        rect(19,20,4,4,red)
    elif name=="guard":
        rect(5,19,22,9,soil)
        oval(8,4,17,17,moss)
        rect(6,11,21,4,ink)
        rect(10,12,4,2,sun)
        rect(18,12,4,2,sun)
        rect(15,4,3,16,sage)
        rect(9,22,13,3,red)
    elif name=="barrier":
        for x in (6,12,18,24): rect(x,5,3,22,ink)
        for y in (8,21): rect(5,y,23,3,moss)
        rect(16,13,8,6,sun)
        rect(19,15,2,3,ink)
    elif name=="hatch":
        draw.polygon([(4,18),(15,12),(28,17),(17,26)],ink)
        draw.polygon([(4,18),(4,9),(15,4),(15,13)],wood)
        line([(5,19),(17,26),(27,18)],moss,2)
        rect(16,15,3,8,sage)
    elif name=="note":
        draw.polygon([(5,9),(22,4),(27,23),(11,28)],cream,outline=wood)
        line([(9,13),(15,18),(20,10),(24,16)],red)
        rect(13,17,4,4,ink)
    elif name=="bucket":
        draw.arc((7,4,24,23),180,360,soil,3)
        rect(6,13,20,14,wood)
        for y in (14,22): rect(5,y,22,3,soil)
        rect(9,10,14,3,moss)
    else:
        oval(4,17,20,10,moss)
        oval(9,12,14,10,soil)
        oval(15,8,9,9,ink)
        oval(14,6,6,6,soil)
        rect(16,7,2,2,pink)
        rect(20,10,2,2,sun)
        line([(7,23),(4,12),(9,7)],pink)
        rect(23,12,5,3,wood)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["wardkey."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["prison","castle","escape",name],
        theme=["medieval","castle"], file=f"portable/wardkey/{name}.png",
        preview=f"portable/wardkey/{name}.png", version="0.1.0", style="pixel-art",
        source="source/wardkey.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




unlock=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    turn(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'lock.png').tobytes()
    unique.add(cell.tobytes())
    unlock.paste(cell,(32*frame,0))
assert len(unique)==8
unlock.save(out/"unlock.png")
records["wardkey.lock"]["animations"]={"turn":dict(file="portable/wardkey/unlock.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"wardkey.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Prison Escape Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"wardkey-v0.1.0-contact-sheet.png")

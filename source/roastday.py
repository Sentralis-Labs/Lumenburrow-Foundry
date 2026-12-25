"""Draw sixteen roastday sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/roastday")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["drum","cherries","blossom","seedling","bean","basket","sorter","sack","trier","grinder","filter","pot","cup","press","pack","scale"]):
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
    def spin(f):
        rect(7,13,18,12,teal)
        rect(5,24,22,3,moss)
        oval(6,5,20,20,wood)
        oval(8,7,16,16,soil)
        for i in (0,3,5):
            dx,dy=[(6,0),(4,4),(0,6),(-4,4),(-6,0),(-4,-4),(0,-6),(4,-4)][(f+i)%8]
            line([(16,15),(16+dx,15+dy)],cream if not i else sun,2)
        oval(14,13,5,5,red)
    if name=="drum": spin(0)
    elif name=="cherries":
        line([(8,21),(14,8),(23,20)],moss)
        oval(11,6,15,6,sage)
        for x in (4,17):
            oval(x,15,11,12,berry)
            oval(x,14,10,10,red)
            rect(x+2,16,3,2,pink)
    elif name=="blossom":
        for x,y in [(12,4),(4,10),(20,10),(7,19),(17,19)]: oval(x,y,9,9,cream)
        oval(11,11,10,10,sun)
    elif name=="seedling":
        rect(10,17,12,10,soil)
        rect(9,16,14,3,wood)
        line([(16,17),(16,8)],moss)
        oval(4,8,13,6,moss)
        oval(16,5,11,7,sage)
    elif name=="bean":
        oval(6,4,20,24,soil)
        oval(7,4,17,21,wood)
        line([(20,5),(14,12),(17,18),(12,25)],ink,3)
    elif name=="basket":
        poly([(4,12),(28,12),(24,26),(8,26)],wood)
        for x in range(6,25,5):
            oval(x,7+x%3,5,6,red)
            line([(x,14),(x+(16-x)//3,24)],sun)
        rect(4,13,24,3,soil)
    elif name=="sorter":
        rect(4,9,24,16,wood)
        for x in (6,14,22):
            rect(x,11,5,12,soil)
            for y in (12,18): oval(x,y,5,5,[sage,sun,red][x//8])
    elif name=="sack":
        oval(6,10,20,18,sun)
        poly([(10,5),(21,5),(17,14),(14,14)],wood)
        rect(11,10,10,3,soil)
        oval(12,16,8,10,soil)
        line([(17,17),(15,24)],cream,1)
    elif name=="trier":
        line([(6,25),(25,6)],teal,5)
        line([(5,26),(12,19)],wood,7)
        oval(17,4,10,11,teal)
        oval(19,5,7,7,soil)
    elif name=="grinder":
        rect(7,15,18,12,wood)
        rect(9,17,14,8,soil)
        rect(15,20,3,3,sun)
        oval(7,9,18,7,teal)
        line([(16,11),(16,6),(25,6)],sun)
        rect(23,3,5,6,red)
    elif name=="filter":
        poly([(4,7),(28,7),(18,23),(14,23)],cream)
        oval(4,5,24,7,wood)
        oval(7,6,18,4,soil)
        oval(14,25,4,4,soil)
    elif name=="pot":
        line([(21,11),(27,11),(27,20),(21,21)],sun,3)
        poly([(5,7),(22,7),(20,16),(23,27),(6,27),(9,16)],teal)
        rect(8,15,13,3,sun)
        rect(11,4,6,4,ink)
        rect(10,19,3,6,moss)
    elif name=="cup":
        oval(3,22,25,5,wood)
        oval(18,9,12,12,soil)
        oval(19,10,10,10,cream)
        oval(21,12,6,6,ink)
        oval(4,8,19,17,soil)
        oval(5,9,17,15,cream)
        oval(5,7,17,7,soil)
        oval(9,8,9,3,sun)
    elif name=="press":
        rect(6,9,15,17,teal)
        rect(8,15,11,9,soil)
        line([(21,12),(26,12),(26,22),(21,22)],wood,3)
        rect(12,5,3,13,cream)
        rect(10,3,7,4,wood)
        rect(6,9,15,3,sun)
    elif name=="pack":
        rect(8,5,16,22,red)
        rect(7,4,18,4,berry)
        rect(10,11,12,11,cream)
        oval(13,12,6,9,soil)
        rect(7,25,18,3,berry)
    else:
        rect(5,11,22,16,teal)
        rect(8,14,16,8,cream)
        line([(16,18),(20,15)],red)
        rect(4,7,24,4,wood)
        rect(9,4,14,4,sun)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["roastday."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["coffee","roasting","farm",name],
        theme=["coffee","farm"], file=f"portable/roastday/{name}.png",
        preview=f"portable/roastday/{name}.png", version="0.1.0", style="pixel-art",
        source="source/roastday.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




turn=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    spin(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'drum.png').tobytes()
    unique.add(cell.tobytes())
    turn.paste(cell,(32*frame,0))
assert len(unique)==8
turn.save(out/"turn.png")
records["roastday.drum"]["animations"]={"spin":dict(file="portable/roastday/turn.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"roastday.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Coffee Season Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"roastday-v0.1.0-contact-sheet.png")

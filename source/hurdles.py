"""Draw sixteen hurdles sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/hurdles")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["sapling","stool","hazel","nuts","catkin","fern","hook","brake","hurdle","gate","stile","bundle","hedger","basket","maul","bank"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,navy,brass,plank,sun,foam,lake,apple,cream,signal="#241c31","#454359","#bc6740","#713438","#ffc14f","#acdecc","#336355","#98b94d","#fff2ba","#d34b35"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def sap(f):
        s=[0,1,3,4,2,-1,-3,-2][f]
        oval(7,24,18,5,plank)
        line([(15,26),(15,18),(15+s,9)],brass,3)
        for x,y,k,c in [(15+s,11,1,apple),(15+s,10,-1,lake),(15,18,1,lake),(15,19,-1,apple)]:
            poly([(x,y),(x+4*k,y-5),(x+10*k,y-6),(x+7*k,y),(x+2*k,y+1)],c)
            line([(x,y),(x+5*k,y-3)],sun,1)
        rect(11,23,3,3,brass)
        rect(18,22,3,4,brass)
    if name=="sapling":
        sap(0)
    elif name=="stool":
        oval(4,15,24,12,plank)
        for x,y in ((5,12),(16,7),(21,14),(12,17)):
            rect(x,y,7,7,brass)
            oval(x,y-3,7,6,cream)
            rect(x+2,y-1,3,2,sun)
    elif name=="hazel":
        line([(15,27),(15,18),(9,11)],brass,4)
        line([(15,20),(24,11)],brass,3)
        oval(4,6,13,13,lake)
        oval(15,5,13,13,apple)
        oval(10,3,11,10,apple)
        for x in (8,18,22):
            rect(x,14,3,4,sun)
    elif name=="nuts":
        for x,y in ((5,10),(15,12)):
            oval(x,y,12,14,brass)
            poly([(x,y+5),(x-1,y-5),(x+5,y-1),(x+11,y-6),(x+12,y+5)],apple)
            rect(x+3,y+6,2,4,cream)
    elif name=="catkin":
        line([(4,8),(19,8),(28,4)],plank,3)
        for x,h in ((7,13),(13,16),(20,11)):
            rect(x,8,3,h,brass)
            for y in range(11,h+8,4):
                rect(x-1,y,5,2,plank)
    elif name=="fern":
        for k in (-1,1):
            for i in range(4):
                y=23-i*5
                poly([(16,y),(16+k*(12-i*2),y-5),(16+k*5,y+1)],lake)
        rect(15,4,2,24,plank)
    elif name=="hook":
        line([(5,26),(18,12)],plank,5)
        poly([(14,14),(19,5),(26,4),(28,12),(24,9),(22,14),(18,17)],navy)
        line([(17,16),(22,11)],brass)
    elif name=="brake":
        for x in range(5,28,5):
            rect(x,5,2,16,plank)
        for y in (11,15,20):
            rect(4,y,24,3,brass)
        for x in (7,22):
            rect(x,22,3,6,navy)
    elif name=="hurdle":
        for x in (5,15,25):
            rect(x,5,3,23,brass)
        for j in range(5):
            rect(4,8+j*3,25,2,sun)
            for x in ((5,25) if j%2 else (15,)):
                rect(x,8+j*3,3,2,plank)
    elif name=="gate":
        for x in range(5,28,5):
            rect(x,6,3,21,brass)
        for y in (9,21):
            rect(4,y,24,3,plank)
        line([(6,21),(24,10)],sun,3)
        rect(21,13,7,3,navy)
    elif name=="stile":
        for x in (7,22):
            rect(x,4,3,23,brass)
        for j in range(3):
            rect(4+j*2,22-j*5,24-j*4,3,plank)
        rect(13,24,5,4,cream)
    elif name=="bundle":
        for x in range(5,16,3):
            line([(x,27),(x+11,5)],brass,2)
        for y in (10,19):
            line([(16-y//2,y),(26-y//2,y+3)],lake,4)
    elif name=="hedger":
        for x in (10,18):
            rect(x,21,5,7,plank)
        rect(9,11,14,12,lake)
        rect(11,6,10,8,brass)
        rect(18,9,2,2,ink)
        rect(10,4,12,4,apple)
        rect(7,7,18,2,lake)
        line([(5,6),(5,27)],brass,3)
        rect(4,14,6,4,plank)
        rect(23,13,4,8,plank)
    elif name=="basket":
        line([(7,18),(10,7),(21,7),(24,18)],plank,3)
        poly([(4,14),(28,14),(25,27),(7,27)],brass)
        for y in range(16,27,4):
            rect(7,y,18,2,plank)
    elif name=="maul":
        line([(6,26),(21,10)],brass,5)
        poly([(12,8),(18,3),(29,15),(23,21)],plank)
        line([(17,5),(27,16)],brass,3)
    elif name=="bank":
        poly([(3,24),(7,13),(25,13),(29,24)],plank)
        rect(6,11,20,5,lake)
        for x in (7,14,21):
            oval(x,17,6,6,brass)
            line([(x+2,12),(x,7)],lake)
            line([(x+2,13),(x+5,8)],lake)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["hurdles."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["hazel","woodland","coppice",name],
        theme=["woodland","rural"], file=f"portable/hurdles/{name}.png",
        preview=f"portable/hurdles/{name}.png", version="0.1.0", style="pixel-art",
        source="source/hurdles.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




sway=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    sap(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    assert cell.crop((7,22,25,28)).tobytes()==Image.open(out/"sapling.png").crop((7,22,25,28)).tobytes()
    unique.add(cell.tobytes())
    sway.paste(cell,(32*frame,0))
assert len(unique)==8
sway.save(out/"sway.png")
records["hurdles.sapling"]["animations"]={"sap":dict(file="portable/hurdles/sway.png",region=[0,0,256,32],frames=8,fps=4,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"hurdles.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Coppice Craft Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"hurdles-v0.1.0-contact-sheet.png")

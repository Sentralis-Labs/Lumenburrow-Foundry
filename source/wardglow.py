"""Draw sixteen wardglow sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/wardglow")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["lantern","roller","crutch","poultice","flask","mortar","leech","broth","wrap","bell","needle","tally","splint","clove","ointment","lens"]):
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
    def sway(f):
        x=16+[0,4,6,4,0,-4,-6,-4][f]
        y=13-[0,1,2,1,0,1,2,1][f]
        rect(14,3,5,3,soil)
        line([(16,5),(x,y-3)],wood)
        rect(x-6,y,13,14,ink)
        rect(x-4,y+2,9,10,sun)
        oval(x-3+(f//4),y+4-[0,1,0,2,1,2,0,1][f],5,7,cream)
        for a in (-3,3): rect(x+a,y,1,13,wood)
        rect(x-7,y+13,15,2,soil)
        rect(x-7,y-1,15,3,teal)
        rect(x-4,y-3,9,2,moss)
    if name=="lantern": sway(0)
    elif name=="roller":
        rect(6,9,16,13,wood)
        rect(6,8,14,11,cream)
        oval(14,8,13,14,soil)
        oval(15,9,11,11,cream)
        oval(18,12,5,5,wood)
        rect(5,20,16,5,cream)
        rect(8,20,3,5,red)
    elif name=="crutch":
        for x in (10,21): line([(x,7),(16,19),(16,27)],wood,3)
        rect(6,4,20,4,soil)
        rect(12,12,9,2,sun)
        rect(14,25,5,3,teal)
    elif name=="poultice":
        oval(5,12,22,16,wood)
        oval(6,11,19,14,cream)
        for x in (10,15,20): line([(16,15),(x,5)],sage,4)
        rect(11,12,11,3,red)
    elif name=="flask":
        oval(7,10,18,18,teal)
        rect(12,6,8,8,moss)
        rect(13,4,6,4,wood)
        oval(9,14,12,11,sage)
        rect(11,15,3,5,cream)
    elif name=="mortar":
        line([(16,16),(24,5)],soil,5)
        oval(6,10,20,15,teal)
        rect(4,10,24,4,sage)
        rect(9,23,14,4,moss)
        rect(10,14,3,5,moss)
    elif name=="leech":
        line([(6,9),(8,19),(15,25),(23,20),(24,13),(19,10),(16,14)],ink,6)
        line([(6,8),(9,18),(15,23),(22,19),(23,14),(19,10)],plum,2)
        rect(4,6,6,3,red)
    elif name=="broth":
        oval(4,10,24,16,teal)
        oval(4,9,24,11,cream)
        oval(6,11,20,8,sun)
        for x,y in [(10,14),(16,12),(19,15)]: rect(x,y,3,2,moss)
        line([(16,16),(26,5)],wood,3)
    elif name=="wrap":
        for i in range(3):
            y=20-i*7
            rect(5+i,y,21,6,(teal,wood,moss)[i])
            rect(6+i,y,18,4,cream)
            rect(17,y,3,5,red)
    elif name=="bell":
        oval(13,21,6,7,wood)
        rect(14,4,4,7,soil)
        oval(8,8,16,17,wood)
        oval(9,8,13,15,sun)
        rect(5,20,22,4,sun)
        rect(11,12,2,6,cream)
    elif name=="needle":
        line([(22,9),(12,5),(6,12),(12,20),(6,27)],red)
        line([(6,26),(25,5)],teal,3)
        line([(9,24),(25,5)],sage,1)
        oval(19,4,8,8,teal)
        oval(21,6,4,4,cream)
    elif name=="tally":
        rect(8,4,16,24,soil)
        rect(9,5,13,21,cream)
        for i in range(4): rect(11,10+4*i,8-i,2,wood)
        rect(12,3,8,5,teal)
    elif name=="splint":
        for x in (9,18):
            rect(x,4,6,24,soil)
            rect(x,4,4,22,wood)
        for y in (8,20): rect(7,y,19,4,cream)
        line([(9,10),(22,22)],cream)
    elif name=="clove":
        for x in (10,16,22): line([(16,15),(x,5)],moss,3)
        for x in (6,16,11):
            oval(x,11,10,16,wood)
            oval(x,11,9,14,cream)
        rect(12,26,9,2,soil)
    elif name=="ointment":
        rect(6,12,20,14,teal)
        rect(8,13,16,10,moss)
        rect(7,7,18,5,wood)
        rect(6,6,20,3,sun)
        oval(11,15,10,7,cream)
        rect(15,16,2,5,sage)
    else:
        line([(8,21),(17,12),(22,17),(15,25)],wood,7)
        oval(6,4,15,14,soil)
        oval(8,6,11,10,sun)
        oval(10,7,7,7,teal)
        rect(5,21,13,5,cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["wardglow."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["infirmary","ward","linen",name],
        theme=["village","medieval"], file=f"portable/wardglow/{name}.png",
        preview=f"portable/wardglow/{name}.png", version="0.1.0", style="pixel-art",
        source="source/wardglow.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




swing=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    sway(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'lantern.png').tobytes()
    unique.add(cell.tobytes())
    swing.paste(cell,(32*frame,0))
assert len(unique)==8
swing.save(out/"swing.png")
records["wardglow.lantern"]["animations"]={"sway":dict(file="portable/wardglow/swing.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"wardglow.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Infirmary Inventory Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"wardglow-v0.1.0-contact-sheet.png")

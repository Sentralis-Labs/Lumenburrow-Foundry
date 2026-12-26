"""Draw sixteen curbflip sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/curbflip")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["pan","taco","burger","cone","pretzel","popcorn","soda","van","cart","bike","cook","seller","bun","spatula","tray","menu"]):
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
    cocoa,melon,aqua,bun="#512637","#f2526e","#32baba","#e39447"
    def toss(f):
        y=[17,12,7,4,3,5,9,14][f]
        w=[13,11,7,3,7,13,11,9][f]
        oval(14-w//2,y,w,5,bun)
        rect(15-w//2,y+1,max(1,w-3),2,sun)
        rect(4,21,18,5,teal)
        line([(19,23),(28,19)],cocoa,3)
        rect(7,26,12,2,ink)
    if name=="pan": toss(0)
    elif name=="taco":
        oval(5,7,22,19,sage)
        for x in (8,14,20): oval(x,6,5,6,red)
        oval(4,10,24,18,sun)
        rect(4,20,24,8,bun)
    elif name=="burger":
        oval(5,6,22,11,bun)
        rect(4,14,24,4,sage)
        rect(6,18,20,5,cocoa)
        rect(5,23,22,4,bun)
        for x in (9,15,21): rect(x,10,2,2,cream)
    elif name=="cone":
        poly([(8,14),(24,14),(16,29)],bun)
        oval(7,4,18,15,melon)
        oval(11,6,6,4,pink)
    elif name=="pretzel":
        for x in (3,14):
            oval(x,6,15,16,bun)
            oval(x+4,10,7,8,(0,0,0,0))
        line([(6,19),(16,26),(26,19)],wood,4)
    elif name=="popcorn":
        for i in range(5): oval(4+i*4,4+i%2*3,7,9,sun)
        rect(6,11,20,17,red)
        for x in (9,15,21): rect(x,12,3,15,cream)
    elif name=="soda":
        line([(16,13),(19,5),(24,5)],teal,3)
        poly([(7,11),(25,11),(22,28),(10,28)],red)
        rect(6,10,20,4,aqua)
        oval(13,16,7,7,sun)
    elif name=="van":
        rect(3,13,25,11,melon)
        rect(11,6,17,14,melon)
        rect(13,10,13,7,teal)
        for x in (6,20): oval(x,21,7,7,ink)
    elif name=="cart":
        for x in (7,22): rect(x,8,3,13,wood)
        rect(5,16,22,9,aqua)
        for i in range(6): rect(4+i*4,6,4,5,red if i%2 else cream)
        for x in (7,21): oval(x,22,6,6,cocoa)
    elif name=="bike":
        for x in (3,18):
            oval(x,16,11,11,ink)
            oval(x+3,19,5,5,aqua)
        rect(12,8,15,12,melon)
        line([(8,20),(6,6),(10,6)],aqua,2)
    elif name=="cook":
        oval(7,8,18,20,bun)
        for x in (11,19): rect(x,17,2,3,ink)
        for x in (4,10,17): oval(x,4,11,10,cream)
        rect(7,11,18,4,cream)
    elif name=="seller":
        oval(7,9,18,18,wood)
        for x in (11,19): rect(x,16,2,3,ink)
        oval(9,4,14,10,aqua)
        rect(4,11,24,3,melon)
    elif name=="bun":
        oval(4,8,24,17,wood)
        oval(5,8,22,14,bun)
        for x in (10,16,22): line([(x,11),(x-3,16)],sun)
    elif name=="spatula":
        line([(6,26),(16,16)],wood,4)
        poly([(10,13),(19,4),(28,13),(19,22)],teal)
        for x in (17,21): line([(x+1,x-8),(x-3,x-4)],aqua)
    elif name=="tray":
        rect(3,20,26,4,teal)
        oval(6,10,20,12,aqua)
        rect(14,6,4,5,teal)
        rect(4,19,24,3,teal)
    else:
        rect(7,5,18,23,wood)
        rect(9,7,14,18,teal)
        for y in (10,15,20): rect(11,y,9,2,cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["curbflip."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["food","festival","vendor",name],
        theme=["food","festival"], file=f"portable/curbflip/{name}.png",
        preview=f"portable/curbflip/{name}.png", version="0.1.0", style="pixel-art",
        source="source/curbflip.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flipping=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    toss(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'pan.png').tobytes()
    unique.add(cell.tobytes())
    flipping.paste(cell,(32*frame,0))
assert len(unique)==8
flipping.save(out/"flipping.png")
records["curbflip.pan"]["animations"]={"toss":dict(file="portable/curbflip/flipping.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"curbflip.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Street Food Festival Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"curbflip-v0.1.0-contact-sheet.png")

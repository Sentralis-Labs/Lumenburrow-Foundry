"""Draw sixteen willripple sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/willripple")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["frog","toad","newt","salamander","spawn","tadpoles","skater","snail","willow","pollard","snag","rush","lily","crowfoot","roots","stones"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    bark,wood,reed,fern,moss,lime,lake,aqua,navy,mud,dusk,amber="#693b32","#b7653b","#cba34e","#6c9d38","#356537","#b6d342","#126566","#4ec4aa","#192744","#896150","#5c4b63","#ff8134"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def dot(x,y,r,c):oval(x-r,y-r,2*r+1,2*r+1,c)
    def eye(x,y):
        dot(x,y,3,gold)
        dot(x,y,2,navy)
        rect(x-1,y-1,1,1,light)
    if name=="frog":
        oval(6,15,20,11,fern)
        oval(10,17,12,8,lime)
        oval(7,10,18,11,fern)
        for x in (10,21):
            eye(x,11)
            rect(x,20,2,7,moss)
            rect(x-2,25,6,2,amber)
        rect(13,17,6,1,moss)
    elif name=="toad":
        oval(3,13,26,14,bark)
        oval(5,9,22,15,mud)
        oval(10,17,12,8,reed)
        for x in (8,23):eye(x,12)
        for x,y in [(12,10),(18,13),(15,8),(6,20),(23,19)]:dot(x,y,1,bark)
        rect(11,18,10,1,bark)
    elif name=="newt":
        line([(9,18),(18,17),(25,11),(22,6)],lake,5)
        for x in (11,19):line([(x-2,12),(x,18),(x+2,23)],lake,3)
        for x in (11,15,19):poly([(x-2,16),(x,10),(x+2,16)],amber)
        dot(8,18,5,aqua)
        eye(7,16)
    elif name=="salamander":
        line([(16,10),(15,20),(20,25),(26,23)],aqua,7)
        oval(9,4,14,11,aqua)
        for y in (13,19):line([(8,y-2),(16,y),(22,y+3)],aqua,5)
        line([(16,10),(15,20),(20,25),(26,23)],navy,5)
        for y in (13,19):
            line([(8,y-2),(16,y),(22,y+3)],navy,3)
        oval(10,5,12,9,navy)
        for x,y in [(12,8),(18,8),(16,12),(14,16),(16,19),(20,24)]:dot(x,y,1,gold)
    elif name=="spawn":
        for x,y in [(7,20),(13,15),(18,17),(23,12),(24,20),(15,23)]:
            dot(x,y,4,aqua)
            dot(x,y,2,lake)
            rect(x-2,y-3,2,1,light)
    elif name=="tadpoles":
        for x,y in [(8,20),(15,14),(21,23)]:
            line([(x,y),(x+5,y-6),(x+3,y-10)],lake)
            dot(x,y,3,navy)
            rect(x-2,y-1,1,1,light)
    elif name=="skater":
        for y in [13,19]:
            line([(4,y+5),(9,y),(21,y),(27,y-4)],bark)
        line([(12,24),(19,8)],navy,3)
        dot(20,7,3,bark)
        rect(16,11,2,3,amber)
    elif name=="snail":
        line([(21,24),(25,12)],lake,3)
        dot(25,12,2,aqua)
        oval(5,22,21,6,lake)
        dot(13,17,8,wood)
        line([(10,22),(8,16),(13,12),(17,16),(14,19),(12,17)],bark)
    elif name=="willow":
        line([(15,26),(13,14),(20,9)],bark,5)
        oval(5,4,22,11,fern)
        for j in range(6):
            x=6+j*4
            line([(x,10),(x-1,15+3*(j%3))],moss if j%2 else lime,3)
        oval(9,4,13,5,lime)
    elif name=="pollard":
        poly([(9,27),(13,15),(8,10),(23,10),(19,15),(22,27)],bark)
        oval(8,9,16,6,wood)
        for x in [7,14,23]:
            line([(15,13),(x,6)],bark)
            dot(x,6,3,fern)
    elif name=="snag":
        line([(18,19),(12,8),(17,5)],bark,4)
        line([(12,9),(7,11)],wood)
        rect(5,16,21,10,bark)
        oval(19,16,10,10,wood)
        dot(23,20,2,reed)
        oval(6,14,13,5,moss)
    elif name=="rush":
        for x,y in [(7,10),(16,4),(23,9)]:
            line([(16,27),(x,y+4)],fern)
            rect(x-1,y,4,8,wood)
            rect(x,y,2,2,reed)
        line([(11,27),(5,19)],moss,3)
    elif name=="lily":
        oval(3,16,26,11,moss)
        oval(4,15,22,9,fern)
        for x,y in [(10,14),(16,11),(21,14),(16,17)]:dot(x,y,4,"#f09ca1")
        dot(16,14,3,gold)
    elif name=="crowfoot":
        for x,y in [(9,15),(21,11),(18,21)]:
            dot(x,y,6,moss)
            for a,b in [(0,3),(3,0),(0,-3),(-3,0)]:dot(x+a,y+b,2,light)
            dot(x,y,2,gold)
    elif name=="roots":
        for j in range(5):
            x=5+j*5
            line([(15,13),(x,17+j%2*4),(x-2,25)],wood,3)
        oval(9,10,14,9,bark)
        oval(9,9,13,6,fern)
    else:
        oval(3,20,26,8,lake)
        oval(7,22,16,3,aqua)
        for x,y in [(9,17),(21,19),(15,12)]:
            oval(x-5,y-4,11,9,dusk)
            rect(x-3,y-3,5,2,mud)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["willripple."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["wetland","wildlife","foliage",name],
        theme=["nature","wetland"], file=f"portable/willripple/{name}.png",
        preview=f"portable/willripple/{name}.png", version="0.1.0", style="pixel-art",
        source="source/willripple.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"willripple.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Willripple   /   Still water     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"willripple-v0.1.0-contact-sheet.png")

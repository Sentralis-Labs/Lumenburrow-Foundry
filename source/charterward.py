"""Draw sixteen charterward sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/charterward")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["council","watch","school","infirmary","archives","bellhouse","courier","bank","firehall","theatre","baths","waterworks","orphanage","observatory","tollgate","kiln"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    wood,dark,roof,red,gold,white,lime,blue,sky,shadow="#844439","#402439","#ac3735","#e86036","#ffca50","#fff4ca","#edca91","#1c6371","#49b39d","#b67c58"
    def post(x,y,w,h):
        rect(x,y,w,h,lime)
        rect(x+w-3,y,3,h,shadow)
        rect(x,y,1,h,wood)
        rect(x,y+h-2,w,2,wood)
        for k in range(x+2,x+w-2,4):
            rect(k,y+2,2,3,dark)
            rect(k,y+2,1,2,gold)
    def cap(x,y,w,h,c=roof):
        poly([(x-1,y),(x+2,y-h),(x+w-3,y-h),(x+w,y)],c)
        rect(x-1,y,w+2,1,wood)
        rect(x+2,y-h,w-4,1,red if c==roof else sky)
    def door(x,y=26):
        oval(x-2,y-5,5,5,dark)
        rect(x-2,y-3,5,4,dark)
        rect(x-1,y-3,3,4,wood)
        rect(x,y-2,1,1,gold)
    def flag(x,y):
        rect(x,y,1,6,wood)
        poly([(x+1,y),(x+6,y+1),(x+1,y+3)],red)
    def spire(x,y,h):
        poly([(x-5,y),(x,y-h),(x+5,y)],blue)
        poly([(x-5,y),(x,y-h),(x-1,y)],sky)
        rect(x-5,y,11,1,wood)
        rect(x,y-h,1,2,gold)
    if name=="council":
        post(5,15,22,12);cap(5,15,22,5)
        post(12,10,8,17);cap(12,10,8,4,blue)
        flag(15,3);door(16)
        oval(13,11,6,6,white);rect(16,12,1,3,dark);rect(16,14,2,1,dark)
    elif name=="watch":
        post(10,11,12,16);post(7,9,18,6)
        cap(7,9,18,5,blue)
        for x in (9,20):rect(x,15,2,3,wood)
        rect(13,18,6,1,wood);door(16)
    elif name=="school":
        post(4,17,24,10);cap(4,17,24,6)
        rect(7,6,2,6,wood);rect(13,6,2,6,wood)
        oval(9,6,4,5,gold);cap(7,6,8,3)
        door(11);rect(19,19,7,5,blue);rect(20,20,4,1,white)
    elif name=="infirmary":
        post(4,19,24,8);cap(4,19,24,4,blue)
        post(11,10,10,17);cap(11,10,10,5,blue)
        rect(12,11,8,8,white)
        poly([(13,13),(16,15),(18,12),(18,15),(16,17),(13,15)],sky);door(16)
    elif name=="archives":
        post(5,13,22,14)
        for x in (5,11,18,25):rect(x,13,2,13,white)
        rect(4,24,24,3,shadow);rect(3,26,26,1,wood)
        poly([(3,12),(16,5),(28,12)],roof)
        poly([(7,11),(16,7),(24,11)],gold)
        rect(14,16,4,8,wood)
    elif name=="bellhouse":
        post(10,16,12,11);door(16)
        for x in (10,20):rect(x,10,2,7,wood)
        rect(12,10,8,7,dark);oval(13,10,6,6,gold);rect(12,15,8,1,gold)
        spire(16,10,7);rect(8,17,16,2,roof)
    elif name=="courier":
        post(4,16,18,11);cap(4,16,18,4)
        post(16,10,10,17);cap(16,10,10,5)
        rect(17,12,8,6,white)
        draw.line([(17,12),(21,15),(24,12)],wood)
        door(10);rect(24,21,4,6,blue);rect(24,22,4,1,gold)
    elif name=="bank":
        post(6,14,20,13);oval(8,5,16,14,blue)
        rect(4,13,24,3,gold)
        rect(9,16,14,10,shadow)
        oval(11,16,10,10,dark);oval(13,18,6,6,gold)
        rect(15,19,2,4,wood);rect(14,20,4,2,wood)
    elif name=="firehall":
        post(5,16,23,11);cap(5,16,23,4)
        post(5,8,8,19);cap(5,8,8,4)
        rect(15,18,11,9,roof)
        for y in (19,22,25):rect(15,y,11,1,red)
        for x in (7,10):rect(x,14,1,13,dark)
        for y in range(15,27,3):rect(7,y,4,1,dark)
    elif name=="theatre":
        post(4,15,24,12);cap(4,15,24,5,blue)
        oval(11,5,10,9,gold);rect(13,8,2,2,dark);rect(17,8,2,2,dark)
        draw.line([(14,11),(16,12),(18,11)],wood)
        rect(7,17,18,10,dark)
        for x in (7,20):rect(x,17,5,10,roof)
        rect(7,17,18,3,red);rect(6,26,20,1,gold)
    elif name=="baths":
        for x in (7,17):
            draw.line([(x,12),(x+2,8),(x,6),(x+2,4)],white,width=2)
        oval(12,9,15,15,sky)
        post(5,18,22,9);cap(5,18,22,3,blue);door(20)
        oval(3,21,12,6,blue);oval(3,20,12,4,sky);rect(5,21,6,1,white)
    elif name=="waterworks":
        for x in (8,21):rect(x,14,3,13,wood)
        draw.line([(9,25),(22,16)],wood,width=2)
        draw.line([(9,16),(22,25)],wood,width=2)
        rect(7,9,18,8,shadow);cap(7,9,18,6,blue)
        for y in (11,15):rect(7,y,18,1,dark)
        rect(23,14,4,9,blue);rect(25,23,2,4,sky);rect(6,26,19,1,wood)
    elif name=="orphanage":
        post(6,14,20,13);cap(6,14,20,6)
        post(4,19,11,8);cap(4,19,11,4,blue)
        flag(10,3);door(21)
        rect(8,10,5,3,white)
    elif name=="observatory":
        post(8,16,16,11);oval(7,8,18,16,blue)
        draw.line([(16,13),(25,5)],gold,width=4)
        draw.line([(22,3),(27,8)],wood,width=3)
        rect(6,17,20,2,sky);door(16)
    elif name=="tollgate":
        for x in (4,21):
            post(x,13,7,14);cap(x,13,7,5)
        rect(10,13,12,4,wood);flag(15,7)
        rect(9,22,13,2,red)
        for x in (10,14,18):rect(x,22,2,2,white)
    else:
        post(5,19,22,8);cap(5,19,22,5)
        rect(8,9,7,8,shadow);rect(18,6,6,10,wood)
        for x,y in ((7,8),(17,5)):rect(x,y,9,2,roof)
        oval(12,18,9,9,dark);oval(14,20,5,7,red);rect(15,24,3,3,gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["charterward."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["village","civic","building",name],
        theme=["medieval","fantasy"], file=f"portable/charterward/{name}.png",
        preview=f"portable/charterward/{name}.png", version="0.1.0", style="pixel-art",
        source="source/charterward.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"charterward.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Charterward   /   Civic buildings     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"charterward-v0.1.0-contact-sheet.png")

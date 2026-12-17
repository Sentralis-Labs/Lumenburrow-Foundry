"""Draw sixteen glimclick sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/glimclick")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["widow","rattle","bombardier","whip","fanwing","miner","torchfly","coil","mantis","bell","stag","grub","cricket","geode","lace","thread"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    from math import sin,cos
    ink,purple,violet,lilac,pearl,teal,mint,lime,gold,rose,red="#232039","#443366","#785296","#cda0ee","#ffefd1","#207484","#62ebd7","#daef78","#ffa749","#fa6c86","#ac3657"
    def d(x,y,r,c):
        oval(x-r,y-r,2*r+1,2*r+1,c)
    def ln(p,c,w=2):
        draw.line(p,c,width=w)
    def eye(x,y):
        d(x,y,2,purple);rect(x,y-1,2,2,pearl)
    def legs(x,y,n,span,c):
        for i in range(n):
            for s in [-1,1]:
                ln([(x+s*3,y+i*2),(x+s*(span-2),y-4+4*i),(x+s*span,y+2+4*i)],c)
    if name=="widow":
        legs(16,11,4,12,lilac)
        d(16,11,7,purple);d(16,19,5,violet)
        poly([(13,7),(19,7),(14,14),(18,14)],rose)
        for x in (14,18):
            d(x,19,1,gold);rect(x,23,1,4,pearl)
    elif name=="rattle":
        for i in range(8):
            x=5+i*3
            y=17+int(4*sin(i))
            ln([(x,y),(x-1,y+6)],lilac)
            d(x,y,3,teal);rect(x,y-2,2,1,mint)
        ln([(24,17),(24,10),(28,6)],lime,1)
        d(24,18,4,lime);eye(26,17)
    elif name=="bombardier":
        legs(16,13,3,10,gold)
        oval(8,10,16,17,red);oval(10,9,12,15,rose)
        rect(15,9,2,16,purple)
        for s in [-1,1]:
            d(16+s*4,16,2,gold)
            ln([(16+s*2,9),(16+s*6,4)],gold)
        oval(11,6,10,6,purple)
    elif name=="whip":
        ln([(19,22),(10,22),(5,16),(7,8),(14,5),(18,8)],rose,4)
        poly([(14,8),(19,6),(20,13)],gold)
        for x in (11,16,21):
            ln([(x,21),(x-3,26)],lilac)
        oval(9,17,15,7,violet);eye(21,19)
        ln([(21,22),(27,18)],rose,3)
        poly([(23,18),(25,12),(26,16),(29,14),(28,19)],gold)
    elif name=="fanwing":
        for s in [-1,1]:
            poly([(16,18),(16+12*s,6),(16+10*s,17),(16+5*s,20),(16+7*s,27),(16,21)],lilac)
            d(16+7*s,14,3,violet);d(16+7*s,14,1,lime)
            ln([(16,13),(16+4*s,5)],mint)
        oval(14,11,5,13,teal);d(16,12,3,mint)
    elif name=="miner":
        oval(4,12,17,11,teal)
        for x in (8,12,16):
            ln([(x,13),(x-2,18),(x,24)],mint)
        d(20,15,5,gold);eye(22,14)
        poly([(18,19),(24,17),(29,23),(24,22),(25,26),(18,24)],rose)
    elif name=="torchfly":
        oval(5,17,14,9,gold);d(9,21,3,lime)
        ln([(16,24),(22,26)],lilac)
        oval(13,14,11,9,purple);d(23,15,4,violet);eye(24,14)
        poly([(18,18),(4,10),(6,7),(13,9)],mint)
        poly([(18,18),(11,4),(16,5),(19,11)],lilac)
    elif name=="coil":
        for i in range(16):
            a=i*.59
            r=2+i*.61
            x,y=round(16+r*cos(a)),round(16+r*sin(a))
            d(x,y,3,violet);d(x,y,2,lilac if i%2 else rose)
        eye(6,21);ln([(6,23),(11,27)],gold)
    elif name=="mantis":
        ln([(9,23),(16,17),(19,9)],mint,5)
        ln([(10,21),(5,18),(4,27)],lime)
        ln([(14,18),(18,26),(22,27)],teal)
        poly([(13,6),(25,6),(18,13)],lime)
        eye(22,7)
        ln([(17,15),(24,20),(27,11)],mint,3)
        poly([(27,10),(25,17),(22,11)],pearl)
    elif name=="bell":
        for i in range(5):
            x=8+i*4
            ln([(x,16),(x-2,20+i%2),(x+1,26-i%3)],mint)
        oval(6,6,20,14,violet);rect(5,15,22,4,lilac)
        oval(12,11,8,10,teal);eye(16,16)
        rect(10,9,5,2,pearl)
    elif name=="stag":
        legs(16,15,3,10,lilac)
        for s in [-1,1]:
            ln([(16+s*3,14),(16+s*8,9),(16+s*6,4),(16+s*3,6)],gold,3)
            d(16+s*5,10,2,pearl)
        oval(9,11,15,16,purple);oval(11,16,11,9,teal)
        rect(16,17,1,8,mint)
        for x in (12,20): d(x,13,1,rose)
    elif name=="grub":
        for x in range(6,22,4):
            y=16+abs(14-x)//2
            d(x,y,4,lime);d(x,y-1,2,pearl)
            ln([(x,y+3),(x-1,y+6)],gold)
        d(24,20,5,rose);eye(26,19)
        ln([(22,16),(22,10),(25,9)],gold)
    elif name=="cricket":
        oval(6,16,16,7,violet)
        ln([(16,20),(10,10),(5,26),(10,26)],rose,3)
        ln([(19,20),(23,26),(27,26)],lilac)
        ln([(22,13),(16,5),(6,5)],mint,1)
        d(22,15,5,teal);eye(24,14)
    elif name=="geode":
        legs(16,17,2,12,rose)
        for x,h in [(9,9),(15,4),(21,7)]:
            poly([(x-3,18),(x,h),(x+3,h+4),(x+3,18)],mint)
            ln([(x,h+2),(x,14)],pearl)
        oval(6,14,21,10,purple);oval(9,15,14,6,violet)
        for x in (12,20): d(x,19,2,lime)
        for x in (14,18): rect(x,22,2,4,gold)
    elif name=="lace":
        for x,y in [(7,15),(13,10),(21,11)]:
            oval(x-4,y-5,9,12,mint)
            ln([(x,y-3),(x+1,y+4)],teal)
        ln([(5,24),(11,19),(22,17)],gold,4)
        d(24,16,4,rose);eye(25,15)
        ln([(17,18),(14,25),(19,26)],lilac)
    elif name=="thread":
        ln([(16,3),(16,13)],pearl,1)
        for s in [-1,1]:
            ln([(16,15),(16+s*6,9),(16+s*10,13)],gold)
            ln([(16,17),(16+s*11,20),(16+s*8,26)],mint)
            ln([(16,14),(16+s*4,6),(16+s*6,4)],mint)
        d(16,14,5,rose);d(16,20,4,red)
        eye(16,20);rect(15,11,3,2,pearl)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["glimclick."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["cavern","creature","invertebrate",name],
        theme=["fantasy","dungeon"], file=f"portable/glimclick/{name}.png",
        preview=f"portable/glimclick/{name}.png", version="0.1.0", style="pixel-art",
        source="source/glimclick.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"glimclick.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Glimclick   /   Cave invertebrates     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"glimclick-v0.1.0-contact-sheet.png")

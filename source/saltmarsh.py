"""Draw sixteen saltmarsh glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/saltmarsh")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["trout","perch","eel","pike","frog","newt","crab","shrimp","turtle","snail","clam","dragonfly","ray","jelly","starfish","seahorse"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    coral, blue, lilac, moss = "#ff7c5e","#4777bf","#bd84cb","#7ca24a"
    def eye(x,y):
        oval(x-2,y-2,5,5,ink)
        rect(x-1,y-1,2,2,light)
    def ray(points,c,w=2):
        draw.line(points,fill=c,width=w,joint="curve")
    if name=="trout":
        poly([(3,17),(10,11),(14,7),(18,12),(23,14),(28,9),(26,16),(28,22),(22,18),(14,22),(9,21)],teal)
        poly([(3,17),(11,16),(23,17),(15,20),(8,20)],sky)
        for x,y in [(11,13),(14,15),(17,13),(19,16)]:rect(x,y,2,2,coral)
        eye(8,15)
    elif name=="perch":
        poly([(4,16),(9,10),(11,6),(14,9),(16,5),(19,11),(22,15),(27,11),(27,22),(21,18),(17,23),(12,24),(6,20)],gold)
        for x in (11,15,19):
            poly([(x,10),(x+2,11),(x,19)],moss)
        poly([(11,21),(16,21),(17,26)],coral)
        eye(8,15)
    elif name=="eel":
        path=[(5,9),(15,7),(23,9),(24,14),(18,17),(10,16),(7,20),(13,25),(26,24)]
        ray(path,blue,6); ray(path,sky,2)
        oval(3,6,10,8,teal); eye(7,9)
        poly([(21,23),(28,19),(27,27)],teal)
    elif name=="pike":
        poly([(3,16),(13,12),(21,10),(23,14),(28,8),(26,16),(28,21),(21,18),(9,19),(3,18)],moss)
        ray([(5,18),(16,18),(22,16)],light)
        for x in (14,17,20):rect(x,14,2,2,gold)
        eye(11,15)
        poly([(13,18),(17,18),(18,22)],wood)
    elif name=="frog":
        oval(5,10,22,16,moss)
        for x in (10,22):
            oval(x-5,5,10,10,moss);eye(x,10)
            oval(x-6,17,11,9,teal);rect(x-6,24,11,3,moss)
        oval(10,16,12,10,sky)
        ray([(10,14),(13,16),(19,16),(22,14)],ink,1)
    elif name=="newt":
        ray([(6,10),(16,14),(23,20),(21,25),(13,25)],wood,5)
        oval(9,9,11,11,coral);oval(4,5,11,10,coral)
        for x,y,d in [(11,14,1),(15,11,-1),(16,19,1),(20,16,-1)]:
            ray([(x,y),(x-3*d,y+d*4),(x-5*d,y+d*4)],coral,3)
        eye(8,9)
        for x,y in [(13,12),(16,15),(18,18)]:rect(x,y,2,2,gold)
    elif name=="crab":
        for a in (-1,1):
            for j in range(3):
                ray([(16+6*a,17+j*2),(16+11*a,19+3*j),(16+12*a,21+3*j)],red)
            ray([(16+6*a,16),(16+10*a,11)],red,3)
            x=16+9*a
            poly([(x-4,5),(x,9),(x+3,5),(x+3,12),(x-3,12)],coral)
        oval(7,12,18,12,coral);eye(12,14);eye(20,14)
        rect(13,20,6,2,gold)
    elif name=="shrimp":
        oval(8,7,19,19,coral);oval(9,15,12,10,(0,0,0,0))
        for x in (13,17,21):ray([(x,8),(x+2,15)],red,1)
        poly([(5,13),(11,9),(15,16)],coral)
        poly([(22,20),(22,26),(13,27),(15,23)],red)
        ray([(4,4),(8,5),(12,11)],wood,1);eye(10,12)
    elif name=="turtle":
        for x,y in [(9,6),(9,20),(19,6),(19,20)]:oval(x,y,6,6,moss)
        oval(3,11,10,9,teal);eye(7,14)
        oval(9,7,19,18,moss);oval(11,9,15,14,teal)
        poly([(18,10),(24,14),(21,21),(15,21),(13,14)],gold)
        oval(15,13,7,6,moss)
    elif name=="snail":
        oval(4,19,25,7,teal)
        for x in (5,10):
            rect(x,9,2,13,sky);eye(x,10)
        oval(11,6,17,17,wood);oval(13,7,13,14,gold)
        ray([(17,18),(22,17),(22,12),(17,11),(16,14),(19,14)],coral)
    elif name=="clam":
        poly([(4,14),(9,6),(16,4),(23,6),(28,14),(22,24),(11,24)],lilac)
        for x in (7,13,19,25):ray([(16,24),(x,9)],shadow,1)
        oval(5,15,23,11,shadow);oval(11,12,11,11,light)
        rect(13,14,3,3,sky);ray([(6,21),(14,26),(21,26),(27,21)],lilac)
    elif name=="dragonfly":
        for y in (7,17):
            for x in (3,16):
                oval(x,y,13,8,sky)
                ray([(x+3,y+3),(x+9,y+4)],teal)
        rect(14,7,4,22,blue)
        for y in (15,19,23,27):rect(14,y,4,2,teal)
        eye(13,7);eye(18,7)
    elif name=="ray":
        poly([(3,6),(12,9),(16,5),(20,9),(28,6),(24,16),(16,22),(7,16)],blue)
        ray([(16,18),(20,25),(26,27)],teal,2)
        poly([(5,8),(16,15),(26,8),(16,19)],sky)
        eye(13,11);eye(19,11)
    elif name=="jelly":
        oval(5,4,22,18,blue)
        rect(4,16,24,6,(0,0,0,0))
        for j in range(4):
            x=8+5*j
            ray([(x,14),(x-2,19),(x+1,23),(x,28-j%2*4)],lilac,2)
        ray([(6,15),(9,9),(14,6),(20,7)],sky)
        for x in (9,16,23):oval(x-3,13,7,5,lilac)
    elif name=="starfish":
        poly([(16,3),(20,12),(29,13),(22,19),(24,28),(16,23),(7,28),(10,18),(3,12),(12,12)],coral)
        for x,y in [(15,9),(9,14),(21,14),(11,21),(19,21)]:
            rect(x,y,3,3,gold)
        oval(14,15,5,5,light)
    elif name=="seahorse":
        ray([(7,11),(13,7),(19,8),(22,12),(18,19),(13,22),(15,26),(22,26),(23,22),(20,22)],wood,5)
        ray([(7,11),(13,7),(19,8),(20,12),(15,18),(14,23)],gold,4)
        poly([(11,6),(12,3),(16,5),(21,3),(20,8)],coral)
        poly([(11,17),(16,12),(20,18),(14,23)],gold)
        poly([(21,13),(26,10),(25,17),(19,19)],coral)
        eye(13,9)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["saltmarsh."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["wildlife","inventory","aquatic",name],
        theme=["nature","coast"], file=f"portable/saltmarsh/{name}.png",
        preview=f"portable/saltmarsh/{name}.png", version="0.1.0", style="pixel-art",
        source="source/saltmarsh.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"saltmarsh.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Saltmarsh   /   Water life     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"saltmarsh-v0.1.0-contact-sheet.png")

"""Draw sixteen shoretin sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/shoretin")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["lobster","crab","limpets","star","chiton","anemone","wrack","pool","creel","bait","buoy","net","waders","bucket","post","collector"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    stone,rock,slate,foam,coral,peach,blue,deep,kelp,mint="#494259","#76617a","#a7878d","#ffe1a1","#eb5954","#fa9670","#3878ae","#263e69","#346960","#95c583"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def pebble(x,y):
        oval(x-4,y-3,9,7,stone)
        oval(x-3,y-3,7,5,rock)
        rect(x-2,y-2,3,2,slate)
    def shore():
        oval(3,18,26,10,deep)
        oval(5,18,22,7,teal)
        rect(6,21,7,2,sky)
        rect(21,20,4,1,sky)
    if name=="lobster":
        for s in (1,-1):
            for y in (14,17,20):line([(16,y),(16+s*7,y-1),(16+s*9,y+1)],teal)
            line([(15,14),(16+9*s,13),(16+10*s,8)],blue,3)
            oval(12+9*s,4,8,9,blue)
            rect(15+9*s,4,2,4,(0,0,0,0))
            rect(13+9*s,9,2,2,sky)
            line([(16+s,12),(16+4*s,3)],teal,1)
        poly([(16,20),(9,27),(23,27)],blue)
        for y in (20,16,12):oval(11,y-2,11,7,blue)
        for y in (17,20,23):rect(13,y,7,1,sky)
        for x in (13,18):rect(x,10,2,3,foam)
        for x in (13,18):rect(x,11,2,2,ink)
    elif name=="crab":
        for s in (-1,1):
            for i in range(3):
                line([(16,17),(16+s*(11-i*2),15+i*4),(16+s*(12-i*2),19+i*4)],wood)
            oval(12+9*s,6,8,8,coral)
            rect(15+9*s,6,2,4,(0,0,0,0))
        oval(6,12,21,11,coral)
        oval(10,17,13,6,peach)
        for x in (12,18):
            rect(x,9,3,5,coral)
            rect(x,8,3,3,foam)
            rect(x,9,2,2,ink)
    elif name=="limpets":
        poly([(3,25),(7,12),(16,9),(24,13),(29,26),(18,28)],stone)
        for x,y in [(14,12),(9,21),(21,23)]:
            oval(x-5,y-2,11,6,rock)
            poly([(x-4,y),(x-1,y-6),(x+2,y-6),(x+5,y+1)],slate)
            line([(x,y-5),(x+2,y)],foam)
    elif name=="star":
        for p,q in [((12,10),(15,4)),((22,11),(28,10)),((23,19),(26,26)),((13,23),(7,27)),((7,18),(4,12))]:
            line([(16,16),p,q],coral,3)
            rect(*p,2,2,foam)
        oval(11,11,11,11,wood)
        oval(13,13,7,7,peach)
        rect(15,15,3,3,coral)
    elif name=="chiton":
        oval(6,3,20,25,kelp)
        for i in range(8):
            w=8+2*min(i,7-i)
            x,y=16-w//2,4+3*i
            line([(x,y+1),(16,y),(x+w,y+1)],slate if i%2 else rock)
            rect(x+1,y,3,1,foam)
    elif name=="anemone":
        shore()
        rect(10,13,13,10,coral)
        for i in range(7):
            x,y=4+4*i,5+i%3*2
            line([(13+i,16),(x,y+4),(x-1,y)],peach,2)
            oval(x-2,y-1,4,4,coral)
        oval(8,13,17,6,peach)
        oval(13,14,7,3,ink)
    elif name=="wrack":
        shore()
        for x,y in [(5,10),(15,5),(26,9)]:
            line([(15,24),(x,16),(x,y)],kelp,3)
            for i in (1,6):
                oval(x-3,y+i,5,5,mint)
            oval(x-1,y-2,4,5,gold)
    elif name=="pool":
        shore()
        oval(5,10,22,13,blue)
        for x,y in [(7,12),(13,9),(21,11),(25,16),(10,23)]:pebble(x,y)
        rect(11,15,9,2,sky)
        rect(16,19,5,1,light)
    elif name=="creel":
        oval(5,6,22,20,wood)
        rect(4,15,24,12,wood)
        for x in range(6,28,4):rect(x,12,2,15,gold)
        for y in range(14,27,5):rect(4,y,24,2,foam)
        oval(10,7,12,10,deep)
        oval(13,10,6,6,ink)
    elif name=="bait":
        for x in [6,23]:rect(x,15,3,13,wood)
        rect(4,12,24,6,wood)
        rect(4,11,24,3,gold)
        oval(6,7,13,5,blue)
        poly([(16,9),(22,6),(22,12)],deep)
        rect(8,8,2,2,light)
        line([(6,24),(24,17)],slate,2)
    elif name=="buoy":
        shore()
        line([(5,21),(12,17),(15,6)],foam)
        oval(11,6,11,17,coral)
        rect(11,12,11,5,foam)
        rect(15,3,3,5,wood)
    elif name=="net":
        oval(4,4,18,19,blue)
        oval(6,6,14,15,(0,0,0,0))
        for x in (9,13,17):
            line([(x,7),(x,19)],teal,1)
            line([(7,x),(19,x)],teal,1)
        line([(19,19),(26,26)],wood,4)
    elif name=="waders":
        for x in (6,17):
            rect(x,10,8,16,kelp)
            rect(x,24,10,4,deep)
            line([(x+2,13),(x+2,5),(x+6,5),(x+6,12)],wood)
        rect(6,11,19,6,mint)
        rect(13,12,5,4,kelp)
    elif name=="bucket":
        oval(6,5,20,20,stone)
        oval(8,7,16,17,(0,0,0,0))
        poly([(5,14),(27,14),(24,27),(8,27)],blue)
        rect(4,13,24,3,sky)
        rect(10,18,3,7,deep)
        line([(11,12),(15,9),(19,11),(24,8)],coral)
    elif name=="post":
        shore()
        rect(10,5,11,20,wood)
        oval(10,3,11,5,gold)
        rect(12,10,2,10,ink)
        for y in [9,13,17]:line([(8,y),(22,y+2)],foam)
        line([(20,18),(24,16),(28,10)],gold)
    else:
        for x in (10,18):rect(x,19,5,9,kelp)
        rect(10,13,12,10,blue)
        oval(11,5,12,10,peach)
        rect(19,10,2,2,ink)
        oval(9,3,14,6,coral)
        rect(8,7,18,3,wood)
        line([(12,16),(17,20),(25,17)],gold,3)
        rect(22,19,7,7,teal)
        rect(21,18,8,2,sky)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["shoretin."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["coast","shore","tide",name],
        theme=["coastal","rural"], file=f"portable/shoretin/{name}.png",
        preview=f"portable/shoretin/{name}.png", version="0.1.0", style="pixel-art",
        source="source/shoretin.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"shoretin.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Shoretin   /   Rockpool landing     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"shoretin-v0.1.0-contact-sheet.png")

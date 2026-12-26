"""Draw sixteen ventpulse sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/ventpulse")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["vent","gate","fissure","altar","stairs","spires","sentinel","crab","wyrm","tortoise","watcher","hound","ember","key","hammer","ore"]):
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
    stone,ash,coal,heat="#63577c","#a397ae","#241e36","#ff6823"
    def burst(f):
        y=[15,12,9,5,3,6,10,14][f]
        rect(3,20,26,8,stone)
        rect(5,19,22,4,heat)
        for x in range(6,27,5): rect(x,18,2,6,coal)
        poly([(11,19),(9,y+2),(14,y+4),(17,y),(22,y+3),(20,19)],heat)
        rect(14,y+3,4,17-y,sun)
        rect(7,y,2,2,sun)
        rect(23,y+4,2,2,cream)
    if name=="vent": burst(0)
    elif name=="gate":
        rect(4,5,24,22,stone)
        rect(8,9,16,18,coal)
        rect(15,8,2,19,heat)
        poly([(16,11),(21,16),(16,21),(11,16)],sun)
    elif name=="fissure":
        rect(4,4,24,24,stone)
        line([(19,4),(12,13),(20,15),(11,27)],heat,4)
        line([(19,4),(12,13),(20,15),(11,27)],sun,1)
    elif name=="altar":
        for i in range(3): rect(4+3*i,25-4*i,24-6*i,4,stone if i!=1 else coal)
        poly([(16,3),(22,10),(16,19),(10,10)],heat)
        line([(16,5),(14,10),(16,15)],sun)
    elif name=="stairs":
        for i in range(5):
            rect(4,23-i*4,24-i*4,4,stone)
            rect(4,23-i*4,24-i*4,1,ash)
            rect(25-i*4,23-i*4,3,3,heat)
    elif name=="spires":
        rect(3,24,26,4,coal)
        for x,y in [(5,11),(13,4),(21,8)]:
            poly([(x,24),(x,5+y),(x+3,y),(x+6,y+5),(x+6,24)],stone)
            rect(x+2,y+5,2,16-y,heat)
    elif name=="sentinel":
        for x in (4,22): rect(x,10,6,15,stone)
        rect(11,4,10,9,coal)
        rect(13,7,6,2,sun)
        rect(9,13,14,14,ash)
        poly([(16,14),(21,19),(16,25),(11,19)],heat)
    elif name=="crab":
        for x in (3,21):
            rect(x,7,3,9,heat)
            rect(x+5,7,3,9,heat)
            rect(x,14,8,5,heat)
            line([(x+2,26),(x+4,21),(16,20)],ash,3)
        rect(8,14,16,9,stone)
        for x in (10,19): rect(x,16,3,3,sun)
    elif name=="wyrm":
        oval(6,8,21,19,heat)
        line([(5,26),(19,26),(19,10),(10,10)],stone,6)
        rect(5,6,15,9,stone)
        rect(10,8,3,3,sun)
        rect(4,13,6,2,red)
    elif name=="tortoise":
        for x in (7,17): rect(x,19,4,7,coal)
        oval(3,8,21,15,stone)
        rect(3,17,20,3,heat)
        rect(21,15,8,7,ash)
        rect(25,17,2,2,coal)
        for x in (8,14): rect(x,5,3,7,sun)
    elif name=="watcher":
        line([(4,4),(9,16),(16,27),(23,16),(28,4)],ash,3)
        oval(6,6,20,18,coal)
        oval(9,10,14,10,sun)
        rect(14,11,4,8,coal)
    elif name=="hound":
        poly([(5,4),(13,10),(19,10),(26,4),(24,21),(16,28),(7,21)],stone)
        for x in (9,19): rect(x,14,4,3,heat)
        rect(13,20,6,4,coal)
    elif name=="ember":
        poly([(5,21),(10,8),(13,13),(19,3),(26,18),(20,27),(10,27)],heat)
        poly([(10,23),(17,12),(21,22),(16,27)],sun)
    elif name=="key":
        line([(6,26),(20,12)],sun,4)
        line([(9,22),(14,27)],sun,3)
        oval(13,3,15,15,heat)
        oval(17,7,7,7,coal)
    elif name=="hammer":
        line([(6,27),(20,11)],heat,4)
        poly([(8,10),(15,3),(28,16),(21,23)],ash)
        line([(12,14),(19,7)],coal,3)
    else:
        poly([(4,10),(9,4),(24,6),(28,19),(19,27),(7,23)],stone)
        poly([(4,10),(15,14),(19,27),(7,23)],coal)
        line([(12,6),(19,12),(26,13)],heat,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["ventpulse."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["lava","obsidian","dungeon",name],
        theme=["lava","obsidian"], file=f"portable/ventpulse/{name}.png",
        preview=f"portable/ventpulse/{name}.png", version="0.1.0", style="pixel-art",
        source="source/ventpulse.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




pulse=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    burst(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'vent.png').tobytes()
    unique.add(cell.tobytes())
    pulse.paste(cell,(32*frame,0))
assert len(unique)==8
pulse.save(out/"pulse.png")
records["ventpulse.vent"]["animations"]={"burst":dict(file="portable/ventpulse/pulse.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"ventpulse.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Obsidian Encounter Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"ventpulse-v0.1.0-contact-sheet.png")

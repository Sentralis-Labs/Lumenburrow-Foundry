"""Draw sixteen divepanel sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/divepanel")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["sonar","survey","crab","mapper","sphere","cargo","relay","tunnel","lock","sample","claw","beacon","oxygen","mask","vent","mineral"]):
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
    navy,slate,cobalt,sea,signal,lemon,ice,purple="#131e39","#465f83","#135771","#00abae","#f46947","#ffdd5e","#94fff4","#8750ae"
    def radar(f):
        from math import cos,sin,pi
        oval(3,3,26,26,navy)
        oval(5,5,22,22,sea)
        oval(6,6,20,20,cobalt)
        oval(10,10,12,12,sea)
        oval(11,11,10,10,cobalt)
        for x,y in [(10,13),(20,20),(16,8)]:rect(x,y,2,2,lemon)
        t=f*pi/4
        line([(16,16),(16+round(10*cos(t)),16+round(10*sin(t)))],ice,2)
        rect(14,14,4,4,ice)
    def hull(c):
        oval(4,10,24,14,c)
        rect(3,14,4,6,navy)
        oval(18,12,9,9,navy)
        oval(20,14,6,5,ice)
        rect(8,24,15,2,slate)
    if name=="sonar":radar(0)
    elif name=="survey":
        oval(11,5,10,10,sea)
        hull(sun)
        for x in (8,13):oval(x,14,4,4,navy)
    elif name=="crab":
        hull(signal)
        line([(13,19),(18,25),(25,24)],navy,3)
        line([(28,20),(24,24),(28,27)],sun,2)
    elif name=="mapper":
        poly([(4,4),(27,15),(4,28),(10,16)],sea)
        oval(4,12,24,8,slate)
        oval(17,12,8,7,ice)
        for y in (5,23):rect(4,y,6,3,lemon)
    elif name=="sphere":
        oval(5,7,22,20,cobalt)
        oval(10,3,12,8,ice)
        for y in (10,21):rect(5,y,22,3,sun)
        for x in (7,13,19):oval(x,14,5,5,sea)
    elif name=="cargo":
        rect(3,17,26,6,navy)
        for x in (4,11,18):
            rect(x,8,6,9,slate if x!=11 else signal)
            rect(x+2,8,2,9,ice)
        rect(4,20,24,2,sun)
        rect(7,24,18,2,cobalt)
    elif name=="relay":
        rect(14,8,3,10,navy)
        poly([(7,5),(24,5),(17,12),(13,12)],slate)
        rect(14,3,3,5,lemon)
        hull(purple)
    elif name=="tunnel":
        rect(3,6,26,20,slate)
        rect(5,8,22,15,navy)
        for x in (6,13,20):
            oval(x,11,6,7,sun)
            oval(x+1,12,4,5,sea)
        rect(5,21,22,2,ice)
    elif name=="lock":
        rect(4,4,24,24,navy)
        rect(7,6,18,20,cobalt)
        rect(15,6,2,20,slate)
        for x in (8,13,18):rect(x,8,4,2,ice)
        oval(11,12,10,10,signal)
        oval(13,14,6,6,navy)
    elif name=="sample":
        for x in (4,13,22):
            rect(x,6,6,21,slate)
            rect(x+1,10,4,13,sea)
            rect(x+1,12,3,2,ice)
            rect(x+1,4,4,4,sun)
        rect(3,25,26,3,navy)
    elif name=="claw":
        line([(6,26),(6,10),(23,6),(23,15)],sun,4)
        for x,y in ((3,7),(19,3)):oval(x,y,7,7,slate)
        rect(3,24,10,4,navy)
        for s in (-1,1):line([(23,14),(23+s*5,18),(23+s*2,23)],cobalt,2)
    elif name=="beacon":
        rect(12,9,8,15,sun)
        for y in (11,15,19):rect(9,y,14,2,navy)
        oval(9,3,14,9,sea)
        rect(8,8,16,3,slate)
        rect(6,24,20,4,navy)
    elif name=="oxygen":
        for x in (6,17):
            oval(x,6,9,9,lemon)
            rect(x,10,9,15,sun)
            rect(x+2,3,5,4,slate)
            rect(x,23,9,5,navy)
        rect(6,14,20,4,cobalt)
    elif name=="mask":
        oval(3,7,26,18,navy)
        rect(3,11,26,9,navy)
        for x in (6,17):
            rect(x,11,9,8,sea)
            line([(x+1,16),(x+5,12)],ice)
        rect(13,20,6,6,signal)
    elif name=="vent":
        for x,y in ((4,15),(12,9),(20,19)):
            rect(x,y,8,28-y,slate)
            rect(x,y,8,3,signal)
            oval(x+1,y-6,4,4,sea)
    else:
        poly([(4,23),(11,11),(18,14),(24,8),(28,25)],slate)
        poly([(9,22),(13,5),(18,11),(16,23)],purple)
        poly([(14,22),(20,4),(23,11),(18,22)],ice)
        rect(5,23,22,4,navy)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["divepanel."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["deep","sea","research",name],
        theme=["deep","sea"], file=f"portable/divepanel/{name}.png",
        preview=f"portable/divepanel/{name}.png", version="0.1.0", style="pixel-art",
        source="source/divepanel.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




sweep=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    radar(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'sonar.png').tobytes()
    unique.add(cell.tobytes())
    sweep.paste(cell,(32*frame,0))
assert len(unique)==8
sweep.save(out/"sweep.png")
records["divepanel.sonar"]["animations"]={"radar":dict(file="portable/divepanel/sweep.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"divepanel.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Deep Sea Research Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"divepanel-v0.1.0-contact-sheet.png")

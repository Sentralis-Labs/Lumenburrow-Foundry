"""Draw sixteen taxiglow sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/taxiglow")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["hail","ticket","berth","launch","tug","liner","speed","fireboat","cargo","radio","fare","route","buoy","charger","luggage","direction"]):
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
    navy,violet,hot,aqua,foam,glass="#161432","#7558cc","#ff4797","#24d5de","#acfff9","#21679f"
    def beacon(f):
        rect(6,10,20,18,navy)
        rect(8,12,16,13,violet)
        rect(10,14,12,9,navy)
        oval(12,15,8,7,hot)
        rect(14,16,3,2,cream)
        for j in range(8):
            rect(4+3*j,7-abs(4-j),2,2,cream if f==j else aqua)
    if name=="hail": beacon(0)
    elif name=="ticket":
        rect(3,7,26,18,navy)
        rect(5,9,22,14,hot)
        rect(7,12,10,3,cream)
        rect(7,17,6,3,navy)
        for i in range(4):rect(20,9+i*4,2,2,navy)
        rect(24,11,2,10,sun)
    elif name=="berth":
        for x in (4,23):
            rect(x,5,5,21,navy)
            rect(x,6,5,3,hot)
        rect(3,14,26,6,violet)
        rect(3,20,26,2,navy)
        for j in range(5):rect(4+j*5,16,3,2,sun)
        rect(11,25,10,2,aqua)
    elif name in ("launch","tug","liner","speed","fireboat","cargo"):
        poly([(3,17),(28,17),(23,24),(6,24)],navy)
        rect(5,19,19,2,aqua if name=="liner" else hot)
        for x in (3,13,23):rect(x,26,6,2,aqua)
        if name=="launch":
            rect(6,9,15,9,sun)
            rect(11,6,6,3,navy)
            for x in (8,14):rect(x,11,5,4,glass)
            for x in range(6,21,4):rect(x,16,2,2,navy)
        elif name=="tug":
            rect(5,5,5,12,navy)
            rect(5,7,5,3,sun)
            rect(11,9,10,8,red)
            rect(13,11,6,4,foam)
            for x in (6,13,20):oval(x,17,5,5,violet)
        elif name=="liner":
            rect(5,7,18,10,aqua)
            rect(4,5,20,3,navy)
            for x in range(6,23,4):rect(x,9,3,6,glass)
        elif name=="speed":
            poly([(4,17),(10,10),(17,10),(25,17)],violet)
            poly([(12,11),(17,11),(21,15),(12,15)],foam)
            line([(4,7),(8,16)],hot,3)
        elif name=="fireboat":
            rect(5,9,12,8,cream)
            rect(7,6,4,3,hot)
            rect(11,6,4,3,aqua)
            rect(7,11,8,4,glass)
            line([(20,17),(20,13),(27,10)],red,3)
        else:
            rect(4,6,6,11,violet)
            rect(5,8,4,4,aqua)
            for x in (11,19):
                rect(x,x-5 if x==11 else 10,7,11 if x==11 else 7,hot if x==11 else glass)
                rect(x+2,10,2,7,sun)
    elif name=="radio":
        rect(7,4,3,21,navy)
        rect(5,10,19,18,violet)
        rect(7,12,15,6,navy)
        rect(9,14,8,2,aqua)
        for y in (20,23):rect(10,y,10,2,navy)
        for j in range(3):rect(15+j*4,7-j*2,2,2+j*2,hot)
    elif name=="fare":
        oval(4,5,24,23,navy)
        oval(6,6,20,19,sun)
        oval(8,8,16,15,navy)
        poly([(17,9),(11,16),(15,16),(14,21),(21,14),(17,14)],sun)
    elif name=="route":
        rect(4,4,24,24,navy)
        line([(8,22),(14,22),(14,10),(23,10)],aqua,3)
        for x,y in [(6,20),(12,12),(20,8)]:rect(x,y,5,5,hot)
    elif name=="buoy":
        oval(5,4,22,22,navy)
        oval(7,6,18,18,hot)
        rect(13,6,6,18,cream)
        rect(7,12,18,6,cream)
        oval(11,10,10,10,navy)
        oval(13,12,6,6,glass)
        rect(6,27,20,2,aqua)
    elif name=="charger":
        rect(4,4,16,24,navy)
        rect(6,6,12,12,violet)
        poly([(13,6),(8,13),(12,13),(11,17),(16,10),(13,10)],cream)
        rect(7,21,10,3,aqua)
        line([(19,20),(25,20),(25,10)],hot,3)
        rect(22,6,6,7,navy)
        for x in (22,26):rect(x,3,2,4,aqua)
    elif name=="luggage":
        rect(10,5,12,9,navy)
        rect(13,7,6,4,foam)
        rect(3,11,26,15,violet)
        for x in (7,22):rect(x,11,3,17,navy)
        rect(13,14,7,4,sun)
    else:
        rect(14,5,4,21,navy)
        rect(9,25,14,3,violet)
        rect(3,6,26,13,navy)
        rect(6,11,13,3,aqua)
        poly([(17,8),(25,12),(17,16)],hot)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["taxiglow."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["neon","taxi","canal",name],
        theme=["neon","taxi"], file=f"portable/taxiglow/{name}.png",
        preview=f"portable/taxiglow/{name}.png", version="0.1.0", style="pixel-art",
        source="source/taxiglow.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




pulse=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    beacon(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'hail.png').tobytes()
    unique.add(cell.tobytes())
    pulse.paste(cell,(32*frame,0))
assert len(unique)==8
pulse.save(out/"pulse.png")
records["taxiglow.hail"]["animations"]={"beacon":dict(file="portable/taxiglow/pulse.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"taxiglow.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Neon Water Taxi Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"taxiglow-v0.1.0-contact-sheet.png")

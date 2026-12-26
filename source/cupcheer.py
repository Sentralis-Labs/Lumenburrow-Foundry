"""Draw sixteen cupcheer sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/cupcheer")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["goblet","tent","screen","dais","table","fire","pie","ship","tray","roast","tower","ewer","crown","napkin","grapes","invite"]):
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
    def toast(f):
        y=[11,9,6,4,3,4,7,10][f]
        rect(14,y+6,4,10,sun)
        rect(10,y+14,12,3,sun)
        poly([(8,y),(24,y),(21,y+9),(11,y+9)],sun)
        rect(10,y+1,12,3,berry)
        rect(11,y+4,2,3,cream)
        if f in (3,4): rect(4,7,2,5,cream)
        if f in (4,5): rect(26,8,2,5,cream)
    if name=="goblet": toast(0)
    elif name=="tent":
        for x in (6,23): rect(x,13,3,15,wood)
        poly([(3,15),(16,3),(28,15)],red)
        poly([(11,15),(16,3),(21,15)],cream)
        rect(3,15,26,3,sun)
    elif name=="screen":
        rect(5,6,22,19,teal)
        for x in (4,24): rect(x,4,4,24,wood)
        poly([(16,8),(22,16),(16,23),(10,16)],sun)
    elif name=="dais":
        rect(4,9,24,17,wood)
        rect(11,9,10,17,berry)
        rect(4,19,24,3,sun)
    elif name=="table":
        for x in (6,19): line([(x,15),(x+5,26)],soil,4)
        rect(3,11,26,5,wood)
        rect(12,10,8,11,red)
    elif name=="fire":
        rect(14,13,4,14,soil)
        rect(9,24,14,4,wood)
        for x in (6,14,22):
            rect(x,7,4,9,berry)
            oval(x,3,4,6,sun)
        poly([(4,13),(28,13),(21,20),(12,20)],wood)
    elif name=="pie":
        oval(3,10,26,15,soil)
        oval(4,7,24,13,wood)
        for x in range(7,25,4): rect(x,12,3,5,sun)
        oval(13,5,6,6,red)
    elif name=="ship":
        poly([(3,18),(28,18),(23,26),(9,26)],wood)
        rect(13,4,3,17,soil)
        poly([(16,5),(25,16),(16,16)],berry)
        for x in (10,15,20): rect(x,21,2,2,cream)
    elif name=="tray":
        oval(3,16,26,11,sun)
        for x in (6,13,20):
            rect(x+2,12,2,10,cream)
            rect(x,6,6,8,sun)
            rect(x,7,6,3,berry)
    elif name=="roast":
        oval(3,15,26,12,sun)
        oval(6,7,19,16,wood)
        for x in (7,19):
            rect(x,17,4,8,cream)
            oval(x-2,13,8,8,soil)
    elif name=="tower":
        rect(15,5,3,21,sun)
        for i in range(3):
            rect(9-3*i,9+7*i,14+6*i,3,cream)
            for x in range(10-3*i,20+3*i,6): oval(x,5+7*i,5,5,wood)
    elif name=="ewer":
        line([(18,11),(26,12),(26,20),(20,21)],sun,3)
        oval(6,11,17,16,teal)
        rect(11,6,9,12,teal)
        line([(13,9),(5,6)],sun,3)
        oval(11,16,6,6,sun)
    elif name=="crown":
        poly([(4,7),(10,15),(16,5),(22,15),(28,7),(24,24),(8,24)],wood)
        rect(8,18,16,4,sun)
        oval(13,14,6,6,red)
    elif name=="napkin":
        poly([(4,25),(12,5),(17,13),(24,6),(27,25)],teal)
        rect(5,20,21,3,sage)
    elif name=="grapes":
        for i in range(3):
            for j in range(3-i): oval(5+3*i+7*j,8+6*i,8,8,plum)
        oval(14,4,13,6,moss)
    else:
        rect(6,5,20,22,soil)
        rect(8,7,16,18,cream)
        for y in (10,14,18): rect(10,y,12,2,wood)
        oval(17,17,9,9,red)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["cupcheer."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["banquet","medieval","feast",name],
        theme=["banquet","medieval"], file=f"portable/cupcheer/{name}.png",
        preview=f"portable/cupcheer/{name}.png", version="0.1.0", style="pixel-art",
        source="source/cupcheer.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




cheers=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    toast(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'goblet.png').tobytes()
    unique.add(cell.tobytes())
    cheers.paste(cell,(32*frame,0))
assert len(unique)==8
cheers.save(out/"cheers.png")
records["cupcheer.goblet"]["animations"]={"toast":dict(file="portable/cupcheer/cheers.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"cupcheer.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Banquet Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"cupcheer-v0.1.0-contact-sheet.png")

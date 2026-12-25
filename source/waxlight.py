"""Draw sixteen waxlight sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/waxlight")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["votive","dipper","mold","kettle","wick","cakes","snuffer","shears","shrine","runner","offering","ring","kneeler","tapers","seal","chandler"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,navy,brass,plank,sun,foam,lake,apple,cream,signal="#241c31","#454359","#bc6740","#713438","#ffc14f","#acdecc","#336355","#98b94d","#fff2ba","#d34b35"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def flame(f):
        x=[15,16,19,18,16,13,12,14][f]
        y=[4,5,6,5,3,4,6,5][f]
        rect(9,24,14,4,brass)
        rect(7,23,18,2,sun)
        rect(12,14,8,9,sun)
        rect(12,14,5,9,cream)
        rect(18,15,2,4,brass)
        rect(15,10,2,5,ink)
        poly([(12,10),(x,y),(19,10),(17,13),(14,13)],signal)
        poly([(14,11),(16,7),(18,11),(16,12)],sun)
        rect(15,10,2,2,cream)
    if name=="votive":
        flame(0)
    elif name=="dipper":
        for x in (4,25):
            rect(x,6,3,20,plank)
            rect(x-1,25,5,3,brass)
        rect(3,5,26,3,brass)
        for x in (9,14,19):
            rect(x+1,8,1,6,cream)
            rect(x,13,3,8,sun)
        rect(8,23,16,4,lake)
    elif name=="mold":
        for x in range(6,26,5):
            rect(x,6,3,19,navy)
            rect(x,7,1,15,foam)
            rect(x+1,4,1,4,sun)
        for y in (9,23):
            rect(4,y,23,3,plank)
    elif name=="kettle":
        for s in (-1,1):
            line([(16+6*s,18),(16+10*s,27)],navy,3)
            rect(14+11*s,12,5,4,brass)
        oval(6,9,20,15,plank)
        oval(6,8,20,7,brass)
        oval(8,9,16,4,sun)
        line([(15,10),(24,3)],cream,3)
    elif name=="wick":
        line([(6,6),(12,10),(19,8),(23,12),(21,20),(14,22),(9,18),(10,14),(15,13),(17,16)],navy,4)
        line([(21,21),(23,26),(28,24)],plank,3)
    elif name=="cakes":
        for x,y in ((4,16),(16,16),(10,8)):
            poly([(x,y+3),(x+5,y),(x+11,y+3),(x+11,y+9),(x+5,y+12),(x,y+9)],plank)
            poly([(x,y+3),(x+5,y),(x+11,y+3),(x+6,y+7)],brass)
            rect(x+4,y+2,3,2,sun)
    elif name=="snuffer":
        line([(6,26),(22,8)],plank,3)
        poly([(22,5),(15,17),(28,17)],navy)
        rect(15,17,14,3,brass)
        rect(21,4,3,4,brass)
    elif name=="shears":
        for x in (5,17):
            oval(x,18,10,10,plank)
            oval(x+3,21,4,4,cream)
        for a,b in ((8,20),(23,10)):
            line([(a,4),(b,21)],navy,3)
        rect(14,14,4,4,brass)
    elif name=="shrine":
        rect(7,7,18,20,lake)
        for x in (5,24):
            rect(x,8,4,18,brass)
        for y in (5,23):
            rect(4,y,25,4,sun)
        oval(12,11,9,9,sun)
        rect(15,12,3,7,cream)
    elif name=="runner":
        poly([(6,5),(25,5),(25,23),(15,28),(6,23)],signal)
        for x in (8,21):
            rect(x,5,2,17,sun)
        poly([(15,9),(19,14),(15,19),(12,14)],cream)
    elif name=="offering":
        rect(7,10,19,17,brass)
        rect(6,8,21,5,plank)
        rect(12,9,10,2,ink)
        rect(9,15,15,10,plank)
        rect(19,18,3,3,sun)
        oval(14,3,6,6,sun)
    elif name=="ring":
        for x in (5,12,19,25):
            line([(15,5),(x,22)],cream,1)
            rect(x-1,16,3,6,sun)
        rect(4,21,24,4,brass)
        rect(13,3,5,5,plank)
    elif name=="kneeler":
        for x in (5,24):
            rect(x,8,4,20,plank)
        rect(3,7,26,4,brass)
        rect(6,21,20,6,plank)
        rect(8,21,16,3,signal)
        for x in (11,15,19):
            rect(x,11,2,10,brass)
    elif name=="tapers":
        for i in range(4):
            x=8+i*4
            rect(x,7+i,3,20-i,brass)
            rect(x,7+i,1,18-i,sun)
            rect(x+1,4+i,1,3,ink)
        rect(7,15,17,5,lake)
        rect(13,16,5,3,foam)
    elif name=="seal":
        oval(5,15,22,11,plank)
        oval(6,14,20,8,signal)
        rect(14,9,4,8,navy)
        rect(10,14,12,4,brass)
        oval(11,4,10,9,plank)
    elif name=="chandler":
        for x in (10,18):
            rect(x,21,5,7,ink)
        rect(9,10,14,14,lake)
        rect(12,13,9,10,brass)
        rect(12,5,9,8,brass)
        rect(18,8,2,2,ink)
        rect(10,4,12,4,navy)
        rect(4,13,6,5,plank)
        rect(4,8,3,7,brass)
        rect(23,12,4,8,plank)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["waxlight."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["candle","abbey","wax",name],
        theme=["medieval","wax"], file=f"portable/waxlight/{name}.png",
        preview=f"portable/waxlight/{name}.png", version="0.1.0", style="pixel-art",
        source="source/waxlight.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flicker=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    flame(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    assert cell.crop((7,12,25,28)).tobytes()==Image.open(out/"votive.png").crop((7,12,25,28)).tobytes()
    unique.add(cell.tobytes())
    flicker.paste(cell,(32*frame,0))
assert len(unique)==8
flicker.save(out/"flicker.png")
records["waxlight.votive"]["animations"]={"flame":dict(file="portable/waxlight/flicker.png",region=[0,0,256,32],frames=8,fps=4,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"waxlight.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Candle Maker Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"waxlight-v0.1.0-contact-sheet.png")

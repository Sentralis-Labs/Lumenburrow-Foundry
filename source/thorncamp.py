"""Draw sixteen thorncamp sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/thorncamp")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["flag","blind","canopy","rover","binoculars","camera","boots","hat","logbook","canteen","beacon","radio","track","hide","crate","trough"]):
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
    olive,khaki,clay,haze,slate,shade,grass,flame="#677539","#c29c60","#99472d","#79bfbb","#455464","#232236","#9ba646","#fc6038"
    def flutter(f):
        from math import pi,sin
        rect(5,4,2,24,khaki)
        rect(3,26,7,3,clay)
        for j in range(20):
            y=round(8+.15*j*sin(f*pi/4-.31*j))
            rect(7+j,y,1,12,flame)
            rect(7+j,y+2+j//3,1,3,cream)
            if j in (2,3): rect(7+j,y+7,1,3,shade)
    if name=="flag": flutter(0)
    elif name=="blind":
        rect(4,10,24,16,olive)
        rect(6,13,20,6,shade)
        rect(12,13,3,6,grass)
        for x in range(3,27,4): rect(x,6+x%3,4,6,khaki)
    elif name=="canopy":
        for x in (5,23): rect(x,11,3,17,khaki)
        poly([(3,13),(10,4),(23,4),(29,13)],olive)
        rect(3,12,26,4,grass)
        rect(10,19,12,6,clay)
    elif name=="rover":
        rect(4,13,24,11,khaki)
        rect(7,7,17,8,haze)
        rect(14,7,3,8,olive)
        rect(5,5,21,3,olive)
        for x in (5,19):
            oval(x,19,9,9,shade)
            oval(x+2,21,5,5,slate)
    elif name=="binoculars":
        rect(11,11,10,9,slate)
        for x in (4,18):
            rect(x+1,7,8,13,olive)
            oval(x,15,10,10,shade)
            oval(x+2,17,6,6,haze)
    elif name=="camera":
        rect(3,9,26,17,slate)
        rect(8,5,10,5,shade)
        oval(9,10,15,15,shade)
        oval(12,13,9,9,haze)
        rect(22,10,5,3,sun)
    elif name=="boots":
        for x,y in ((5,6),(14,10)):
            rect(x,y,8,15,clay)
            rect(x,y+9,14,9,clay)
            rect(x,y+15,14,3,shade)
            for k in (3,7): rect(x+2,y+k,6,2,khaki)
    elif name=="hat":
        oval(3,13,26,13,olive)
        oval(8,6,16,16,khaki)
        rect(8,14,16,4,clay)
        rect(13,14,5,4,sun)
    elif name=="logbook":
        rect(7,4,19,24,olive)
        rect(6,6,18,20,khaki)
        for y in (9,14,19): rect(11,y,10,2,shade)
        for y in (7,12,17,22): rect(4,y,5,2,slate)
    elif name=="canteen":
        rect(12,3,8,6,slate)
        oval(6,8,20,21,olive)
        rect(6,16,20,4,khaki)
        rect(10,12,4,4,grass)
    elif name=="beacon":
        line([(6,27),(16,8),(26,27)],slate,3)
        oval(11,4,10,10,flame)
        oval(14,6,4,4,cream)
        rect(9,19,14,3,khaki)
    elif name=="radio":
        rect(9,3,2,10,slate)
        rect(7,9,18,20,olive)
        rect(10,12,12,6,haze)
        for y in (20,24): rect(11,y,10,2,shade)
    elif name=="track":
        oval(8,13,16,14,clay)
        for j in range(4): oval(3+7*j,4+3*(j in (0,3)),5,7,clay)
    elif name=="hide":
        for x in (7,21): rect(x,11,4,18,clay)
        rect(5,9,22,10,olive)
        rect(7,10,18,4,shade)
        poly([(3,9),(16,3),(29,9)],khaki)
        for y in (20,24): rect(11,y,10,2,clay)
    elif name=="crate":
        rect(4,8,24,18,clay)
        for x in (7,22): rect(x,7,3,20,khaki)
        rect(11,12,10,8,cream)
        rect(14,15,4,2,slate)
    else:
        oval(3,13,26,14,teal)
        oval(6,14,20,8,haze)
        for x in (6,10,23): line([(x,17),(x-2,7)],olive,3)
        rect(14,18,5,2,cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["thorncamp."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["savanna","survey","camp",name],
        theme=["savanna","survey"], file=f"portable/thorncamp/{name}.png",
        preview=f"portable/thorncamp/{name}.png", version="0.1.0", style="pixel-art",
        source="source/thorncamp.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




wave=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    flutter(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'flag.png').tobytes()
    unique.add(cell.tobytes())
    wave.paste(cell,(32*frame,0))
assert len(unique)==8
wave.save(out/"wave.png")
records["thorncamp.flag"]["animations"]={"flutter":dict(file="portable/thorncamp/wave.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"thorncamp.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Savanna Field Camp Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"thorncamp-v0.1.0-contact-sheet.png")

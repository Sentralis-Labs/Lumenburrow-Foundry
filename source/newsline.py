"""Draw sixteen newsline sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/newsline")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["meter","camera","van","desk","light","mic","tower","field","live","screen","headset","reel","script","dish","cards","mixer"]):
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
    cyan,blue,navy,white="#58e4e7","#3377cf","#122449","#fffdf3"
    def pulse(f):
        rect(3,5,26,22,navy)
        a=[1,3,5,4,6,2,3,2]
        for i in range(5):
            for j in range(a[(f+3*i)%8]):
                rect(5+5*i,22-j*3,3,2,(cyan if j<3 else sun if j<5 else red))
    if name=="meter": pulse(0)
    elif name=="camera":
        rect(6,9,17,13,blue)
        poly([(21,13),(28,9),(28,22),(21,18)],cyan)
        rect(8,6,6,4,red)
        rect(13,21,4,6,white)
        rect(8,26,15,2,white)
    elif name=="van":
        rect(3,12,19,11,white)
        rect(21,15,7,8,cyan)
        rect(3,17,18,3,blue)
        for x in (5,20): oval(x,21,7,7,teal)
        line([(13,12),(13,8)],white)
        poly([(6,6),(19,6),(14,10),(10,10)],red)
    elif name=="desk":
        rect(5,13,22,11,blue)
        rect(3,11,26,4,white)
        rect(12,15,8,9,cyan)
        rect(10,6,12,6,teal)
        rect(9,24,14,2,white)
    elif name=="light":
        rect(14,12,4,14,blue)
        rect(10,24,12,4,navy)
        rect(5,4,22,14,navy)
        rect(7,6,18,10,white)
    elif name=="mic":
        line([(9,25),(20,10)],blue,6)
        oval(14,4,13,13,navy)
        rect(8,13,13,8,red)
        rect(11,16,7,2,white)
    elif name=="tower":
        for s in (-1,1):
            line([(16,9),(16+7*s,27)],navy,3)
            line([(16+s*7,6),(16+s*11,10),(16+s*7,14)],blue,3)
        oval(13,6,7,7,red)
        rect(11,21,10,2,navy)
    elif name=="field":
        line([(6,27),(16,14),(26,27)],navy,3)
        rect(7,6,17,10,blue)
        rect(4,8,5,7,navy)
        rect(16,4,6,3,red)
    elif name=="live":
        rect(3,9,26,15,red)
        oval(5,13,7,7,white)
        for i in range(3): rect(14+4*i,16-2*i,2,4+2*i,white)
    elif name=="screen":
        rect(4,5,24,18,blue)
        rect(6,7,20,14,navy)
        line([(7,16),(13,12),(18,16),(24,11)],cyan)
        rect(8,18,16,2,red)
        rect(14,23,4,4,white)
    elif name=="headset":
        line([(6,17),(6,10),(12,5),(20,5),(26,10),(26,17)],white,3)
        for x in (4,21): rect(x,13,7,11,blue)
        line([(25,22),(24,26),(15,26)],cyan)
    elif name=="reel":
        oval(4,5,23,22,blue)
        oval(7,8,17,16,navy)
        oval(12,12,8,8,white)
        line([(22,17),(28,24)],cyan,3)
    elif name=="script":
        rect(6,7,16,21,blue)
        rect(9,4,16,21,white)
        rect(11,7,12,3,red)
        for i in range(3): rect(11,12+4*i,11-i,2,navy)
    elif name=="dish":
        rect(13,16,5,10,navy)
        rect(8,24,16,3,blue)
        poly([(4,5),(26,18),(15,21),(8,16)],blue)
        line([(15,14),(21,7)],navy,3)
        oval(18,4,7,6,red)
    elif name=="cards":
        rect(5,9,17,17,blue)
        rect(10,5,17,17,navy)
        for x in (13,17,21): rect(x,7,3,5,sun)
        rect(13,15,11,3,red)
    else:
        rect(3,8,26,17,navy)
        for x in (7,14,21):
            rect(x,10,3,13,blue)
            rect(x-1,10+x%5*2,5,4,white)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["newsline."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["television","news","broadcast",name],
        theme=["television","news"], file=f"portable/newsline/{name}.png",
        preview=f"portable/newsline/{name}.png", version="0.1.0", style="pixel-art",
        source="source/newsline.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




level=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    pulse(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'meter.png').tobytes()
    unique.add(cell.tobytes())
    level.paste(cell,(32*frame,0))
assert len(unique)==8
level.save(out/"level.png")
records["newsline.meter"]["animations"]={"pulse":dict(file="portable/newsline/level.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"newsline.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Television News Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"newsline-v0.1.0-contact-sheet.png")

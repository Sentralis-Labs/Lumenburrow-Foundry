"""Draw sixteen seavolt sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/seavolt")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["turbine","vertical","station","landing","relay","buoy","crew","crane","tug","cable","survey","supply","hook","life","power","waves"]):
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
    deck,hull,paint,navy,sea,foam,safety,alarm="#787c92","#444455","#fff7d3","#242840","#208779","#7ff4d7","#ffa739","#e84537"
    def base():
        rect(13,21,6,8,safety);rect(10,22,12,3,deck);rect(13,26,6,3,hull)
    def spin(f):
        from math import sin,cos,pi
        rect(13,24,6,5,safety);rect(10,24,12,2,deck);rect(13,27,6,2,hull);rect(15,12,3,12,paint)
        for j in range(3):
            a=(j*2+f/4)*pi/3-pi/2
            u,v=round(16+9*cos(a)),round(12+9*sin(a))
            line([(16,12),(u,v)],sea,3);rect(u-1,v-1,3,3,alarm)
        rect(14,10,5,5,safety)
    def boat(c):
        poly([(3,18),(28,18),(24,25),(7,25)],c)
        rect(5,24,21,3,navy);rect(7,26,15,2,sea)
    def cabin(u,v):
        rect(u,v,9,7,paint);rect(u+1,v+1,7,3,navy);rect(u-1,v-2,11,2,deck)
        rect(u+3,v-6,2,4,hull)
    if name=="turbine":spin(0)
    elif name=="vertical":
        base();rect(14,4,4,18,hull)
        for v in (6,17):rect(7,v,18,2,deck)
        for u in (6,22):rect(u,5,4,15,sea);rect(u,10,4,4,paint)
        rect(13,3,6,3,alarm)
    elif name=="station":
        for u in (7,22):rect(u,18,3,10,hull);rect(u,21,3,5,safety)
        rect(4,17,24,4,deck);rect(6,10,20,7,paint);rect(5,8,22,3,navy)
        for u in range(8,25,5):rect(u,4,3,5,sea)
        rect(13,12,6,5,sea)
    elif name=="landing":
        for u in (5,24):rect(u,9,3,18,hull);rect(u,7,3,8,safety)
        rect(4,15,24,6,deck)
        for u in (10,15,20):rect(u,16,3,3,paint)
    elif name=="relay":
        base();rect(14,4,4,18,alarm)
        for v in (7,12,17):
            rect(9,v,14,2,deck)
            for u in (6,22):rect(u,v-2,4,5,sea)
        rect(14,3,4,3,safety)
    elif name=="buoy":
        rect(14,15,4,13,hull);rect(7,14,18,7,safety)
        for u in (11,18):rect(u,7,3,8,alarm)
        rect(10,6,12,3,navy);rect(13,3,6,3,foam)
    elif name=="crew":
        for u in (4,20):rect(u,17,8,8,sea);rect(u,24,8,3,navy)
        rect(4,15,24,4,deck);cabin(11,8)
    elif name=="crane":
        boat(safety);rect(18,9,6,10,hull)
        line([(21,12),(9,4),(5,4)],safety,3);rect(5,5,1,7,navy);rect(4,11,4,3,alarm)
    elif name=="tug":
        boat(alarm);cabin(7,11)
        for u in (18,23):rect(u,8,3,10,hull);rect(u,9,3,3,safety)
    elif name=="cable":
        boat(sea);cabin(5,11);oval(15,7,12,12,safety);oval(18,10,6,6,navy)
    elif name=="survey":
        boat(deck);cabin(10,11);rect(20,12,6,7,hull);oval(19,7,8,8,paint)
    elif name=="supply":
        boat(foam);cabin(4,11)
        for u in (14,21):rect(u,13,6,5,sea)
        rect(16,7,7,6,alarm)
    elif name=="hook":
        rect(14,3,4,11,hull);oval(10,10,12,10,safety)
        line([(16,17),(16,25),(10,26),(7,22)],deck,3)
    elif name=="life":
        oval(4,4,24,24,alarm);rect(13,4,6,24,paint);rect(4,13,24,6,paint);oval(10,10,12,12,navy)
    elif name=="power":
        poly([(16,3),(25,3),(18,12),(25,12),(9,28),(13,18),(6,18)],safety)
    else:
        for v in (10,16,22):line([(4,v),(10,v-4),(18,v),(26,v-4)],sea if v!=16 else foam,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["seavolt."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["offshore","wind","voxel",name],
        theme=["offshore","wind"], file=f"portable/seavolt/{name}.png",
        preview=f"portable/seavolt/{name}.png", version="0.1.0", style="pixel-art",
        source="source/seavolt.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




spinning=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    spin(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'turbine.png').tobytes()
    unique.add(cell.tobytes())
    spinning.paste(cell,(32*frame,0))
assert len(unique)==8
spinning.save(out/"spinning.png")
records["seavolt.turbine"]["animations"]={"spin":dict(file="portable/seavolt/spinning.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"seavolt.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Offshore Wind Farm Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"seavolt-v0.1.0-contact-sheet.png")

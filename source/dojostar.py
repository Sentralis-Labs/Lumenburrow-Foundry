"""Draw sixteen dojostar sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/dojostar")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["belt","gi","mat","gate","drum","guard","slipper","pad","rank","bow","water","scroll","sunrise","timer","locker","record"]):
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
    mat,bamboo,band,red,black,chalk,stone,clay="#226960","#edae45","#40bc9a","#df4245","#2b233d","#fff0ce","#786586","#892844"
    def tie(f):
        from math import sin,cos,pi
        a=f*pi/4
        x,y=round(3*cos(a)),round(3*sin(a))
        rect(4,10,24,8,clay);rect(4,11,24,4,red)
        for s in (-1,1):line([(16,14),(16+s*(6+x),22+s*y)],red,5)
        rect(12,10,8,9,black);rect(13,11,6,5,bamboo)
    if name=="belt":tie(0)
    elif name=="gi":
        poly([(4,10),(12,5),(16,9),(20,5),(28,10),(25,17),(22,15),(22,26),(10,26),(10,15),(6,17)],chalk)
        line([(20,6),(12,19)],stone);rect(9,18,14,4,red)
    elif name=="mat":
        for j in range(3):
            rect(5,5+7*j,22,6,mat);rect(8,6+7*j,16,4,band)
    elif name=="gate":
        for u in (7,21):rect(u,6,4,21,red)
        rect(4,6,24,4,clay);rect(6,12,20,2,bamboo)
    elif name=="drum":
        rect(7,10,18,13,red);oval(7,16,18,11,clay)
        oval(6,5,20,12,black);oval(8,7,16,8,bamboo)
    elif name=="guard":
        rect(8,7,15,18,red);rect(6,10,19,9,clay)
        for u in (9,16):rect(u,11,6,4,black)
        rect(12,18,8,4,bamboo)
    elif name=="slipper":
        for u in (5,17):
            oval(u,5,10,22,clay);line([(u+1,17),(u+5,10),(u+8,17)],bamboo)
    elif name=="pad":
        rect(7,5,18,22,black);rect(9,7,14,18,red);oval(12,11,8,8,bamboo)
    elif name=="rank":
        for j,c in enumerate((chalk,bamboo,band,red)):
            rect(6+j,5+5*j,20-j*2,4,c)
    elif name=="bow":
        oval(13,6,9,9,bamboo);line([(9,21),(15,13),(23,22)],chalk,4)
        rect(8,21,15,4,red)
    elif name=="water":
        rect(10,9,12,18,band);rect(12,5,8,6,bamboo);rect(10,14,12,7,chalk)
    elif name=="scroll":
        rect(8,7,16,19,chalk)
        for v in (5,24):rect(5,v,22,3,bamboo)
        oval(11,10,10,10,red)
    elif name=="sunrise":
        oval(7,6,18,18,red)
        for v in (16,20,24):rect(4,v,24,2,mat)
    elif name=="timer":
        oval(5,6,22,22,black);oval(8,9,16,16,band)
        rect(13,4,6,3,clay);line([(16,11),(16,17),(21,17)],black)
    elif name=="locker":
        rect(5,5,22,22,clay)
        for v in (7,17):
            for u in (7,17):rect(u,v,8,8,black)
        rect(8,20,6,4,red)
    else:
        rect(6,6,20,21,mat)
        for j in range(4):rect(9,9+4*j,12-j,2,chalk)
        rect(18,18,6,6,red)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["dojostar."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["dojo","training","sports",name],
        theme=["dojo","training"], file=f"portable/dojostar/{name}.png",
        preview=f"portable/dojostar/{name}.png", version="0.1.0", style="pixel-art",
        source="source/dojostar.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




tumbling=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    tie(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'belt.png').tobytes()
    unique.add(cell.tobytes())
    tumbling.paste(cell,(32*frame,0))
assert len(unique)==8
tumbling.save(out/"tumbling.png")
records["dojostar.belt"]["animations"]={"tie":dict(file="portable/dojostar/tumbling.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"dojostar.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Dojo Training Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"dojostar-v0.1.0-contact-sheet.png")

"""Draw sixteen nutwhirl sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/nutwhirl")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["mill","lodge","bell","pump","fork","lantern","quilt","stove","chair","acorn","pie","hat","basket","key","letter","leaf"]):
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
    from math import cos,sin,pi
    def rotate(f):
        poly([(6,27),(10,10),(21,10),(25,27)],wood)
        poly([(6,11),(13,5),(18,5),(25,11)],soil)
        rect(14,21,5,7,ink)
        for i in range(4):
            a=i*pi/2+f*pi/4
            poly([(round(16+r*cos(a)-s*sin(a)),round(15+r*sin(a)+s*cos(a))) for r,s in [(0,0),(11,0),(10,4),(4,2)]],[sun,moss,sage,teal][i])
        oval(13,12,7,7,berry)
        oval(15,14,3,3,cream)
    if name=="mill": rotate(0)
    elif name=="lodge":
        oval(5,7,22,21,wood)
        oval(3,5,26,11,soil)
        rect(15,3,4,4,ink)
        oval(11,17,10,10,teal)
        rect(11,22,10,6,teal)
        for x in (6,21): oval(x,16,5,5,sun)
    elif name=="bell":
        rect(6,10,3,18,soil)
        rect(23,10,3,18,soil)
        poly([(3,12),(16,4),(28,12)],teal)
        oval(14,20,5,5,wood)
        poly([(10,21),(13,12),(19,12),(22,21)],sun)
    elif name=="pump":
        oval(3,16,26,12,wood)
        oval(5,17,22,6,teal)
        line([(21,18),(21,6),(13,6),(13,11)],soil,4)
        rect(12,13,3,7,sage)
    elif name=="fork":
        rect(14,6,4,22,soil)
        poly([(4,8),(21,8),(21,5),(28,11),(21,16),(21,13),(4,13)],moss)
        poly([(4,20),(10,15),(10,17),(25,17),(25,23),(10,23),(10,25)],red)
    elif name=="lantern":
        rect(14,13,4,13,teal)
        rect(10,25,12,3,teal)
        oval(8,7,16,13,sun)
        oval(5,5,22,7,soil)
        rect(12,12,3,5,cream)
    elif name=="quilt":
        rect(5,5,22,22,moss)
        rect(7,7,18,5,cream)
        for y in (14,19,24): line([(9,y-3),(16,y),(23,y-3)],sage)
    elif name=="stove":
        rect(13,3,6,12,soil)
        oval(5,10,22,18,teal)
        oval(9,14,14,12,ink)
        poly([(11,23),(16,16),(18,21),(20,18),(21,23)],sun)
    elif name=="chair":
        oval(9,4,14,15,moss)
        rect(15,8,2,11,sage)
        rect(12,21,8,6,soil)
        oval(5,16,22,7,red)
    elif name=="acorn":
        oval(7,10,18,18,wood)
        oval(4,7,24,10,soil)
        line([(16,9),(19,4)],moss,4)
        rect(10,18,3,5,sun)
    elif name=="pie":
        oval(3,10,26,16,soil)
        oval(4,8,24,14,sun)
        oval(7,10,18,10,berry)
        for x in (10,15,20): line([(x,10),(x+2,19)],cream)
        rect(6,14,20,2,cream)
    elif name=="hat":
        poly([(5,20),(11,7),(24,4),(19,11),(24,21)],moss)
        oval(3,17,26,8,teal)
        oval(16,12,7,7,red)
    elif name=="basket":
        oval(6,5,20,20,soil)
        oval(9,8,14,15,cream)
        for x in (6,12,18): oval(x,11,8,8,red)
        poly([(3,16),(28,16),(23,26),(8,26)],wood)
        rect(7,19,18,3,sun)
    elif name=="key":
        line([(6,26),(19,13)],sun,4)
        line([(10,23),(14,27)],wood,3)
        oval(13,4,15,14,soil)
        oval(17,7,7,7,sun)
    elif name=="letter":
        rect(3,7,26,19,wood)
        rect(4,8,24,17,cream)
        line([(4,9),(16,18),(27,9)],wood)
        oval(12,13,8,8,red)
    else:
        poly([(3,25),(7,10),(25,4),(24,18),(16,26)],sage)
        line([(4,27),(23,7)],teal)
        for x in (9,14,19): line([(x,30-x),(x,23-x)],moss)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["nutwhirl."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["acorn","village","fantasy",name],
        theme=["acorn","village"], file=f"portable/nutwhirl/{name}.png",
        preview=f"portable/nutwhirl/{name}.png", version="0.1.0", style="pixel-art",
        source="source/nutwhirl.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




wind=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    rotate(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'mill.png').tobytes()
    unique.add(cell.tobytes())
    wind.paste(cell,(32*frame,0))
assert len(unique)==8
wind.save(out/"wind.png")
records["nutwhirl.mill"]["animations"]={"rotate":dict(file="portable/nutwhirl/wind.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"nutwhirl.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Acorn Village Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"nutwhirl-v0.1.0-contact-sheet.png")

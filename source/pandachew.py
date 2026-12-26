"""Draw sixteen pandachew sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pandachew")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["panda","sleep","climb","reach","play","walk","grove","shoot","leaf","bed","bridge","barrel","hut","tower","paw","ball"]):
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
    fur="#211e31"
    def head(x,y,r,asleep=False):
        for a in (-r,r-4): oval(x+a,y-r,5,5,fur)
        oval(x-r-1,y-r+1,2*r+2,2*r,fur)
        oval(x-r,y-r+2,2*r,2*r-2,cream)
        for a in (-5,1):
            oval(x+a,y,4,4,fur)
            if not asleep: rect(x+a+1,y+1,1,1,cream)
        rect(x-1,y+4,2,1,fur)
    def chew(f):
        head(15,11,9)
        oval(8,18,15,10,cream)
        a=[25,23,21,19,18,20,22,24][f]
        line([(6,a),(24,11+f%2)],moss,3)
        line([(22,13),(27,9+f%3)],sage,2)
        oval(6,18,6,6,fur)
        oval(19,17,6,6,fur)
    if name=="panda": chew(0)
    elif name=="sleep":
        oval(4,14,23,12,cream)
        head(12,18,8,True)
        oval(17,21,9,5,fur)
        line([(21,6),(26,6),(21,10),(26,10)],sage)
    elif name=="climb":
        rect(10,3,5,26,wood)
        oval(15,13,12,12,cream)
        head(19,11,7)
        for y in (15,22): oval(8,y,11,5,fur)
    elif name=="reach":
        oval(12,13,13,15,cream)
        line([(6,10),(11,20),(24,19),(27,7)],fur,4)
        head(17,10,7)
    elif name=="play":
        oval(13,12,15,14,fur)
        oval(14,13,13,12,cream)
        head(19,11,8)
        oval(4,16,12,12,red)
        rect(5,20,10,3,sun)
        oval(13,17,6,5,fur)
    elif name=="walk":
        for x in (6,20): rect(x,17,5,10,fur)
        oval(6,8,23,15,fur)
        oval(7,9,21,13,cream)
        head(11,13,8)
    elif name=="grove":
        for x,y in [(5,9),(14,4),(22,11)]:
            rect(x,y,4,28-y,moss)
            for i in range(y+3,27,6): rect(x-1,i,6,2,sage)
        oval(17,5,10,4,sage)
    elif name=="shoot":
        poly([(5,26),(17,4),(26,26)],moss)
        for i in range(3): line([(9+i*2,24-i*5),(21-i*2,19-i*5)],sage,3)
    elif name=="leaf":
        poly([(6,23),(10,12),(27,4),(23,17)],sage)
        line([(4,27),(20,12)],moss)
    elif name=="bed":
        for x in (4,24): rect(x,6,4,21,wood)
        line([(7,8),(10,20),(22,20),(25,8)],sun)
        poly([(7,14),(16,19),(25,14),(21,23),(10,23)],moss)
    elif name=="bridge":
        for x in (4,24): rect(x,9,4,18,soil)
        for y in (10,18): line([(5,y),(15,y+4),(26,y)],wood,3)
    elif name=="barrel":
        for x in (9,14,19): line([(x,16),(2*x-14,x//3)],sage,4)
        rect(7,13,18,15,wood)
        for y in (15,23): rect(6,y,20,2,soil)
    elif name=="hut":
        for x in (6,22): rect(x,13,4,14,wood)
        poly([(3,15),(16,4),(28,15)],moss)
        rect(4,22,24,4,soil)
    elif name=="tower":
        for x in (7,20): rect(x,4,4,24,moss)
        for i in range(2): rect(4+i*7,18-i*10,16,4,wood)
    elif name=="paw":
        oval(8,14,16,13,fur)
        for x in (4,11,18,25): oval(x-1,7+abs(15-x)//3,5,6,fur)
    else:
        oval(5,5,22,22,red)
        rect(5,14,22,4,sun)
        oval(9,8,5,4,cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["pandachew."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["bamboo","panda","refuge",name],
        theme=["bamboo","panda"], file=f"portable/pandachew/{name}.png",
        preview=f"portable/pandachew/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pandachew.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




nibble=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    chew(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'panda.png').tobytes()
    unique.add(cell.tobytes())
    nibble.paste(cell,(32*frame,0))
assert len(unique)==8
nibble.save(out/"nibble.png")
records["pandachew.panda"]["animations"]={"chew":dict(file="portable/pandachew/nibble.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"pandachew.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Panda Refuge Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pandachew-v0.1.0-contact-sheet.png")

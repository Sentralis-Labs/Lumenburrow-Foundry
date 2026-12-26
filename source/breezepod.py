"""Draw sixteen breezepod sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/breezepod")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["whale","narwhal","ray","jelly","bird","cloud","rainbow","gust","island","balloon","mail","goggles","feather","harp","fluke","compass"]):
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
    midnight,pool,ice,lilac,violet,bubble="#24244c","#2cc6cc","#c8fcff","#a599fc","#56438b","#e4649b"
    def whalelet(f):
        y=[0,-1,-2,-1,0,1,2,1][f]
        tail=[10,8,9,12,15,18,16,13][f]
        poly([(3,tail-3),(8,tail),(11,tail-4),(10,tail+2),(8,tail+3),(12,16+y),(14,22+y),(7,19+y),(5,tail+3)],violet)
        oval(8,9+y,21,16,violet)
        oval(11,15+y,17,10,ice)
        oval(10,9+y,19,11,lilac)
        oval(22,14+y,4,4,midnight)
        rect(23,14+y,1,1,ice)
        poly([(15,17+y),(16,20+y),(10,23-y),(11,18+y)],violet)
        for x in (13,16,19): rect(x,12+y,2,2,sun)
        oval(19,4+f%5,2,2,pool)
    if name=="whale": whalelet(0)
    elif name=="narwhal":
        poly([(10,14),(27,3),(20,17)],sun)
        oval(4,11,21,15,pool)
        oval(9,19,15,7,ice)
        oval(16,15,4,4,midnight)
        poly([(3,9),(10,17),(9,21),(3,17)],violet)
    elif name=="ray":
        poly([(2,6),(12,11),(16,7),(21,11),(29,6),(20,19),(16,22),(9,17)],bubble)
        line([(16,17),(16,24),(21,28)],violet)
        for x in (12,18): rect(x,12,3,3,midnight)
    elif name=="jelly":
        for x in (7,13,19,25): line([(x,14),(x-3,22),(x,28)],violet)
        oval(4,3,24,16,lilac)
        rect(4,11,24,6,bubble)
        for x in (10,19): rect(x,11,3,4,midnight)
    elif name=="bird":
        poly([(3,7),(12,13),(18,4),(21,14),(28,13),(17,23),(3,27),(11,17)],violet)
        poly([(7,9),(10,5),(18,16),(12,19)],pool)
        rect(21,15,3,2,ice)
    elif name=="cloud":
        oval(2,13,16,11,lilac)
        oval(10,6,15,18,lilac)
        oval(18,13,12,11,lilac)
        oval(13,8,9,6,ice)
    elif name=="rainbow":
        for i,c in enumerate((red,sun,pool,violet)):
            draw.arc((2+i*3,4+i*3,29-i*3,29-i*3),180,360,fill=c,width=3)
        for x in (2,22): oval(x,16,8,6,lilac)
    elif name=="gust":
        for x,y in ((17,5),(23,12),(14,20)):
            draw.arc((x-3,y,x+6,y+7),200,460,fill=violet,width=3)
            rect(3,y+5,x,3,violet)
    elif name=="island":
        poly([(4,13),(27,13),(20,25),(13,29)],violet)
        oval(3,8,26,10,sage)
        rect(13,4,3,11,wood)
        oval(7,3,14,9,moss)
    elif name=="balloon":
        for x in (11,19): rect(x,16,2,10,ink)
        oval(5,2,22,19,red)
        oval(11,2,10,19,sun)
        rect(10,23,12,6,wood)
    elif name=="mail":
        rect(7,11,22,15,violet)
        poly([(7,11),(18,22),(28,11)],lilac)
        for i in range(3): rect(3+i,6+4*i,13-i*3,3,pool)
    elif name=="goggles":
        rect(2,11,28,8,soil)
        for x in (3,17):
            oval(x,9,12,14,midnight)
            oval(x+2,11,8,9,pool)
            rect(x+4,12,4,3,ice)
    elif name=="feather":
        poly([(5,24),(6,14),(17,5),(27,3),(22,14),(15,16),(18,18)],pool)
        line([(4,28),(23,7)],violet)
    elif name=="harp":
        poly([(7,8),(25,4),(22,25),(14,28)],violet)
        for x in (10,14,18,22): rect(x,8,2,12,sun)
        line([(3,6),(14,9),(25,4)],wood,4)
    elif name=="fluke":
        poly([(3,4),(13,10),(16,17),(21,8),(28,4),(26,16),(19,21),(21,27),(10,27),(13,21),(5,16)],violet)
        for x in (8,21): rect(x,12,3,3,lilac)
    else:
        oval(4,3,24,25,midnight)
        oval(7,6,18,19,pool)
        poly([(9,22),(14,13),(23,8),(18,18)],red)
        oval(14,13,4,4,ice)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["breezepod."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["sky","whale","flight",name],
        theme=["sky","whale"], file=f"portable/breezepod/{name}.png",
        preview=f"portable/breezepod/{name}.png", version="0.1.0", style="pixel-art",
        source="source/breezepod.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




swim=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    whalelet(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'whale.png').tobytes()
    unique.add(cell.tobytes())
    swim.paste(cell,(32*frame,0))
assert len(unique)==8
swim.save(out/"swim.png")
records["breezepod.whale"]["animations"]={"whalelet":dict(file="portable/breezepod/swim.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"breezepod.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Sky Whale Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"breezepod-v0.1.0-contact-sheet.png")

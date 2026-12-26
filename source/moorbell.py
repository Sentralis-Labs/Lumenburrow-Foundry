"""Draw sixteen moorbell sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/moorbell")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["cow","calf","byre","wall","gate","bale","thistle","trough","crook","boot","bell","pail","comb","earmark","heather","hills"]):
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
    peat,ginger,oat,denim,loch="#502c32","#dc692e","#efb761","#354263","#2599aa"
    def nibble(f):
        y=(0,1,2,3,4,3,2,1)[f]
        for x in (6,12,19,24):
            rect(x,17,3,10,peat)
        oval(4,6,22,16,wood)
        rect(5,10,15,8,ginger)
        for x in range(5,19,3): rect(x,17,2,4+x%3,ginger)
        line([(6,10),(3,12+f%4),(3,17+f%4)],peat)
        rect(16,9+y,12,12,peat)
        for x in (13,26): rect(x,6+y,3,6,oat)
        rect(14,10+y,15,4,ginger)
        for x in range(16,28,4): rect(x,13+y,2,3,ginger)
        for x in (18,25): rect(x,15+y,2,2,ink)
        oval(17,18+y,11,6,oat)
        for x in (19,24): rect(x,20+y,2,2,peat)
        line([(21,27),(17+f%3,24)],moss)
        line([(22,27),(26,23+f%2)],sage)
    if name=="cow": nibble(0)
    elif name=="calf":
        rect(8,18,16,10,wood)
        oval(3,7,26,9,ginger)
        oval(7,3,18,21,oat)
        rect(9,8,12,4,ginger)
        for x in (10,20): rect(x,13,3,3,ink)
        oval(10,17,12,6,cream)
        rect(14,24,4,5,sun)
    elif name=="byre":
        rect(5,13,22,15,wood)
        rect(10,16,12,12,peat)
        poly([(2,14),(15,3),(29,14)],moss)
        rect(6,12,19,4,sage)
        rect(13,8,5,5,cream)
    elif name=="wall":
        rect(3,8,26,18,denim)
        for j in range(3):
            for i in range(3): rect(4+i*8,10+j*5,7,4,plum if (i+j)%2 else wood)
        rect(3,6,26,5,moss)
        rect(6,5,9,4,sage)
    elif name=="gate":
        for x in (4,24): rect(x,5,4,23,peat)
        for y in (8,15,22): rect(6,y,20,3,wood)
        line([(7,23),(24,10)],oat,3)
    elif name=="bale":
        oval(9,5,20,20,wood)
        rect(12,5,10,20,oat)
        oval(3,7,19,20,sun)
        oval(6,10,13,14,wood)
        oval(9,12,9,10,oat)
        rect(11,15,4,4,wood)
    elif name=="thistle":
        rect(14,11,3,18,moss)
        for x in (4,20): poly([(x,14),(x+8,20),(15,27),(10,24)],sage)
        oval(9,6,14,11,moss)
        for x in range(10,22,3): rect(x,3+x%2,3,6,plum if x%2 else pink)
    elif name=="trough":
        rect(4,10,24,14,peat)
        rect(3,14,26,10,wood)
        rect(6,11,20,5,loch)
        rect(9,12,8,2,sky)
        for x in (7,21): rect(x,19,4,9,peat)
    elif name=="crook":
        draw.arc((11,3,25,17),150,370,fill=wood,width=4)
        line([(12,11),(7,28)],peat,4)
        rect(9,13,5,5,oat)
    elif name=="boot":
        rect(6,4,12,22,moss)
        rect(4,4,16,5,sage)
        oval(8,17,20,10,moss)
        rect(5,25,23,4,peat)
    elif name=="bell":
        draw.arc((4,3,27,23),0,180,fill=peat,width=4)
        oval(13,23,6,6,wood)
        poly([(11,14),(20,14),(24,26),(7,26)],sun)
        rect(10,20,6,2,cream)
    elif name=="pail":
        draw.arc((5,3,26,23),180,360,fill=peat,width=3)
        poly([(4,12),(27,12),(23,27),(8,27)],denim)
        oval(4,10,24,7,loch)
        oval(7,11,18,4,cream)
        rect(10,18,3,7,sky)
    elif name=="comb":
        rect(3,8,26,7,wood)
        rect(8,4,16,7,peat)
        for i in range(6): rect(4+i*4,15,3,10+i%2,denim)
    elif name=="earmark":
        poly([(11,4),(20,4),(27,13),(27,26),(5,26),(5,13)],sun)
        oval(13,6,6,6,peat)
        for x in (9,13,17,20): rect(x,15,2,8,peat)
    elif name=="heather":
        for x,y in ((6,10),(15,4),(24,8)):
            line([(15,28),(x,y)],moss,3)
            for i in range(3): oval(x-3+i%2,y+i*3,6,5,plum if i%2 else pink)
    else:
        poly([(2,24),(11,6),(17,13),(21,9),(29,24)],denim)
        poly([(2,24),(9,17),(19,22),(25,16),(29,24)],moss)
        rect(2,24,28,4,sage)
        oval(20,3,8,8,sun)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["moorbell."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["highland","croft","pasture",name],
        theme=["highland","croft"], file=f"portable/moorbell/{name}.png",
        preview=f"portable/moorbell/{name}.png", version="0.1.0", style="pixel-art",
        source="source/moorbell.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




graze=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    nibble(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'cow.png').tobytes()
    unique.add(cell.tobytes())
    graze.paste(cell,(32*frame,0))
assert len(unique)==8
graze.save(out/"graze.png")
records["moorbell.cow"]["animations"]={"nibble":dict(file="portable/moorbell/graze.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"moorbell.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Highland Pasture Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"moorbell-v0.1.0-contact-sheet.png")

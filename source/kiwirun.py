"""Draw sixteen kiwirun sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/kiwirun")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["belt","slice","vine","arch","cordon","seedling","platform","crate","scale","sorter","paper","carton","cart","tag","clip","fruit"]):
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
    iron,steel,lime="#243949","#5d8891","#bddc58"
    def sortfruit(f):
        rect(4,16,24,6,iron)
        for x in (6,22): rect(x,21,4,6,steel)
        for i in range(5): oval(5+5*i,17,3,3,cream)
        for i in range(2):
            x=4+(f*2+8*i)%16
            oval(x,9,7,8,wood if i else soil)
            rect(x+2,10,3,2,sun)
    if name=="belt": sortfruit(0)
    elif name=="slice":
        oval(4,4,24,24,soil)
        oval(6,6,20,20,lime)
        oval(13,12,6,8,cream)
        for x in (10,20):
            for y in (10,15,20): rect(x,y,2,2,ink)
    elif name=="vine":
        line([(8,27),(17,7),(26,5)],wood,4)
        oval(4,4,14,11,moss)
        oval(16,11,12,15,wood)
        rect(19,14,3,5,sun)
    elif name=="arch":
        for x in (6,23): rect(x,7,4,21,wood)
        rect(3,7,26,4,soil)
        for x in (5,14,21):
            oval(x,5,8,7,sage)
            oval(x,11,5,6,wood)
    elif name=="cordon":
        for x in (5,24): rect(x,7,3,20,soil)
        for y in (10,19): rect(5,y,21,2,steel)
        line([(15,26),(15,18),(21,11)],moss,3)
        oval(9,8,9,9,sage)
    elif name=="seedling":
        rect(14,11,4,10,moss)
        oval(5,5,12,9,sage)
        oval(16,4,10,8,moss)
        poly([(6,17),(26,17),(22,27),(10,27)],wood)
        rect(6,16,20,4,soil)
    elif name=="platform":
        rect(4,7,24,4,soil)
        for x in (5,24): rect(x,10,3,16,wood)
        for i in range(3): rect(6+2*i,15+4*i,20-4*i,3,wood)
    elif name=="crate":
        rect(3,9,26,17,wood)
        for x in (5,13,21): oval(x,6,6,9,soil)
        for y in (15,21): rect(4,y,24,3,soil)
    elif name=="scale":
        rect(14,13,4,13,iron)
        oval(7,3,18,18,steel)
        oval(10,6,12,12,cream)
        line([(16,13),(20,8)],red,2)
        rect(4,23,24,4,steel)
    elif name=="sorter":
        rect(3,7,26,8,steel)
        for i in range(3):
            oval(5+8*i,8,4+i,4+i,iron)
            rect(4+8*i,16,7,10,[sage,sun,red][i])
    elif name=="paper":
        rect(8,9,17,18,cream)
        rect(5,6,20,9,wood)
        oval(17,6,11,9,sun)
        oval(20,8,5,5,soil)
        rect(10,20,13,2,red)
    elif name=="carton":
        rect(4,7,24,19,wood)
        rect(13,7,6,19,sun)
        rect(6,15,8,6,cream)
        rect(7,17,6,2,ink)
    elif name=="cart":
        line([(4,5),(9,5),(9,21),(27,21)],iron,3)
        rect(12,10,14,10,wood)
        for x in (8,21): oval(x,22,6,6,steel)
    elif name=="tag":
        poly([(3,12),(13,4),(27,18),(18,27)],red)
        oval(10,9,5,5,cream)
        line([(13,19),(19,13)],cream)
    elif name=="clip":
        for s in (-1,1):
            line([(16+s*9,5),(16,16),(16-s*5,24)],steel,3)
            oval(13-s*6,20,7,8,red)
        oval(13,13,6,6,iron)
    else:
        oval(6,4,20,24,soil)
        oval(8,6,16,19,wood)
        oval(11,8,6,8,sun)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["kiwirun."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["kiwi","harvest","orchard",name],
        theme=["kiwi","harvest"], file=f"portable/kiwirun/{name}.png",
        preview=f"portable/kiwirun/{name}.png", version="0.1.0", style="pixel-art",
        source="source/kiwirun.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




rolling=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    sortfruit(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'belt.png').tobytes()
    unique.add(cell.tobytes())
    rolling.paste(cell,(32*frame,0))
assert len(unique)==8
rolling.save(out/"rolling.png")
records["kiwirun.belt"]["animations"]={"sortfruit":dict(file="portable/kiwirun/rolling.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"kiwirun.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Kiwi Harvest Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"kiwirun-v0.1.0-contact-sheet.png")

"""Draw sixteen sporepop sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/sporepop")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["bloom","fan","tendril","bell","rosette","bulbs","horn","spores","skitter","snail","glider","grazer","hopper","sentinel","egg","specimen"]):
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
    violet,lilac,sea,mint,rose="#6744a4","#ad82ed","#24bcb2","#a2f8ce","#ef5285"
    def sprout(f):
        d=[0,2,5,7,8,7,5,2][f]
        rect(14,13,4,15,teal)
        poly([(15,26),(5,22),(4,17),(11,18)],sea)
        poly([(17,24),(22,18),(27,18),(25,23)],mint)
        oval(12,10-d//2,8,10,sun)
        for x in (11-d,14+d):
            line([(15,18),(x+3,15+d//2)],berry,3)
            oval(x,7+d//2,7,12,rose)
            rect(x+2,9+d//2,3,4,pink)
        for j in range(3):
            rect(8+j*6+(f//4),2+(2*j+7-f)%8,2,2,cream)
    if name=="bloom": sprout(0)
    elif name=="fan":
        for i in range(-2,3):
            x,y=16+i*5,6+i*i*2
            line([(16,26),(x,y)],teal,3)
            oval(x-3,y-3,6,8,violet)
            rect(x-1,y,3,3,sun)
        oval(10,23,12,6,sea)
    elif name=="tendril":
        line([(11,27),(6,15),(10,7),(20,5),(26,11),(23,18),(16,18)],sea,5)
        oval(11,14,9,8,rose)
        rect(13,16,4,3,sun)
    elif name=="bell":
        line([(16,28),(16,8),(7,5),(7,11)],teal,3)
        line([(16,13),(24,9),(24,14)],sea,3)
        for x,y in [(7,10),(24,13)]:
            oval(x-2,y+7,5,6,sun)
            poly([(x-2,y),(x+2,y),(x+5,y+9),(x-5,y+9)],rose)
            rect(x-2,y+2,3,5,pink)
    elif name=="rosette":
        for x,y in [(11,3),(19,8),(18,17),(11,20),(4,15),(3,7)]:
            oval(x,y,10,10,rose)
            oval(x+2,y+2,5,5,pink)
        oval(10,10,12,12,sun)
        rect(13,12,5,4,cream)
    elif name=="bulbs":
        for x,h in [(10,22),(3,14),(18,11)]:
            oval(x,27-h,11,h,violet)
            rect(x+2,29-h,7,4,rose)
            rect(x+4,25-h,3,4,sun)
            rect(x+2,34-h,2,4,lilac)
    elif name=="horn":
        poly([(3,9),(29,9),(18,19),(20,28),(12,28),(14,19)],sea)
        oval(3,5,26,10,rose)
        oval(6,7,20,6,berry)
        for x in (10,15,20): rect(x,3+x%3,2,6,sun)
    elif name=="spores":
        for x,y,w in [(4,6,8),(19,3,6),(12,14,14),(5,22,4),(25,11,4)]:
            oval(x,y,w,w,violet)
            oval(x+1,y+1,w//2,w//2,mint)
    elif name=="skitter":
        for y in (9,16,23):
            line([(4,y+3),(7,y-2),(24,y-2),(27,y+3)],violet,3)
        oval(8,5,16,22,lilac)
        rect(11,10,10,3,rose)
        for x in (10,18): oval(x,17,5,6,ink)
    elif name=="snail":
        oval(3,4,19,20,rose)
        oval(6,7,13,13,sun)
        oval(10,10,7,8,berry)
        rect(13,13,6,3,rose)
        oval(4,21,23,7,sea)
        for x in (21,26):
            rect(x,14,2,11,teal)
            oval(x-1,11,5,5,cream)
            rect(x+1,13,2,2,ink)
    elif name=="glider":
        for x in (3,19):
            oval(x,5,10,14,sea)
            oval(x+2,8,5,6,mint)
            oval(x+1,18,9,9,violet)
        oval(12,8,8,19,rose)
        for x in (13,17): rect(x,11,2,4,ink)
    elif name=="grazer":
        for x in (8,17): rect(x,20,3,9,teal)
        oval(4,14,18,10,sea)
        line([(18,19),(21,8)],mint,5)
        oval(16,5,13,9,sea)
        rect(23,8,3,3,ink)
        for x in (16,22): oval(x,2,4,4,sun)
        for x in (9,14): rect(x,15,2,5,mint)
    elif name=="hopper":
        for x in (6,19):
            oval(x,3,7,15,rose)
            rect(x+2,5,3,6,sun)
            oval(x-2,20,11,8,berry)
        oval(7,11,18,16,pink)
        for x in (10,19): rect(x,16,3,4,ink)
        rect(14,21,4,2,berry)
    elif name=="sentinel":
        for x in (5,16,27):
            line([(16,16),(x,27)],teal,3)
            oval(x-2,25,5,4,sea)
            line([(16,14),(x,5)],berry)
            oval(x-2,3,5,4,sun)
        oval(6,8,20,15,violet)
        oval(10,10,12,11,cream)
        oval(14,11,6,8,ink)
    elif name=="egg":
        poly([(5,20),(10,7),(16,3),(23,8),(27,22),(22,28),(10,28)],lilac)
        for x,y in [(12,10),(18,16),(9,20)]: oval(x,y,6,6,violet)
        rect(16,7,3,5,mint)
    else:
        oval(5,3,22,20,mint)
        oval(8,6,16,15,teal)
        line([(16,19),(16,12),(21,10)],sea,3)
        oval(10,8,6,6,rose)
        rect(6,22,20,5,violet)
        rect(10,27,12,2,ink)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["sporepop."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["alien","garden","wildlife",name],
        theme=["alien","garden"], file=f"portable/sporepop/{name}.png",
        preview=f"portable/sporepop/{name}.png", version="0.1.0", style="pixel-art",
        source="source/sporepop.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




opening=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    sprout(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'bloom.png').tobytes()
    unique.add(cell.tobytes())
    opening.paste(cell,(32*frame,0))
assert len(unique)==8
opening.save(out/"opening.png")
records["sporepop.bloom"]["animations"]={"sprout":dict(file="portable/sporepop/opening.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"sporepop.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Alien Garden Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"sporepop-v0.1.0-contact-sheet.png")

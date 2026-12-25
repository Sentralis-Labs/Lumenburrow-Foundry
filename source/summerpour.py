"""Draw sixteen summerpour sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/summerpour")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["glass","lemon","slice","grove","tile","gate","stand","press","ice","board","jar","crate","mint","sugar","bottle","zest"]):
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
    sky,blue,gold,peel="#61d7ec","#2460ad","#ffdc26","#dc771d"
    def pour(f):
        rect(4,4,19,5,blue)
        rect(5,7,5,6,blue)
        rect(17,7,5,4,blue)
        poly([(11,15),(28,15),(25,28),(14,28)],blue)
        rect(14,17,11,4,sky)
        h=[1,2,4,5,6,6,4,2][f]
        rect(16,26-h,8,h,gold)
        y=[10,10,10,10,12,15,19,22][f]
        rect(18,y,3,min(4+f*3,26-h-y),sun)
        rect(8,3,8,3,red)
    if name=="glass": pour(0)
    elif name=="lemon":
        poly([(3,21),(8,9),(20,6),(28,11),(25,23),(13,27)],peel)
        oval(6,9,19,15,gold)
        oval(17,4,12,6,moss)
        rect(10,12,5,3,cream)
    elif name=="slice":
        oval(4,4,24,24,peel)
        oval(6,6,20,20,gold)
        for p in [(6,16),(11,8),(21,8),(26,16),(21,24),(11,24)]: line([(16,16),p],cream)
    elif name=="grove":
        rect(14,14,5,14,soil)
        for x,y,c in [(3,10,teal),(14,10,moss),(9,4,sage)]:
            oval(x,y,15,13,c)
            oval(x+4,y+7,6,5,gold)
    elif name=="tile":
        for i in range(4):
            rect(4+i*5,21-i*5,6,7+5*i,wood)
            rect(4+i*5,20-i*5,6,3,blue)
        rect(5,25,22,3,soil)
    elif name=="gate":
        rect(3,18,26,8,sky)
        rect(3,24,26,4,wood)
        for x in (9,20): rect(x,9,3,17,soil)
        rect(8,9,16,3,wood)
        rect(14,6,4,12,teal)
        rect(10,4,12,3,blue)
    elif name=="stand":
        for x in (6,23): rect(x,8,3,17,soil)
        rect(5,18,22,10,blue)
        for i in range(6): rect(4+i*4,5,4,8,blue if i%2 else cream)
        oval(12,19,8,8,gold)
    elif name=="press":
        rect(4,24,23,4,blue)
        rect(7,8,4,18,soil)
        line([(6,11),(25,5)],wood,4)
        rect(17,7,3,6,ink)
        oval(14,13,10,8,gold)
        rect(9,18,17,3,blue)
    elif name=="ice":
        poly([(4,10),(18,4),(27,10),(27,23),(14,28),(4,23)],blue)
        poly([(6,11),(18,6),(25,11),(14,16)],cream)
        poly([(6,13),(13,17),(13,25),(6,21)],sky)
    elif name=="board":
        rect(7,5,18,23,wood)
        rect(9,7,14,16,teal)
        oval(12,9,8,7,gold)
        rect(11,18,10,2,cream)
    elif name=="jar":
        rect(8,7,16,17,peel)
        rect(10,8,12,14,gold)
        rect(6,5,20,4,blue)
        rect(12,23,8,4,soil)
        rect(17,16,11,3,teal)
        rect(23,13,4,8,teal)
    elif name=="crate":
        rect(4,13,24,13,soil)
        for x in (5,12,19): oval(x,7,8,10,gold)
        for y in (15,21): rect(3,y,26,4,wood)
    elif name=="mint":
        oval(3,7,12,14,moss)
        oval(14,4,14,16,sage)
        line([(21,11),(13,25),(8,13)],teal,3)
    elif name=="sugar":
        poly([(10,4),(22,4),(20,10),(26,23),(23,27),(7,27),(5,21),(12,10)],wood)
        rect(10,8,12,4,blue)
        oval(10,15,12,10,cream)
    elif name=="bottle":
        rect(12,4,8,9,teal)
        rect(8,12,16,16,moss)
        rect(9,17,14,7,gold)
        rect(11,4,10,3,red)
    else:
        oval(4,5,21,14,peel)
        oval(6,7,17,10,gold)
        for i in range(3): line([(11+i*5,18),(9+i*5,25)],sun,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["summerpour."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["lemon","fair","citrus",name],
        theme=["lemon","fair"], file=f"portable/summerpour/{name}.png",
        preview=f"portable/summerpour/{name}.png", version="0.1.0", style="pixel-art",
        source="source/summerpour.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




fill=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    pour(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'glass.png').tobytes()
    unique.add(cell.tobytes())
    fill.paste(cell,(32*frame,0))
assert len(unique)==8
fill.save(out/"fill.png")
records["summerpour.glass"]["animations"]={"pour":dict(file="portable/summerpour/fill.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"summerpour.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Lemon Fair Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"summerpour-v0.1.0-contact-sheet.png")

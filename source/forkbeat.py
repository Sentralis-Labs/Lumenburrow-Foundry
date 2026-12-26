"""Draw sixteen forkbeat sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/forkbeat")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["forklift","pallet","jack","carrier","rollers","scissor","tote","drums","pipes","boards","cartons","scanner","barcode","helmet","vest","manifest"]):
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
    dark,steel,glass,orange,boxboard,tag,stripe="#222739","#6d7a90","#5cb9bf","#ff9d32","#c07d49","#fff1cd","#d83f37"
    def hoist(f):
        h=[0,2,5,9,12,10,6,3][f]
        rect(4,15,13,8,orange)
        rect(6,7,2,11,dark)
        rect(5,6,12,2,dark)
        rect(16,4,2,21,steel)
        rect(17,23-h,12,2,dark)
        rect(19,14-h,9,9,boxboard)
        rect(22,14-h,3,4,tag)
        for x in (4,12):
            oval(x,21,7,7,dark)
            oval(x+2,23,3,3,steel)
    if name=="forklift":hoist(0)
    elif name=="pallet":
        for x in (4,14,24):rect(x,9,4,17,wood)
        for y in (6,11,16,21):rect(3,y,26,3,boxboard)
    elif name=="jack":
        line([(5,4),(10,22),(28,22)],stripe,3)
        rect(3,4,9,3,dark)
        for x in (6,22):oval(x,22,5,5,dark)
    elif name=="carrier":
        rect(4,14,24,10,orange)
        rect(6,11,20,4,steel)
        rect(9,16,14,5,dark)
        for x in (7,20):
            rect(x,24,4,3,dark)
            rect(x+3 if x<10 else x-3,17,3,2,glass)
    elif name=="rollers":
        for x in (6,23):rect(x,6,3,21,stripe)
        for y in range(7,27,4):rect(9,y,14,3,steel)
    elif name=="scissor":
        for a,b in [(7,24),(24,7)]:line([(a,10),(b,23)],orange,3)
        rect(5,7,22,4,stripe)
        rect(5,22,22,4,dark)
        for x in (5,24):rect(x,3,3,6,stripe)
    elif name=="tote":
        rect(12,3,8,3,stripe)
        rect(5,6,22,21,tag)
        for i in range(4):
            rect(6+6*i,6,2,21,steel)
            rect(5,6+6*i,22,2,steel)
        rect(13,20,6,6,dark)
    elif name=="drums":
        for x,y in [(4,5),(15,9)]:
            rect(x,y,13,18,teal)
            for j in (1,8,15):rect(x,y+j,13,2,steel)
            rect(x+3,y+4,3,2,glass)
    elif name=="pipes":
        for j in range(3):
            for i in range(3-j):
                x=3+9*i+4*j
                oval(x,20-8*j,8,8,steel)
                oval(x+2,22-8*j,4,4,dark)
    elif name=="boards":
        for j in range(4):
            rect(4,7+j*5,24,4,boxboard)
            rect(6,8+j*5,7,1,wood)
        for x in (9,21):rect(x,7,3,19,dark)
    elif name=="cartons":
        for x,y in ((4,16),(17,16),(10,4)):
            rect(x,y,11,11,boxboard)
            rect(x+4,y,3,4,tag)
            rect(x+1,y+7,4,2,dark)
    elif name=="scanner":
        line([(11,24),(16,14)],dark,6)
        rect(7,7,14,10,steel)
        rect(19,9,3,6,dark)
        for y in (8,12,16):line([(23,12),(27,y)],stripe)
    elif name=="barcode":
        rect(3,7,26,18,tag)
        for x in (5,7,8,11,12,15,19,21,22,23,26):rect(x,9,1,12+x%3,dark)
    elif name=="helmet":
        oval(6,7,20,20,orange)
        rect(3,19,26,5,sun)
        rect(13,6,5,12,sun)
    elif name=="vest":
        poly([(6,5),(11,5),(16,14),(21,5),(26,5),(28,27),(4,27)],orange)
        for y in (16,22):rect(6,y,20,3,tag)
        rect(15,13,2,14,dark)
    else:
        rect(5,4,22,24,steel)
        rect(7,6,18,20,tag)
        rect(11,3,10,5,dark)
        for j in range(3):
            rect(10,11+j*5,3,3,teal)
            rect(15,11+j*5,7,2,dark)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["forkbeat."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["warehouse","logistics","freight",name],
        theme=["warehouse","logistics"], file=f"portable/forkbeat/{name}.png",
        preview=f"portable/forkbeat/{name}.png", version="0.1.0", style="pixel-art",
        source="source/forkbeat.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




hoisting=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    hoist(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'forklift.png').tobytes()
    unique.add(cell.tobytes())
    hoisting.paste(cell,(32*frame,0))
assert len(unique)==8
hoisting.save(out/"hoisting.png")
records["forkbeat.forklift"]["animations"]={"hoist":dict(file="portable/forkbeat/hoisting.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"forkbeat.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Warehouse Logistics Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"forkbeat-v0.1.0-contact-sheet.png")

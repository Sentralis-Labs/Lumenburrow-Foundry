"""Draw sixteen liftlight sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/liftlight")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["lift","wall","corner","shade","entry","vents","roof","desk","gate","directory","kiosk","seat","badge","camera","briefcase","intercom"]):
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
    steel,glass,slate,ivory,blue="#879aab","#74c2ca","#23394d","#fff8dc","#276487"
    def arrive(f):
        gap=[0,0,1,3,5,7,6,3][f]
        rect(4,4,24,24,slate)
        rect(7,11,18,16,ivory)
        for x in (7,17+gap):
            rect(x,11,8-gap,16,glass)
            rect(x,22,8-gap,3,blue)
        line([(13,8),(16,5),(19,8)],sun if f==0 else sage)
    if name=="lift": arrive(0)
    elif name=="wall":
        rect(4,4,24,24,slate)
        for x in (6,13,20):
            rect(x,6,6,16,glass)
            rect(x,8,6,2,ivory)
            rect(x,23,6,3,blue)
    elif name=="corner":
        poly([(4,8),(14,4),(27,9),(27,28),(14,23),(4,27)],blue)
        poly([(4,8),(14,4),(14,23),(4,27)],glass)
        line([(4,15),(14,11),(27,16)],slate)
        rect(14,4,2,20,slate)
    elif name=="shade":
        rect(6,5,20,23,blue)
        rect(14,9,4,19,slate)
        for i in range(3): rect(3+i,7+3*i,26-i*2,2,steel)
    elif name=="entry":
        rect(4,7,6,21,blue)
        rect(22,7,6,21,blue)
        rect(3,6,26,6,steel)
        rect(4,10,24,2,sun)
        for x in (9,22): rect(x,12,2,16,glass)
    elif name=="vents":
        rect(4,4,24,24,slate)
        for i in range(6):
            for x in (6,17): rect(x,7+i*3,9,2,steel)
    elif name=="roof":
        rect(3,14,26,12,blue)
        rect(3,12,26,4,slate)
        for x in (5,22): rect(x,7,5,6,sun)
        for x in (6,13,20): rect(x,17,6,7,glass)
    elif name=="desk":
        for x in (6,17):
            rect(x,7,9,6,slate)
            rect(x+3,12,3,6,steel)
        rect(3,17,26,10,soil)
        for x in range(4,28,4): rect(x,17,2,10,wood)
    elif name=="gate":
        rect(8,9,17,9,glass)
        for x in (4,22):
            rect(x,8,6,19,steel)
            rect(x,10,6,3,sage)
    elif name=="directory":
        rect(7,4,18,24,slate)
        for y in range(6,26,4):
            rect(9,y,3,3,glass)
            rect(13,y,10,3,ivory)
    elif name=="kiosk":
        rect(10,8,12,19,steel)
        rect(7,5,18,12,slate)
        rect(9,7,14,8,blue)
        rect(11,11,9,2,glass)
        rect(11,19,10,5,slate)
        rect(13,21,6,4,ivory)
    elif name=="seat":
        rect(4,17,24,6,wood)
        for x in (5,13,21):
            rect(x,8,7,10,blue)
            rect(x,17,7,4,glass)
        for x in (6,23): rect(x,22,3,5,steel)
    elif name=="badge":
        line([(11,4),(16,12),(21,4)],teal,3)
        rect(7,10,18,18,blue)
        oval(12,13,8,8,ivory)
        rect(10,22,12,3,glass)
    elif name=="camera":
        rect(12,16,6,10,steel)
        rect(6,24,18,3,slate)
        rect(4,7,24,13,blue)
        oval(16,8,11,11,slate)
        oval(19,11,5,5,glass)
    elif name=="briefcase":
        rect(11,5,10,8,soil)
        rect(5,11,22,15,wood)
        rect(5,16,22,3,soil)
        rect(14,15,4,6,sun)
    else:
        rect(4,8,24,16,slate)
        rect(7,10,18,5,glass)
        for i in range(4): rect(7+i*4,18,2,4,steel)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["liftlight."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["office","tower","city",name],
        theme=["office","tower"], file=f"portable/liftlight/{name}.png",
        preview=f"portable/liftlight/{name}.png", version="0.1.0", style="pixel-art",
        source="source/liftlight.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




arrival=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    arrive(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'lift.png').tobytes()
    unique.add(cell.tobytes())
    arrival.paste(cell,(32*frame,0))
assert len(unique)==8
arrival.save(out/"arrival.png")
records["liftlight.lift"]["animations"]={"arrive":dict(file="portable/liftlight/arrival.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"liftlight.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Office Tower Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"liftlight-v0.1.0-contact-sheet.png")

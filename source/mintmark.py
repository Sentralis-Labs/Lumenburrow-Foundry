"""Draw sixteen mintmark sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/mintmark")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["hammer","token","ingot","tongs","stamps","weigh","coffer","tally","scale","stack","ledger","seal","guard","lock","purse","till"]):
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
    def coin(x,y):
        oval(x-5,y-5,11,11,wood)
        oval(x-5,y-6,11,10,sun)
        rect(x-2,y-3,5,5,soil)
        rect(x-1,y-2,3,3,cream)
    def strike(f):
        rect(7,21,18,6,wood)
        rect(5,19,22,4,teal)
        rect(11,17,10,2,sun)
        y=[4,6,8,11,11,9,7,5][f]
        rect(14,3,4,y,wood)
        rect(8,y,16,6,teal)
        rect(8,y,16,2,cream)
        rect(11,y+4,10,2,wood)
        if f in (3,4,5):
            for s in (-1,1):
                x=16+s*(5+f)
                line([(x,17),(x+s*3,17-f)],sun)
    if name=="hammer": strike(0)
    elif name=="token":
        oval(4,5,24,23,wood)
        oval(4,4,24,21,sun)
        poly([(16,6),(24,14),(16,22),(8,14)],soil)
        rect(14,11,5,6,cream)
    elif name=="ingot":
        poly([(3,19),(8,9),(24,9),(29,19),(24,24),(6,24)],wood)
        poly([(3,19),(8,9),(24,9),(27,19)],sun)
        rect(9,10,14,4,cream)
    elif name=="tongs":
        for s in (-1,1):
            line([(16+8*s,27),(16-6*s,11),(16-5*s,5)],sage,3)
        oval(14,14,5,5,wood)
    elif name=="stamps":
        for x,y in [(4,11),(13,5),(21,9)]:
            rect(x,y,7,17,teal)
            rect(x,y+1,3,15,moss)
            rect(x-1,y,9,5,sun)
            rect(x+2,y+1,3,3,ink)
    elif name=="weigh":
        rect(15,4,3,21,wood)
        rect(10,24,13,3,soil)
        rect(5,7,22,3,sun)
        for x in (7,24):
            line([(x-4,18),(x,8),(x+4,18)],wood,1)
            oval(x-5,16,11,5,sun)
    elif name=="coffer":
        rect(4,9,24,18,soil)
        rect(4,7,24,10,wood)
        for x in (7,22): rect(x,7,3,20,teal)
        rect(13,14,6,7,sun)
        rect(15,16,2,3,soil)
    elif name=="tally":
        poly([(6,7),(12,4),(25,24),(19,28)],wood)
        for i in range(4): line([(10+3*i,10+4*i),(14+3*i,7+4*i)],cream)
    elif name=="scale":
        oval(5,6,22,22,teal)
        oval(8,9,16,16,cream)
        line([(16,17),(21,13)],red,3)
        rect(4,5,24,4,wood)
    elif name=="stack":
        for y in (21,16,11,6):
            rect(7,y,18,5,wood)
            rect(6,y,20,3,sun)
            rect(10,y,4,3,cream)
    elif name=="ledger":
        rect(6,5,20,23,soil)
        rect(5,4,19,22,teal)
        rect(7,4,3,22,moss)
        for y in (10,14,18): rect(12,y,10,2,sun)
    elif name=="seal":
        poly([(9,12),(15,15),(11,28),(8,25),(4,27)],berry)
        oval(7,4,19,18,red)
        coin(16,13)
    elif name=="guard":
        rect(5,4,22,23,soil)
        rect(7,6,18,19,ink)
        for x in (9,15,21): rect(x,6,2,19,sun)
        rect(6,17,20,3,wood)
    elif name=="lock":
        oval(8,4,16,18,teal)
        oval(11,7,10,12,ink)
        rect(6,13,20,14,sun)
        oval(13,16,6,6,soil)
        rect(15,20,2,5,soil)
    elif name=="purse":
        oval(5,10,22,18,red)
        rect(11,5,11,5,berry)
        rect(9,9,15,3,soil)
        coin(16,20)
    else:
        rect(5,12,22,14,wood)
        for x in (8,16,24): oval(x-4,6,8,13,sun)
        rect(4,15,24,4,soil)
        rect(8,21,16,3,cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["mintmark."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["medieval","mint","trade",name],
        theme=["medieval","craft"], file=f"portable/mintmark/{name}.png",
        preview=f"portable/mintmark/{name}.png", version="0.1.0", style="pixel-art",
        source="source/mintmark.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




stamp=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    strike(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'hammer.png').tobytes()
    unique.add(cell.tobytes())
    stamp.paste(cell,(32*frame,0))
assert len(unique)==8
stamp.save(out/"stamp.png")
records["mintmark.hammer"]["animations"]={"strike":dict(file="portable/mintmark/stamp.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"mintmark.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Royal Mint Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"mintmark-v0.1.0-contact-sheet.png")

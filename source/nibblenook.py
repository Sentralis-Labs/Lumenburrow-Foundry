"""Draw sixteen nibblenook sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/nibblenook")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["mouse","baker","smith","tailor","clerk","spool","cup","acorn","thimble","cellar","gate","pin","wheel","bread","berries","lantern"]):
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
    biscuit,chestnut,peach,button,leaf,berryred,shadow="#e5a465","#985434","#ffb695","#23897a","#8fbb43","#ca3852","#332239"
    def runmouse(f):
        phase=(0,2,3,2,0,-2,-3,-2)[f]
        y=(0,1,1,0,1,0,0,1)[f]
        line([(12,18),(6,22+phase),(3,17+phase)],pink,2)
        for s in (-1,1):
            x=15+s*4+phase*s
            line([(15+s*3,19),(x+1,23)],chestnut,2)
            rect(x,22+(s*phase>0),5,3,chestnut)
        oval(9,11+y,14,12,button)
        oval(13,7+y,14,12,biscuit)
        oval(11,4+y,9,9,biscuit)
        oval(13,6+y,5,5,peach)
        rect(22,10+y,2,3,shadow)
        rect(26,14+y,3,2,berryred)
        rect(17,16+y,6,2,sun)
    if name=="mouse": runmouse(0)
    elif name in ("baker","smith","tailor","clerk"):
        oval(8,15,16,13,{"baker":cream,"smith":soil,"tailor":button,"clerk":berryred}[name])
        for x in (4,19):
            oval(x,6,9,9,biscuit)
            oval(x+2,8,5,5,pink)
        oval(8,9,16,12,biscuit)
        for x in (11,19): rect(x,13,2,3,shadow)
        rect(15,16,3,2,berryred)
        if name=="baker":
            for x in (8,13,18): oval(x,3,7,8,cream)
            rect(7,21,18,5,biscuit)
        elif name=="smith":
            rect(25,12,3,16,chestnut)
            rect(22,8,8,6,teal)
        elif name=="tailor":
            line([(22,28),(26,6)],cream)
            oval(23,3,6,6,red)
            rect(6,19,6,8,berryred)
        else:
            rect(10,5,12,6,button)
            rect(9,19,15,10,soil)
            rect(10,20,13,8,cream)
            line([(10,20),(16,24),(22,20)],chestnut,1)
    elif name in ("spool","cup","acorn","thimble","cellar"):
        if name=="cup":
            oval(19,10,11,14,berryred)
            oval(21,13,6,8,cream)
            oval(4,7,20,21,peach)
            rect(3,6,22,6,berryred)
            rect(6,7,16,3,soil)
        elif name=="acorn":
            oval(5,8,22,21,biscuit)
            rect(15,3,3,6,chestnut)
            oval(3,6,26,11,soil)
            for x in (7,14,21): rect(x,10,4,3,wood)
        elif name=="spool":
            rect(7,7,18,18,button)
            for y in (10,14,18): rect(7,y,18,2,teal)
            for y in (4,24): rect(4,y,24,4,chestnut)
        elif name=="cellar":
            rect(4,10,24,18,sun)
            oval(4,5,24,11,biscuit)
            for x,y in ((8,9),(17,7),(21,17)): oval(x,y,5,4,chestnut)
        else:
            poly([(4,27),(8,6),(24,6),(28,27)],"#79919f")
            for x in (9,15,21): rect(x,9,3,3,teal)
            rect(3,24,26,4,button)
        oval(10,16,10,11,soil)
        rect(10,21,10,7,soil)
        rect(16,22,2,2,sun)
    elif name=="gate":
        for x in (5,23): rect(x,7,5,21,wood)
        rect(5,6,22,6,chestnut)
        for x in (3,19):
            oval(x,4,10,10,button)
            for j in (2,6): rect(x+j,8,2,2,cream)
    elif name=="pin":
        line([(5,27),(23,9)],"#97a3ac",3)
        oval(16,3,13,13,red)
        rect(19,5,4,3,cream)
    elif name=="wheel":
        oval(4,8,24,20,sun)
        oval(4,5,24,16,biscuit)
        for x,y in ((7,10),(16,7),(19,14),(13,21)): oval(x,y,5,4,chestnut)
    elif name=="bread":
        oval(3,8,26,17,chestnut)
        oval(3,6,26,15,biscuit)
        for x in (10,16,22): line([(x,9),(x-3,14)],cream,3)
    elif name=="berries":
        for x,y in ((4,16),(17,16),(11,10)): oval(x,y,11,11,berryred)
        oval(8,4,9,7,leaf)
        oval(16,3,9,7,button)
    else:
        oval(9,3,14,12,teal)
        oval(12,5,8,9,cream)
        rect(7,10,18,17,teal)
        rect(10,13,12,11,sun)
        rect(15,13,2,11,chestnut)
        rect(5,25,22,3,shadow)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["nibblenook."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["village","mouse","cozy",name],
        theme=["village","mouse"], file=f"portable/nibblenook/{name}.png",
        preview=f"portable/nibblenook/{name}.png", version="0.1.0", style="pixel-art",
        source="source/nibblenook.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




scurry=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    runmouse(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'mouse.png').tobytes()
    unique.add(cell.tobytes())
    scurry.paste(cell,(32*frame,0))
assert len(unique)==8
scurry.save(out/"scurry.png")
records["nibblenook.mouse"]["animations"]={"runmouse":dict(file="portable/nibblenook/scurry.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"nibblenook.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Mouse Village Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"nibblenook-v0.1.0-contact-sheet.png")

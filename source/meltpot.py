"""Draw sixteen meltpot sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/meltpot")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["cauldron","bridge","trail","arch","pillar","causeway","cupcake","crab","crawler","truffle","jelly","wafer","gum","twist","coin","sweet"]):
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
    fudge,caramel,vanilla,icing,grape,blue,jade="#632634","#d67531","#ffde99","#ff80ad","#8a40b9","#422769","#25d6be"
    def brew(f):
        rect(3,17,26,4,fudge)
        oval(6,12,20,17,blue)
        oval(6,11,20,9,grape)
        oval(7,12,18,6,caramel)
        for i in range(3):
            n=(f+3*i)%8
            w=3+n//3
            oval(9+5*i,14-n,w,w,sun)
            rect(10+5*i,15-n,1,1,cream)
        line([(18,14),(24,4)],cream,3)
        for y in (6,10): rect(25-y//2,y,3,2,red)
    def eyes(x,y):
        for d in (-4,3):
            rect(x+d,y,3,4,ink)
            rect(x+d+1,y,1,1,cream)
        rect(x,y+4,3,1,ink)
    if name=="cauldron": brew(0)
    elif name=="bridge":
        for y in (5,18):
            rect(3,y+6,26,5,caramel)
            rect(3,y+7,26,2,vanilla)
            rect(3,y,26,2,red)
            for x in (4,14,25):
                rect(x,y,2,7,fudge)
                oval(x-1,y-2,4,4,icing)
        rect(3,15,26,3,vanilla)
    elif name=="trail":
        rect(4,4,24,24,fudge)
        for i in range(3):
            for j in range(3):
                rect(5+i*8,5+j*8,6,6,wood)
                rect(5+i*8,5+j*8,6,2,caramel)
        oval(6,18,6,7,jade)
        oval(21,4,6,7,icing)
    elif name=="arch":
        for x in (5,22):
            rect(x,6,5,22,cream)
            for j in (8,14,20): rect(x,j,5,3,red)
            rect(x-1,25,7,4,fudge)
        rect(4,5,24,5,icing)
        oval(10,3,12,11,jade)
        oval(13,5,6,6,cream)
    elif name=="pillar":
        for x,h,c in ((12,23,grape),(4,16,jade),(20,13,icing)):
            rect(x,27-h,8,h,c)
            for i in (5,10): rect(x,27-i,8,2,vanilla)
            oval(x+1,25-h,6,6,sun)
        rect(3,26,26,3,fudge)
    elif name=="causeway":
        for i in range(6):
            rect(4+i*4,6,4,20,sun if i%2 else caramel)
        for x in (4,10,16,22):
            for y in (5,21): oval(x,y,6,6,grape if x%4 else pink)
    elif name=="cupcake":
        poly([(5,16),(27,16),(23,28),(9,28)],grape)
        for x in (11,16,21): rect(x,19,2,8,icing)
        oval(5,9,22,12,vanilla)
        oval(9,6,14,9,pink)
        oval(14,3,6,6,red)
        eyes(15,13)
    elif name=="crab":
        for x in (3,21):
            oval(x,6,8,9,red)
            rect(x+3,6,2,4,(0,0,0,0))
            for y in (16,21): line([(x+3,y+4),(16,y)],fudge,3)
        oval(6,12,20,12,icing)
        eyes(15,15)
    elif name=="crawler":
        for x,y,c in [(20,16,icing),(14,14,sun),(9,16,sage)]:
            rect(x+3,y+6,3,5,fudge)
            oval(x,y,9,9,c)
        for x in (5,14):
            rect(x,5,2,8,ink)
            oval(x-1,3,5,5,grape)
        oval(3,9,16,14,jade)
        eyes(10,13)
    elif name=="truffle":
        for x in (5,20):
            rect(x,22,7,6,fudge)
            rect(x,6,5,7,wood)
            oval(x-1,4,7,6,vanilla)
        oval(5,8,22,18,caramel)
        oval(8,7,16,6,cream)
        for x in (10,15,20): rect(x,8,2,3,red)
        eyes(15,14)
    elif name=="jelly":
        for x in (5,11,17,23): oval(x,20,6,9,grape)
        oval(5,7,22,18,jade)
        poly([(9,3),(14,7),(16,3),(19,7),(23,3),(21,11),(11,11)],sun)
        eyes(15,14)
    elif name=="wafer":
        for x in (7,19): rect(x,22,6,7,fudge)
        rect(6,6,20,18,caramel)
        rect(5,5,22,5,fudge)
        for x in (8,12,16,20): rect(x,18,2,6,vanilla)
        for x in (8,14,20): oval(x,3,4,4,icing)
        eyes(15,11)
    elif name=="gum":
        oval(5,6,22,21,red)
        rect(5,17,22,10,berry)
        oval(10,9,7,4,pink)
    elif name=="twist":
        line([(10,27),(10,10),(15,5),(22,6),(25,11)],red,6)
        for y in (10,16,22): rect(8,y,6,3,vanilla)
        rect(17,3,3,6,vanilla)
    elif name=="coin":
        oval(5,4,22,24,caramel)
        oval(6,5,20,20,sun)
        poly([(16,7),(23,16),(16,22),(9,16)],vanilla)
    else:
        poly([(3,9),(15,16),(3,23)],jade)
        poly([(29,9),(15,16),(29,23)],jade)
        oval(8,8,16,16,icing)
        rect(14,9,4,14,vanilla)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["meltpot."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["candy","cavern","dungeon",name],
        theme=["candy","cavern"], file=f"portable/meltpot/{name}.png",
        preview=f"portable/meltpot/{name}.png", version="0.1.0", style="pixel-art",
        source="source/meltpot.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




bubble=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    brew(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'cauldron.png').tobytes()
    unique.add(cell.tobytes())
    bubble.paste(cell,(32*frame,0))
assert len(unique)==8
bubble.save(out/"bubble.png")
records["meltpot.cauldron"]["animations"]={"brew":dict(file="portable/meltpot/bubble.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"meltpot.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Candy Cavern Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"meltpot-v0.1.0-contact-sheet.png")

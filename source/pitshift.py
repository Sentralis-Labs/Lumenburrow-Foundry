"""Draw sixteen pitshift sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pitshift")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["miner","marshal","drill","wedges","sieve","barrow","cage","hopper","sample","jack","cradle","flags","hoist","siren","chocks","wash"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,slate,ore,iron,rust="#251d36","#525277","#81e1ca","#93a3c7","#c06844"
    def line(points,c,width=2):
        draw.line(points,c,width=width)
    def wheel(x,y):
        oval(x,y,7,7,ink)
        rect(x+2,y+2,3,3,iron)
    def rock(x,y):
        poly([(x,y+4),(x+3,y),(x+7,y+1),(x+9,y+6),(x,y+6)],slate)
        rect(x+3,y+1,4,2,ore)
        rect(x+2,y+3,2,2,teal)
    def worker(f):
        rect(6,23,5,5,ink)
        rect(14,23,5,5,ink)
        line([(7,23),(11,19),(16,23)],slate,4)
        dx=[0,-1,-1,1,3,3,2,1][f]
        dy=[0,-1,-1,0,2,2,1,0][f]
        x,y=8+dx,7+dy
        line([(10,20),(x+3,y+5)],teal,7)
        rect(x,y,8,7,rust)
        rect(x+4,y+1,5,4,gold)
        rect(x+6,y+2,2,2,ink)
        rect(x-1,y-3,9,4,gold)
        rect(x-2,y-1,13,2,wood)
        rect(x+6,y-3,3,3,light)
        rock(20,21)
        a,b=[(24,8),(22,5),(20,3),(24,6),(26,15),(24,22),(25,17),(25,11)][f]
        u,v=[(3,2),(4,1),(3,0),(3,2),(1,4),(-2,4),(1,4),(3,2)][f]
        hx,hy=x+10,y+8
        line([(hx-2,hy+2),(a,b)],ink)
        line([(hx-2,hy+2),(a,b)],rust,1)
        line([(x+1,y+7),(hx,hy)],gold,3)
        rect(hx-1,hy-1,3,3,light)
        line([(a-u,b-v),(a,b-1),(a+u,b+v)],iron)
        rect(a+u-1,b+v,2,2,iron)
        rect(a-1,b-1,2,2,light)
        if f in (5,6):
            rect(27,17-(f-5)*5,2,2,ore)
            rect(20,19-(f-5)*3,2,2,light)
    if name=="miner":
        worker(0)
    elif name=="marshal":
        rect(12,18,3,10,ink)
        rect(17,18,3,10,ink)
        rect(11,10,10,12,red)
        rect(11,15,10,3,light)
        rect(12,6,8,6,rust)
        rect(11,4,10,3,teal)
        rect(13,8,2,2,ink)
        for x,d in [(10,-1),(21,1)]:
            line([(x,13),(x+d*4,10),(x+d*4,5)],ink)
            rect(x-6 if d<0 else x+2,4,5,5,gold if d<0 else ore)
    elif name=="drill":
        rect(9,6,14,4,ink)
        rect(5,5,6,3,teal)
        rect(21,5,6,3,teal)
        rect(14,14,4,13,iron)
        rect(11,9,10,11,gold)
        for y in (11,14,17): rect(11,y,6,1,wood)
        rect(13,19,6,3,slate)
    elif name=="wedges":
        for x,y in [(4,10),(13,4),(22,13)]:
            poly([(x,y),(x+6,y),(x+3,27)],iron)
            rect(x,y,6,4,slate)
            rect(x+1,y+4,2,6,light)
    elif name=="sieve":
        for x in (6,21): rect(x,15,4,13,wood)
        for y in range(10,22,3): rect(4,y,24,1,iron)
        for x in range(5,28,4): rect(x,9,1,13,slate)
        for y in (8,21): rect(3,y,26,3,rust)
        rock(6,4)
        rock(15,6)
    elif name=="barrow":
        rock(10,10)
        line([(3,12),(9,18),(24,19)],wood,3)
        line([(10,18),(9,27),(14,19)],ink)
        poly([(6,13),(28,13),(23,21),(12,21)],teal)
        rect(6,12,22,2,ore)
        wheel(20,21)
    elif name=="cage":
        rect(14,3,4,4,gold)
        for x in range(7,27,4): rect(x,8,2,18,iron)
        for y in (6,23): rect(5,y,22,4,slate)
        for x in (6,14,22): rect(x,6,4,3,gold)
    elif name=="hopper":
        rock(9,7)
        rock(16,5)
        poly([(3,10),(29,10),(20,20),(12,20)],rust)
        rect(3,10,26,3,gold)
        for x in (7,22): rect(x,15,3,13,ink)
        rect(12,19,8,4,slate)
    elif name=="sample":
        poly([(5,22),(5,12),(16,4),(25,8),(28,21),(21,27),(10,27)],slate)
        line([(7,12),(12,14),(15,10),(21,18),(27,15)],ore,3)
        rect(14,21,6,3,teal)
    elif name=="jack":
        rect(14,6,4,19,iron)
        rect(9,5,14,3,slate)
        rect(10,15,12,10,red)
        line([(19,19),(27,8)],ink)
        rect(7,24,18,4,slate)
        rect(12,16,3,6,gold)
        rect(25,7,4,3,iron)
    elif name=="cradle":
        for x in (5,23): rect(x,11,4,16,wood)
        for y in (10,18): rect(5,y,22,4,rust)
        for i in range(3): oval(6+7*i,6,6,10,iron)
        rect(13,13,6,6,gold)
    elif name=="flags":
        for x,c,y in [(5,red,5),(15,teal,12)]:
            rect(x,y,2,28-y,ink)
            poly([(x+2,y),(x+13,y+4),(x+2,y+9)],c)
            rect(x+3,y+3,3,2,light)
    elif name=="hoist":
        rect(5,4,4,24,wood)
        rect(4,4,23,3,rust)
        line([(7,16),(16,6)],wood)
        oval(18,6,8,8,slate)
        rect(21,8,2,3,gold)
        line([(25,10),(25,23),(20,25),(19,21)],iron)
    elif name=="siren":
        rect(8,23,16,5,slate)
        rect(12,15,8,8,iron)
        poly([(9,10),(24,5),(24,20),(9,16)],red)
        rect(22,4,4,17,gold)
        rect(6,10,5,6,ink)
    elif name=="chocks":
        for x,y in [(3,6),(10,17)]:
            poly([(x,y+9),(x+12,y),(x+17,y),(x+17,y+9)],wood)
            rect(x+12,y,5,10,gold)
            rect(x+4,y+6,10,2,rust)
    elif name=="wash":
        for x in (5,23): rect(x,17,4,11,wood)
        line([(6,18),(6,9),(18,9),(18,13)],slate,4)
        rect(17,14,3,6,ore)
        rect(4,18,24,6,teal)
        rect(4,18,24,2,sky)
        rect(23,15,5,4,iron)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["pitshift."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["quarry","stone","mining",name],
        theme=["industry","quarry"], file=f"portable/pitshift/{name}.png",
        preview=f"portable/pitshift/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pitshift.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




strike=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    worker(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    assert cell.crop((0,25,20,32)).tobytes()==Image.open(out/"miner.png").crop((0,25,20,32)).tobytes()
    unique.add(cell.tobytes())
    strike.paste(cell,(32*frame,0))
assert len(unique)==8
strike.save(out/"strike.png")
records["pitshift.miner"]["animations"]={"swing":dict(file="portable/pitshift/strike.png",region=[0,0,256,32],frames=8,fps=10,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"pitshift.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Quarry Shift Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pitshift-v0.1.0-contact-sheet.png")

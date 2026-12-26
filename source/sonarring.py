"""Draw sixteen sonarring sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/sonarring")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["sonar","arch","wall","idol","path","mosaic","coral","sub","diver","crawler","bell","drone","cage","pearl","anchor","lamp"]):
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
    deep,slate,reef,mint,foam,peach="#0e233e","#426482","#1eab99","#6beed4","#beffec","#f87768"
    def ping(f):
        oval(3,3,26,26,deep)
        for r in (12,8):
            draw.ellipse((16-r,16-r,16+r,16+r),outline=teal,width=1)
        rect(5,16,23,1,teal)
        rect(16,5,1,23,teal)
        r=3+f
        draw.ellipse((16-r,16-r,16+r,16+r),outline=mint,width=2)
        rect(15,15,3,3,foam)
        if f>=4: rect(21,10,3,3,peach)
    def branch(x,y,c):
        rect(x,y,2,13,c)
        rect(x-3,y+6,8,2,c)
        rect(x-3,y+3,2,4,c)
        rect(x+3,y+1,2,6,c)
    if name=="sonar": ping(0)
    elif name=="arch":
        for x in (4,23):
            rect(x,10,5,18,slate)
            for y in (13,19,25): rect(x-1,y,7,3,deep)
        branch(19,2,peach)
        rect(19,8,2,8,(0,0,0,0))
        rect(3,8,26,5,teal)
        for x in (5,11,17,23): rect(x,10,3,3,mint)
    elif name=="wall":
        for i,h in enumerate((17,14,9,11,21)):
            rect(4+i*5,26-h,5,h,slate if i%2 else teal)
            rect(4+i*5,24-h,5,3,reef)
        rect(3,25,26,4,deep)
    elif name=="idol":
        rect(10,14,12,13,teal)
        rect(6,25,20,4,slate)
        rect(6,7,20,10,reef)
        for x in (6,22):
            rect(x,3,4,5,teal)
            rect(6+x//2,10,4,4,mint)
        for y in (17,21): rect(14,y,4,3,sun)
    elif name=="path":
        poly([(3,28),(11,6),(21,6),(29,28)],slate)
        for i in range(4): rect(10-i*2,10+i*5,12+i*4,2,deep)
        branch(6,5,peach)
        branch(24,8,mint)
    elif name=="mosaic":
        rect(4,4,24,24,teal)
        for i in range(10):
            r=abs(2*i-9)
            rect(16-r,6+i*2,r*2,2,mint)
        rect(13,13,6,6,slate)
    elif name=="coral":
        branch(7,12,red)
        branch(15,4,peach)
        branch(23,10,pink)
        rect(14,14,4,13,peach)
        rect(8,19,16,3,peach)
        rect(4,25,24,4,teal)
    elif name=="sub":
        rect(13,4,3,8,slate)
        rect(10,4,6,3,mint)
        rect(24,15,5,4,slate)
        rect(27,10,2,14,red)
        oval(3,10,23,14,sun)
        rect(8,22,13,4,wood)
        for x in (6,13,20):
            oval(x,13,5,6,deep)
            rect(x+1,14,2,2,mint)
    elif name=="diver":
        rect(9,14,13,11,reef)
        for x in (8,17): rect(x,24,6,5,sun)
        rect(5,4,19,13,peach)
        rect(7,7,15,8,deep)
        rect(9,8,9,3,mint)
        rect(20,18,7,3,teal)
        rect(25,13,3,8,slate)
        rect(24,10,5,5,foam)
    elif name=="crawler":
        rect(7,14,21,8,peach)
        rect(10,8,11,7,slate)
        rect(10,10,6,3,mint)
        rect(6,20,23,7,deep)
        for x in (7,13,19,25): rect(x,22,3,3,slate)
        rect(4,12,3,7,sun)
        for y in (10,18): rect(2,y,6,3,sun)
    elif name=="bell":
        rect(13,3,7,7,slate)
        rect(15,5,3,4,deep)
        rect(7,8,18,18,sun)
        rect(4,24,24,4,deep)
        rect(10,12,12,9,teal)
        rect(12,14,7,3,mint)
    elif name=="drone":
        rect(6,12,20,11,slate)
        rect(12,15,8,5,mint)
        for x in (3,23): rect(x,15,6,12,peach)
        rect(14,6,4,9,teal)
        rect(9,5,14,4,reef)
    elif name=="cage":
        rect(6,13,20,12,red)
        for x in (5,13,22): rect(x,8,4,20,sun)
        rect(3,24,25,4,slate)
        rect(3,5,25,5,reef)
        rect(13,2,5,5,deep)
    elif name=="pearl":
        for x,y in ((5,8),(11,4),(18,7)): oval(x,y,11,17,pink)
        oval(9,10,14,14,foam)
        oval(11,12,5,5,cream)
        oval(4,21,24,7,berry)
    elif name=="anchor":
        oval(11,3,10,10,deep)
        oval(14,5,4,5,mint)
        rect(14,11,4,16,deep)
        rect(7,12,18,3,slate)
        line([(5,20),(9,25),(16,27),(23,25),(27,20)],deep,3)
        for x in (3,23): rect(x,18,6,4,slate)
    else:
        rect(7,9,18,17,teal)
        rect(10,6,12,4,reef)
        rect(11,12,10,11,mint)
        rect(14,14,4,6,foam)
        rect(13,3,6,4,slate)
        rect(5,25,22,4,deep)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["sonarring."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["sunken","city","salvage",name],
        theme=["sunken","city"], file=f"portable/sonarring/{name}.png",
        preview=f"portable/sonarring/{name}.png", version="0.1.0", style="pixel-art",
        source="source/sonarring.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




pulse=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    ping(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'sonar.png').tobytes()
    unique.add(cell.tobytes())
    pulse.paste(cell,(32*frame,0))
assert len(unique)==8
pulse.save(out/"pulse.png")
records["sonarring.sonar"]["animations"]={"ping":dict(file="portable/sonarring/pulse.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"sonarring.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Sunken City Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"sonarring-v0.1.0-contact-sheet.png")

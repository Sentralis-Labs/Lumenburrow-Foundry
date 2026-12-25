"""Draw sixteen liftflag sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/liftflag")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["sock","glider","pilot","crew","paddle","chute","winch","release","altimeter","thermal","runway","hangar","radio","chart","harness","logbook"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,soil,wood,cream,sun,pink,red,berry,sage,moss,teal,plum="#172940","#304563","#728ca0","#ffe8b8","#ffb834","#9ad9ee","#ff562b","#a43733","#d6ebee","#2181ac","#194679","#894168"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    def ripple(f):
        rect(5,5,2,22,soil)
        rect(3,26,6,2,teal)
        rect(4,4,4,4,sun)
        for i in range(5):
            x=7+4*i
            y=11+i+[0,1,3,2,0,-2,-3,-1][(f-i)%8]
            h=10-i
            rect(x,y-h//2,5,h,red if i%2==0 else sage)
    if name=="sock": ripple(0)
    elif name=="glider":
        line([(16,4),(16,27)],teal,3)
        rect(10,23,13,3,sage)
        rect(3,11,26,4,sage)
        for x in (3,25): rect(x,11,4,4,red)
        oval(13,5,7,13,moss)
        rect(15,7,3,6,pink)
    elif name=="pilot":
        rect(7,20,18,8,teal)
        oval(8,4,16,17,sage)
        oval(9,8,14,12,sun)
        rect(8,9,16,6,soil)
        rect(10,10,6,2,pink)
        rect(15,21,3,6,red)
    elif name=="crew":
        rect(6,18,20,10,red)
        rect(9,19,3,8,sun)
        rect(20,19,3,8,sun)
        oval(10,6,12,13,cream)
        rect(9,5,14,5,moss)
        rect(17,9,10,2,teal)
        for x in (7,21): rect(x,10,4,6,ink)
        line([(23,14),(21,17),(16,17)],soil)
    elif name=="paddle":
        line([(7,26),(20,12)],soil,4)
        oval(11,4,17,17,red)
        rect(14,11,11,3,sage)
    elif name=="chute":
        for x in (5,16,26): line([(x,13),(16,25)],teal,1)
        draw.pieslice((4,4,27,24),180,360,red)
        draw.pieslice((11,4,20,24),180,360,sage)
        rect(13,22,6,6,soil)
    elif name=="winch":
        for x in (6,20): oval(x,20,7,7,ink)
        rect(4,16,24,6,red)
        rect(9,9,14,9,wood)
        for x in (7,22): rect(x,6,4,14,teal)
        for x in range(12,22,3): rect(x,10,1,7,sage)
    elif name=="release":
        oval(5,4,19,19,sun)
        oval(9,8,11,11,ink)
        oval(12,11,5,5,sage)
        line([(15,15),(23,25)],soil,3)
        rect(19,21,8,6,red)
    elif name=="altimeter":
        oval(4,4,24,24,wood)
        oval(6,6,20,20,ink)
        for x,y in ((8,15),(15,8),(22,15),(15,22)): rect(x,y,2,2,sage)
        line([(12,19),(21,10)],red)
        rect(15,15,3,3,sun)
    elif name=="thermal":
        for y,w in ((5,22),(11,16),(17,10)):
            oval(16-w//2,y,w,6,moss)
            oval(17-w//2,y+1,w-3,3,pink)
        line([(17,26),(14,22),(21,17)],teal)
    elif name=="runway":
        draw.polygon([(12,5),(20,5),(28,27),(4,27)],soil)
        for y in (7,13,19): rect(15,y,2,4,sage)
        for x in range(7,26,3): rect(x,23,2,3,cream)
    elif name=="hangar":
        rect(5,11,22,16,wood)
        rect(8,14,16,13,ink)
        draw.polygon([(3,12),(16,4),(28,12)],moss)
        rect(10,18,12,2,sage)
        rect(15,16,3,7,red)
    elif name=="radio":
        rect(8,10,15,18,soil)
        rect(10,4,3,8,ink)
        rect(18,7,4,4,red)
        rect(10,12,11,6,pink)
        for y in (20,23): rect(11,y,9,1,wood)
    elif name=="chart":
        for x,y,c in [(5,6,sage),(12,8,pink),(19,5,sage)]: rect(x,y,7,20,c)
        line([(7,21),(15,13),(21,18),(23,9)],red)
        rect(21,7,5,5,berry)
    elif name=="harness":
        for x in (8,22):
            line([(x,5),(x,12),(16,22)],soil,4)
            rect(x-2,9,5,4,sun)
        rect(5,20,22,5,red)
        rect(13,19,7,7,wood)
        rect(15,21,3,3,ink)
    else:
        rect(8,7,16,21,teal)
        rect(10,8,12,18,sage)
        rect(13,4,7,6,wood)
        for y in (12,16,20): rect(12,y,8,2,moss)
        line([(18,25),(26,11)],red,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["liftflag."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["glider","airfield","aviation",name],
        theme=["sport","modern"], file=f"portable/liftflag/{name}.png",
        preview=f"portable/liftflag/{name}.png", version="0.1.0", style="pixel-art",
        source="source/liftflag.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




wind=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    ripple(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'sock.png').tobytes()
    unique.add(cell.tobytes())
    wind.paste(cell,(32*frame,0))
assert len(unique)==8
wind.save(out/"wind.png")
records["liftflag.sock"]["animations"]={"ripple":dict(file="portable/liftflag/wind.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"liftflag.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Gliding Club Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"liftflag-v0.1.0-contact-sheet.png")

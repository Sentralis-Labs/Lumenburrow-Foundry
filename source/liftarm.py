"""Draw sixteen liftarm sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/liftarm")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["gate","taxi","hatch","van","pickup","roadster","wagon","stall","ramp","meter","ticket","level","arrow","stop","cone","signal"]):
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
    steel,road,glass,blue,white="#8297a0","#252c46","#83dbf0","#3655a4","#fffffb"
    def lift(f):
        rect(4,17,7,11,road)
        rect(5,18,5,6,sun)
        y=[19,16,10,6,4,5,9,15][f]
        x=[27,26,24,20,13,16,22,26][f]
        line([(7,19),(x,y)],red,4)
        for j in (2,4,6):
            oval(6+(x-7)*j//7,18+(y-19)*j//7,3,3,white)
        oval(5,17,5,5,steel)
    def car(c):
        rect(3,15,26,7,c)
        for x in (6,20):
            oval(x,19,7,7,road)
            oval(x+2,21,3,3,steel)
        rect(3,16,4,3,white)
    if name=="gate": lift(0)
    elif name=="taxi":
        poly([(6,15),(10,9),(20,9),(24,15)],glass)
        rect(12,6,7,4,sun)
        car(sun)
        for i in range(3): rect(10+4*i,16,2,2,road)
    elif name=="hatch":
        poly([(7,16),(13,7),(24,7),(25,16)],red)
        rect(14,9,8,5,glass)
        car(red)
    elif name=="van":
        rect(12,5,16,14,steel)
        rect(5,10,8,9,blue)
        rect(6,11,5,4,glass)
        car(blue)
        rect(15,8,10,4,white)
    elif name=="pickup":
        rect(6,8,11,10,moss)
        rect(8,10,7,5,glass)
        rect(17,13,12,4,road)
        car(moss)
    elif name=="roadster":
        line([(10,16),(15,9)],blue,3)
        rect(18,10,4,7,road)
        rect(24,10,5,7,berry)
        car(berry)
    elif name=="wagon":
        rect(10,9,17,8,glass)
        rect(13,5,12,5,road)
        rect(17,9,2,7,blue)
        car(blue)
    elif name=="stall":
        rect(5,3,22,26,road)
        for x in (7,23): rect(x,6,2,20,white)
        rect(9,6,14,2,white)
        rect(11,10,10,3,sun)
    elif name=="ramp":
        poly([(3,24),(28,8),(28,26),(3,26)],steel)
        line([(4,22),(27,7)],road,3)
        line([(6,12),(17,5),(16,11)],blue)
    elif name=="meter":
        rect(9,5,14,16,road)
        rect(11,7,10,6,glass)
        rect(13,15,6,2,sun)
        rect(12,20,8,8,blue)
    elif name=="ticket":
        rect(4,7,24,18,blue)
        rect(6,9,20,5,white)
        for x in (7,10,15,19,22): rect(x,16,2,6,sun)
    elif name=="level":
        rect(5,5,22,22,blue)
        line([(10,12),(16,8),(16,22)],white,3)
        rect(10,21,13,3,white)
    elif name=="arrow":
        poly([(3,15),(16,4),(29,15),(21,15),(21,27),(11,27),(11,15)],moss)
        rect(14,14,4,9,glass)
    elif name=="stop":
        poly([(3,22),(7,11),(24,11),(28,22)],road)
        for i in range(3): line([(7+i*7,20),(10+i*7,13)],sun,3)
    elif name=="cone":
        poly([(7,24),(14,4),(18,4),(25,24)],red)
        rect(10,15,12,4,white)
        rect(4,24,24,4,road)
    else:
        rect(4,8,24,17,road)
        for x,c in [(6,red),(17,moss)]: oval(x,12,9,9,c)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["liftarm."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["parking","city","vehicle",name],
        theme=["parking","city"], file=f"portable/liftarm/{name}.png",
        preview=f"portable/liftarm/{name}.png", version="0.1.0", style="pixel-art",
        source="source/liftarm.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




swing=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    lift(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'gate.png').tobytes()
    unique.add(cell.tobytes())
    swing.paste(cell,(32*frame,0))
assert len(unique)==8
swing.save(out/"swing.png")
records["liftarm.gate"]["animations"]={"lift":dict(file="portable/liftarm/swing.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"liftarm.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"City Parking Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"liftarm-v0.1.0-contact-sheet.png")

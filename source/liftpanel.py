"""Draw sixteen liftpanel sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/liftpanel")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["load","boom","reach","retract","basket","fork","latch","level","limit","tilt","ground","stabilizer","pressure","beacon","brake","clamp"]):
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
    iron,edge,body,shine,alarm,go="#172030","#53667a","#e78223","#ffe396","#f14734","#3ad3bd"
    def border(x,y,w,h):
        rect(x,y,w,h,iron)
        rect(x+2,y+2,w-4,h-4,body)
    def hook(f):
        y=[16,14,11,9,8,10,12,15][f]
        rect(5,3,22,3,edge)
        rect(15,5,2,y-4,iron)
        line([(8,y+4),(16,y),(24,y+4)],edge)
        border(6,y+4,20,9)
        rect(14,y+5,4,6,shine)
    def arrow(x,y,dx,dy,c):
        u,v=x+dx*7,y+dy*7
        line([(x-6*dx,y-6*dy),(u,v)],c,4)
        poly([(u+4*dx,v+4*dy),(u-3*dx+6*dy,v-3*dy+6*dx),(u-3*dx-6*dy,v-3*dy-6*dx)],c)
    if name=="load": hook(0)
    elif name=="boom":
        line([(5,24),(24,8)],iron,7);line([(5,24),(24,8)],body,4)
        oval(3,20,9,9,edge);oval(5,22,5,5,shine)
    elif name=="reach":
        border(3,13,15,10);rect(18,15,11,6,edge)
        arrow(15,8,1,0,go)
    elif name=="retract":
        border(4,16,21,10);rect(24,18,5,6,edge)
        arrow(17,9,-1,0,alarm)
    elif name=="basket":
        border(4,20,24,7)
        for x in (5,15,24):rect(x,6,3,15,body)
        rect(5,6,22,3,shine);rect(5,13,22,2,edge)
    elif name=="fork":
        for y in (6,13):
            line([(6,y),(6,y+12),(26,y+12)],edge,4)
            rect(5,y,5,6,body)
    elif name=="latch":
        oval(5,3,21,21,edge);oval(9,7,13,13,ink)
        border(4,13,24,15);rect(14,17,4,7,iron)
    elif name=="level":
        border(3,10,26,13);rect(7,14,18,5,edge)
        oval(13,13,7,7,go)
    elif name=="limit":
        poly([(16,3),(29,27),(3,27)],alarm)
        rect(14,11,4,9,shine);rect(14,22,4,3,shine)
    elif name=="tilt":
        line([(6,7),(12,25),(27,19)],edge,4)
        arrow(17,9,1,0,body)
    elif name=="ground":
        arrow(16,11,0,1,go);rect(4,24,24,4,edge)
    elif name=="stabilizer":
        border(10,4,12,14);rect(13,17,6,7,edge)
        rect(5,23,22,4,iron)
        for x in range(6,26,5):rect(x,24,3,2,shine)
    elif name=="pressure":
        oval(3,3,26,26,edge);oval(6,6,20,20,iron)
        for x,y in [(8,15),(11,9),(16,8),(22,12)]:rect(x,y,2,3,shine)
        line([(15,19),(22,9)],alarm,3);oval(12,16,7,7,body)
    elif name=="beacon":
        oval(9,8,14,16,alarm);rect(9,16,14,8,alarm)
        rect(6,23,20,4,edge);rect(12,11,3,7,shine)
        for x in (4,15,25):rect(x,4,3,4,body)
    elif name=="brake":
        oval(5,5,22,22,alarm);oval(8,8,16,16,iron)
        line([(13,22),(13,11),(19,11),(19,16),(13,16)],shine,2)
        for x in (2,28):rect(x,9,2,14,alarm)
    else:
        line([(6,24),(15,15),(24,24)],body,5)
        rect(13,7,6,11,edge);rect(5,4,22,6,shine)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["liftpanel."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["handling","equipment","controls",name],
        theme=["handling","equipment"], file=f"portable/liftpanel/{name}.png",
        preview=f"portable/liftpanel/{name}.png", version="0.1.0", style="pixel-art",
        source="source/liftpanel.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




hoisting=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    hook(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'load.png').tobytes()
    unique.add(cell.tobytes())
    hoisting.paste(cell,(32*frame,0))
assert len(unique)==8
hoisting.save(out/"hoisting.png")
records["liftpanel.load"]["animations"]={"hook":dict(file="portable/liftpanel/hoisting.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"liftpanel.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Handling Equipment Control Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"liftpanel-v0.1.0-contact-sheet.png")

"""Draw sixteen pinwheel sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pinwheel")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["needle","hedgehog","square","button","spool","measuring","thimble","shears","cushion","basket","hoop","press","yarn","patch","frame","fabric"]):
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
    cherry,petal,oak,cake,wool,green,leaf,steel,dusk="#ac3656","#ed8590","#783c32","#efad65","#fff0cd","#246361","#68bb93","#879fc1","#2c2346"
    def sew(f):
        from math import cos,sin,pi
        x,y=round(3*cos(f*pi/4)),round(4*sin(f*pi/4))
        rect(4,18,24,8,green)
        for j in range(3):rect(6+5*j,21,3,2,wool)
        line([(5,11),(12,7),(21+x,10+y),(18,21)],cherry)
        line([(21+x,8+y),(17+x,22+y)],steel,3)
        rect(20+x,9+y,2,3,dusk)
    if name=="needle":sew(0)
    elif name=="hedgehog":
        for j in range(4):poly([(4,13+3*j),(5+3*j,4),(16+3*j,19)],oak)
        oval(6,9,18,18,oak);oval(11,11,14,13,cake)
        oval(16,13,4,5,dusk);oval(22,17,6,5,dusk)
        rect(11,22,11,4,green)
    elif name=="square":
        for i in range(3):
            for j in range(3):rect(4+8*i,4+8*j,8,8,(cherry,cake,leaf,green)[(i+j*3)%4])
        for i in range(6):rect(5+4*i,6,2,1,wool)
    elif name=="button":
        oval(4,4,24,24,oak);oval(5,4,22,21,petal)
        for u in (10,17):
            for v in (10,17):oval(u,v,5,5,cherry)
    elif name=="spool":
        rect(10,6,12,19,oak);rect(7,9,18,14,green)
        for v in (6,22):rect(5,v,22,4,cake)
        for v in (12,16):line([(8,v),(23,v+3)],leaf)
    elif name=="measuring":
        rect(4,10,23,12,cake);oval(4,6,15,18,oak);oval(7,10,10,10,cake)
        for j in range(4):rect(15+j*3,11,2,4+2*(j%2),oak)
    elif name=="thimble":
        poly([(5,26),(10,6),(22,6),(27,26)],steel)
        for u in (11,15,19):
            for v in (10,14,18):rect(u,v,2,2,dusk)
        rect(5,23,22,4,green)
    elif name=="shears":
        for s in (-1,1):
            line([(16+s*6,20),(16-s*8,5)],steel,3)
            oval(11+6*s,17,10,10,cherry);oval(14+6*s,20,4,4,wool)
        oval(14,12,5,5,cake)
    elif name=="cushion":
        for u in (7,15,23):
            line([(16,22),(u,8)],steel);oval(u-2,5,5,5,cake)
        oval(4,14,24,13,cherry);rect(12,16,6,8,petal)
    elif name=="basket":
        for u,c in ((6,petal),(11,leaf),(17,cake)):oval(u,7,10,11,c)
        poly([(3,15),(28,15),(23,26),(8,26)],oak)
        for v in (17,21):rect(8,v,16,2,cake)
    elif name=="hoop":
        oval(5,6,22,22,cake);oval(8,9,16,16,green)
        rect(13,4,6,4,oak);line([(13,14),(19,20)],wool);line([(13,20),(19,14)],wool)
    elif name=="press":
        rect(6,22,20,5,oak);rect(14,5,4,18,steel);rect(8,6,16,4,cherry);rect(7,17,18,4,cake)
    elif name=="yarn":
        oval(5,5,21,21,green)
        for j in range(3):line([(6+j*4,14+j*4),(15+j*4,6+j*4)],leaf)
        line([(15,24),(22,27),(27,25)],green)
    elif name=="patch":
        poly([(6,13),(12,6),(17,11),(22,6),(27,13),(17,26)],cherry)
        line([(9,13),(17,22),(24,13)],petal)
    elif name=="frame":
        for u in (6,22):rect(u,5,4,22,oak)
        rect(10,7,12,14,leaf);rect(10,14,7,7,green)
        for v in (7,20):rect(4,v,24,3,cake)
    else:
        for j,c in enumerate((green,cherry,cake)):
            rect(5+j*2,18-5*j,20,6,c);rect(7+j*2,19-5*j,3,3,wool)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["pinwheel."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["hedgehog","sewing","quilting",name],
        theme=["hedgehog","sewing"], file=f"portable/pinwheel/{name}.png",
        preview=f"portable/pinwheel/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pinwheel.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




stitching=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    sew(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'needle.png').tobytes()
    unique.add(cell.tobytes())
    stitching.paste(cell,(32*frame,0))
assert len(unique)==8
stitching.save(out/"stitching.png")
records["pinwheel.needle"]["animations"]={"sew":dict(file="portable/pinwheel/stitching.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"pinwheel.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Hedgehog Quilting Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pinwheel-v0.1.0-contact-sheet.png")

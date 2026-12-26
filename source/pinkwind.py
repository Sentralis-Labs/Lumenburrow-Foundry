"""Draw sixteen pinkwind sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pinkwind")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["petals","gate","wall","rail","basin","lamp","screen","weep","fan","cascade","column","dwarf","canopy","tea","bud","sprig"]):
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
    bark,redwood,shade,rose,blush,white,tile,water="#86444a","#b33a42","#ae3460","#ed7297","#ffadbf","#ffefe4","#285166","#6bcece"
    def blossom(u,v):
        for j,(dx,dy) in enumerate([(0,-3),(3,-1),(2,2),(-2,2),(-3,-1)]):
            oval(u+dx-2,v+dy-2,5,5,blush if j%2 else rose)
        rect(u-1,v-1,3,3,sun)
    def branch(u,v):
        line([(15,26),(16,17),(u,v)],bark,3)
        blossom(u,v)
    def roof():
        poly([(3,13),(8,10),(14,5),(18,5),(24,10),(28,13)],tile)
        rect(4,13,24,2,bark)
        rect(12,6,8,2,water)
    def drift(f):
        line([(4,5),(13,8),(26,4)],bark)
        blossom(12,8)
        for j in range(4):
            k=(f+3*j)%8
            u=5+j*5+(0,1,3,4,3,2,0,-1)[k]
            oval(u,11+k*2,4,3,rose if j%2 else shade)
            rect(u+1,11+k*2,2,1,blush)
    if name=="petals":drift(0)
    elif name=="gate":
        for x in (6,22):rect(x,13,4,15,redwood)
        roof();rect(11,13,10,5,tile);rect(14,14,4,3,sun)
    elif name=="wall":
        rect(4,10,24,16,white)
        for x in (4,15,25):rect(x,10,3,16,redwood)
        rect(3,6,26,5,tile);rect(4,24,24,3,bark)
    elif name=="rail":
        for x in range(5,28,5):rect(x,8,3,19,redwood)
        for y in (10,20):rect(3,y,26,3,bark)
        for x in (5,15,25):rect(x,6,3,3,sun)
    elif name=="basin":
        oval(4,11,24,16,tile);oval(5,9,22,12,water)
        line([(5,12),(23,14)],wood)
        oval(18,9,9,7,sun)
    elif name=="lamp":
        rect(12,16,8,10,tile);rect(8,24,16,4,bark)
        rect(9,10,14,9,sun);rect(14,11,3,8,bark);roof()
    elif name=="screen":
        for x in range(6,27,4):rect(x,6,2,21,wood)
        for y in (7,23):rect(4,y,24,3,bark)
        blossom(16,16)
    elif name=="weep":
        for u in (8,16,23):
            line([(u,12),(u-2,22)],rose,3)
            branch(u,10)
    elif name=="fan":
        for u in (7,16,24):branch(u,8+abs(u-16)//3)
    elif name=="cascade":
        line([(6,26),(9,10),(18,8),(25,22)],bark,3)
        for u,v in ((9,10),(17,8),(22,14),(24,22)):blossom(u,v)
    elif name=="column":
        for u,v in ((16,7),(12,15),(20,15)):branch(u,v)
    elif name=="dwarf":
        branch(10,14);branch(20,12)
        poly([(6,21),(26,21),(22,27),(10,27)],tile)
    elif name=="canopy":
        for u in (7,15,23):branch(u,12)
        blossom(16,7)
    elif name=="tea":
        oval(5,21,22,6,tile);rect(8,11,16,13,redwood);oval(8,9,16,6,water)
        blossom(19,10)
    elif name=="bud":
        line([(6,27),(22,7)],bark,3)
        oval(13,4,12,13,rose);oval(15,7,6,9,blush)
        poly([(7,10),(15,19),(9,18)],moss)
    else:
        line([(4,23),(24,9)],bark,3)
        blossom(9,21);blossom(15,12);blossom(23,17)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["pinkwind."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["cherry","garden","courtyard",name],
        theme=["cherry","garden"], file=f"portable/pinkwind/{name}.png",
        preview=f"portable/pinkwind/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pinkwind.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




drifting=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    drift(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'petals.png').tobytes()
    unique.add(cell.tobytes())
    drifting.paste(cell,(32*frame,0))
assert len(unique)==8
drifting.save(out/"drifting.png")
records["pinkwind.petals"]["animations"]={"drift":dict(file="portable/pinkwind/drifting.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"pinkwind.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Cherry Courtyard Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pinkwind-v0.1.0-contact-sheet.png")

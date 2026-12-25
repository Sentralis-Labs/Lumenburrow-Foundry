"""Draw sixteen cryptsigns sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/cryptsigns")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["rotor","arch","grille","beacon","tablet","idol","bones","lever","urn","niche","sun","moon","wave","root","lock","casket"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    obs,ash,slate,sand,amber,jade,gem,ice,coral="#191830","#34334d","#655576","#ffc97c","#c17745","#0c635f","#2fcda5","#c4ffec","#f96854"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def jewel(x,y,r,c):
        poly([(x-r,y),(x,y-r),(x+r,y),(x,y+r)],c)
        rect(x-1,y-1,2,2,ice)
    def slab(x,y,w,h):
        rect(x,y,w,h,obs)
        rect(x,y,w,h-2,slate)
        rect(x+1,y,w-2,1,sand)
    def rotor(f):
        oval(4,4,24,24,obs)
        oval(6,6,20,20,jade)
        for x,y in [(2,12),(23,12),(12,2),(12,23)]:
            rect(x,y,7,7,amber)
            rect(x+1,y+1,5,5,sand if f%2==0 else coral)
        dx,dz=[(11,0),(8,8),(0,11),(-8,8),(-11,0),(-8,-8),(0,-11),(8,-8)][f]
        line([(15-dx,15-dz),(15+dx,15+dz)],slate,6)
        line([(15-dx,15-dz),(15+dx,15+dz)],gem,2)
        jewel(15,15,4,obs)
        jewel(15+dx,15+dz,3,sand)
    if name=="rotor":
        rotor(0)
    elif name=="arch":
        for x in (4,22):
            slab(x,9,6,19)
            slab(x-1,23,8,5)
        slab(6,6,20,7)
        slab(9,4,14,4)
        jewel(16,9,5,gem)
    elif name=="grille":
        for x in range(6,28,5):
            rect(x,8,2,15,amber)
            poly([(x-1,21),(x+2,21),(x,26)],sand)
        slab(4,5,24,5)
        rect(4,15,24,2,slate)
        jewel(16,16,4,coral)
    elif name=="beacon":
        slab(7,21,18,7)
        slab(10,15,12,7)
        poly([(10,17),(7,10),(13,13),(15,3),(20,12),(24,8),(22,17)],gem)
        jewel(16,14,4,ice)
    elif name=="tablet":
        slab(7,5,18,23)
        slab(10,3,12,5)
        rect(10,8,12,16,ash)
        for i in range(3): line([(12,10+5*i),(16,13+5*i),(19,10+5*i)],gem)
    elif name=="idol":
        slab(7,23,18,5)
        slab(10,12,12,12)
        rect(9,5,14,10,amber)
        rect(8,4,16,3,sand)
        for x in (11,18): rect(x,9,3,2,ice)
        jewel(16,18,4,gem)
    elif name=="bones":
        for i in range(2):
            a,b=(6,25) if i==0 else (25,6)
            line([(a,7),(b,24)],sand,4)
            for x,y in [(a,7),(b,24)]:
                oval(x-3,y-3,6,6,amber)
                rect(x-2,y-2,4,4,sand)
        jewel(16,16,4,jade)
    elif name=="lever":
        slab(5,20,22,8)
        rect(9,22,14,2,ash)
        line([(14,22),(22,9)],amber,4)
        oval(18,4,10,10,jade)
        rect(20,5,5,5,gem)
    elif name=="urn":
        oval(6,10,20,16,jade)
        rect(11,7,10,6,jade)
        for y in (6,23): rect(9,y,14,4,amber)
        rect(8,14,16,3,gem)
        jewel(16,16,4,sand)
    elif name=="niche":
        slab(4,4,24,24)
        for i in range(2):
            for j in range(2):
                rect(6+11*i,7+10*j,9,8,obs)
                if i==j: jewel(10+11*i,10+10*j,3,gem)
    elif name=="sun":
        for a,b in [((16,3),(16,28)),((3,16),(28,16)),((7,7),(25,25)),((7,25),(25,7))]:
            line([a,b],amber,3)
        oval(7,7,18,18,ash)
        oval(9,9,14,14,sand)
        rect(13,13,6,6,coral)
    elif name=="moon":
        oval(5,4,22,23,jade)
        oval(6,5,21,19,gem)
        draw.ellipse((12,2,28,19),fill=(0,0,0,0))
        jewel(22,11,4,amber)
    elif name=="wave":
        for j in range(3):
            y=j*6+8
            line([(4,y),(9,y-3),(16,y+2),(22,y-3),(27,y)],jade if j!=1 else gem,3)
    elif name=="root":
        line([(7,26),(16,20),(24,26)],amber,3)
        line([(16,26),(16,11)],amber,4)
        for x,y in ((10,12),(22,12),(16,7)): jewel(x,y,5,jade)
    elif name=="lock":
        oval(9,4,14,18,amber)
        draw.ellipse((12,7,19,18),fill=(0,0,0,0))
        rect(6,13,20,14,ash)
        rect(6,13,20,3,sand)
        jewel(16,20,4,coral)
        rect(15,21,3,5,coral)
    elif name=="casket":
        slab(4,10,24,16)
        rect(6,6,20,6,amber)
        rect(9,4,14,3,sand)
        rect(3,12,26,3,sand)
        for x in (7,22): rect(x,15,3,9,amber)
        jewel(16,17,5,gem)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["cryptsigns."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["crypt","crossing","puzzle",name],
        theme=["fantasy","dungeon"], file=f"portable/cryptsigns/{name}.png",
        preview=f"portable/cryptsigns/{name}.png", version="0.1.0", style="pixel-art",
        source="source/cryptsigns.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




spin=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    rotor(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    assert cell.getpixel((15,15))[3]==255
    assert all(cell.getpixel(p)[3]==255 for p in [(5,15),(26,15),(15,5),(15,26)])
    unique.add(cell.tobytes())
    spin.paste(cell,(32*frame,0))
assert len(unique)==8
spin.save(out/"spin.png")
records["cryptsigns.rotor"]["animations"]={"rotate":dict(file="portable/cryptsigns/spin.png",region=[0,0,256,32],frames=8,fps=4,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"cryptsigns.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Crypt Crossing Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"cryptsigns-v0.1.0-contact-sheet.png")

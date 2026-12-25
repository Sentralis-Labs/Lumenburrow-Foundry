"""Draw sixteen hooptap sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/hooptap")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["mallet","raft","boom","timber","hook","winch","horse","staves","hoop","jig","heat","lid","cask","drawknife","bung","rope"]):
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
    iron,steel,oat="#404059","#8ea5ab","#f6c17b"
    def barrel(x,y):
        poly([(x+2,y),(x+14,y),(x+16,y+9),(x+14,y+17),(x+2,y+17),(x,y+9)],wood)
        rect(x+5,y,2,17,oat)
        for j in (3,12): rect(x,y+j,17,3,iron)
    def strike(f):
        barrel(5,11)
        x=[10,12,14,17,18,16,13,10][f]
        y=[9,6,5,6,9,8,6,7][f]
        line([(26,7),(x,y)],oat,3)
        rect(x-4,y-3,9,6,steel)
        rect(x-4,y-3,2,6,iron)
        if f in (0,4): rect(x-6,9,2,3,sun)
    if name=="mallet": strike(0)
    elif name=="raft":
        for i in range(5): rect(3,9+3*i,26-i%2*3,3,wood if i%2 else soil)
        for x in (8,21): rect(x,8,2,17,oat)
        line([(11,18),(25,4)],teal,3)
    elif name=="boom":
        rect(4,15,24,7,wood)
        for x in (4,23):
            rect(x,5,5,21,soil)
            rect(x,8,5,4,red)
        rect(8,23,16,3,moss)
    elif name=="timber":
        for x,y in [(3,14),(16,14),(10,5)]:
            oval(x,y,13,13,soil)
            oval(x+2,y+2,9,9,oat)
            oval(x+4,y+4,5,5,wood)
    elif name=="hook":
        line([(5,26),(23,8)],wood,4)
        line([(14,17),(26,5),(26,15)],steel,3)
    elif name=="winch":
        rect(5,10,18,14,iron)
        for x in (8,12,16): rect(x,9,3,16,oat)
        line([(21,17),(27,11),(27,6),(21,6)],soil,3)
        rect(4,24,23,3,wood)
    elif name=="horse":
        for x in (6,20): rect(x,16,4,11,soil)
        rect(3,14,25,5,wood)
        line([(14,8),(22,8),(17,23)],iron,3)
    elif name=="staves":
        for x in (4,13,22):
            poly([(x,6),(x+4,4),(x+6,15),(x+3,26),(x,27),(x+2,14)],wood)
    elif name=="hoop":
        oval(3,8,26,17,iron)
        oval(6,10,20,12,steel)
        oval(8,12,16,8,teal)
        rect(9,21,5,3,cream)
    elif name=="jig":
        for i in range(5):
            x=5+4*i
            line([(x-3+i*2,5+i%3),(x+1,23)],wood if i%2 else soil,3)
        rect(5,19,22,4,iron)
        rect(4,24,24,3,wood)
    elif name=="heat":
        poly([(5,22),(8,8),(12,13),(16,4),(20,14),(24,9),(27,22)],red)
        poly([(10,21),(15,12),(21,21)],sun)
        rect(4,21,24,6,iron)
    elif name=="lid":
        oval(4,4,24,24,soil)
        oval(6,6,20,20,oat)
        for x in (11,16,21): rect(x,8,2,16,wood)
    elif name=="cask":
        barrel(8,8)
        oval(10,5,13,6,oat)
        oval(17,6,4,4,soil)
    elif name=="drawknife":
        line([(5,22),(10,8),(22,8),(27,22)],soil,4)
        rect(9,7,15,8,steel)
        rect(10,13,13,3,iron)
    elif name=="bung":
        poly([(6,9),(26,9),(22,25),(10,25)],wood)
        oval(5,5,22,10,oat)
        oval(10,8,12,4,soil)
    else:
        oval(4,5,24,21,soil)
        oval(8,9,16,13,wood)
        oval(11,12,10,7,iron)
        line([(23,17),(27,24),(22,28)],oat,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["hooptap."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["timber","cooperage","river",name],
        theme=["timber","cooperage"], file=f"portable/hooptap/{name}.png",
        preview=f"portable/hooptap/{name}.png", version="0.1.0", style="pixel-art",
        source="source/hooptap.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




hammer=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    strike(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'mallet.png').tobytes()
    unique.add(cell.tobytes())
    hammer.paste(cell,(32*frame,0))
assert len(unique)==8
hammer.save(out/"hammer.png")
records["hooptap.mallet"]["animations"]={"strike":dict(file="portable/hooptap/hammer.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"hooptap.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Cooperage Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"hooptap-v0.1.0-contact-sheet.png")

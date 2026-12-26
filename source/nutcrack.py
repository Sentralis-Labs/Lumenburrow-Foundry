"""Draw sixteen nutcrack sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/nutcrack")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["squirrel","oak","bridge","cache","hut","scope","ladder","lookout","dig","kit","gather","rest","nut","leaf","cone","print"]):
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
    chest,fur,russet,woodland,oak,leaf,grass,nut="#ffe3a1","#e8702b","#af3b24","#2e6247","#804035","#7bb54c","#4f953f","#e8a54e"
    def acorn(u,v):
        oval(u-4,v-4,9,10,nut);oval(u-5,v-5,11,5,oak)
        rect(u,v-7,2,3,woodland)
    def animal(u,v):
        oval(u-6,v-6,13,12,fur)
        poly([(u-5,v-3),(u-6,v-10),(u,v-5)],russet)
        rect(u+1,v-3,2,3,ink);rect(u+5,v,3,2,oak)
        oval(u-1,v+1,6,3,chest)
    def curl(f):
        k=[0,1,2,3,4,3,2,1][f]
        oval(3,5+k,10,19,russet);oval(6,8+k,6,8,fur)
        oval(9,13,13,15,fur);oval(14,17,7,10,chest)
        animal(18,12+k)
        acorn(23,21-(f//4))
        rect(16,20-k//2,6,3,russet)
    def deck():
        rect(4,16,24,5,wood);rect(4,19,24,3,oak)
        for u in (6,22):rect(u,11,3,16,oak)
    if name=="squirrel":curl(0)
    elif name=="oak":
        rect(12,6,7,22,oak);deck()
        oval(5,4,15,10,grass);oval(12,5,14,8,leaf)
    elif name=="bridge":
        deck()
        line([(7,10),(16,15),(23,10)],nut)
        for u in range(10,23,4):rect(u,16,1,3,oak)
    elif name=="cache":
        deck();acorn(11,11);acorn(21,11);rect(5,14,22,4,woodland)
    elif name=="hut":
        deck();rect(8,8,16,10,wood);rect(12,12,8,6,oak)
        poly([(4,11),(16,3),(28,11)],woodland)
    elif name=="scope":
        deck()
        line([(12,17),(14,9),(22,6)],woodland,4)
        rect(20,4,5,8,nut)
    elif name=="ladder":
        for u in (8,21):rect(u,5,3,23,oak)
        for v in range(7,27,5):rect(8,v,16,2,nut)
        rect(4,4,24,4,wood)
    elif name=="lookout":
        oval(3,9,9,17,russet);oval(9,15,13,13,fur)
        animal(17,12);line([(14,20),(23,12)],oak)
    elif name=="dig":
        oval(5,3,9,19,russet);oval(9,13,13,11,fur)
        animal(19,20);rect(5,25,23,3,oak)
    elif name=="kit":
        oval(4,17,24,10,russet);animal(14,14)
    elif name=="gather":
        animal(12,14);rect(6,18,11,9,fur)
        line([(14,23),(24,9)],woodland);oval(20,5,8,11,leaf)
    elif name=="rest":
        oval(4,8,23,20,russet);animal(18,14);oval(7,17,21,9,fur)
        rect(18,11,5,3,fur);rect(18,13,4,1,ink)
    elif name=="nut":
        acorn(11,14);acorn(21,19)
    elif name=="leaf":
        for j in range(3):
            for s in (-1,1):oval(11+s*(7-j),5+j*5,10,9,grass if j%2 else leaf)
        rect(15,5,2,22,woodland)
    elif name=="cone":
        for j in range(4):
            for k in range(j+1):
                oval(12+5*k-j*2,5+j*4,7,8,wood if j%2 else oak)
    else:
        for u,v in [(7,10),(17,6),(25,11)]:oval(u-3,v-3,7,8,russet)
        oval(9,16,15,11,oak)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["nutcrack."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["squirrel","canopy","oak",name],
        theme=["squirrel","canopy"], file=f"portable/nutcrack/{name}.png",
        preview=f"portable/nutcrack/{name}.png", version="0.1.0", style="pixel-art",
        source="source/nutcrack.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




nibbling=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    curl(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'squirrel.png').tobytes()
    unique.add(cell.tobytes())
    nibbling.paste(cell,(32*frame,0))
assert len(unique)==8
nibbling.save(out/"nibbling.png")
records["nutcrack.squirrel"]["animations"]={"curl":dict(file="portable/nutcrack/nibbling.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"nutcrack.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Squirrel Canopy Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"nutcrack-v0.1.0-contact-sheet.png")

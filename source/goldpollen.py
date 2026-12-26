"""Draw sixteen goldpollen sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/goldpollen")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["crocus","rows","buds","weir","bridge","stool","basket","sorting","threads","dryer","wheel","vials","parcel","bulb","stigma","spice"]):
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
    petal,deep,violet,leaf,stem,silk,board="#d698ee","#562d77","#9055be","#649745","#25664a","#fac679","#793939"
    def flower(f):
        w=(3,4,6,9,12,10,8,5)[f]
        rect(15,14,3,15,stem)
        poly([(16,28),(5,18),(10,19)],leaf)
        poly([(17,25),(25,17),(25,21)],stem)
        oval(12,5,9,15,violet)
        for s in (-1,1):
            poly([(16,20),(16+s*w,13),(16+s*w,6),(16+s*2,10)],petal)
            line([(16,18),(16+s*w,10)],violet,1)
        for j in range(3):rect(12+3*j,11-j%2,2,7,red)
    def crop():
        rect(4,5,24,22,wood)
        rect(14,5,4,22,teal)
        for x in (6,20):rect(x,5,6,22,board)
    def desk():
        for x in (5,24):rect(x,17,3,11,board)
        rect(3,15,26,5,wood)
    if name=="crocus":flower(0)
    elif name=="rows":
        crop()
        for x in (5,19):
            for y in (6,13,20):oval(x,y,8,6,petal);rect(x+3,y+2,2,4,violet)
    elif name=="buds":
        crop()
        for x in (8,22):
            for y in (6,13,20):line([(x-2,y),(x,y+4),(x+2,y)],leaf)
    elif name=="weir":
        crop()
        rect(6,13,20,6,board);rect(10,14,12,4,silk)
        rect(15,8,2,7,ink);rect(11,8,10,3,sun)
    elif name=="bridge":
        crop()
        for x in range(4,27,4):rect(x,10,3,12,silk)
        for y in (9,20):rect(3,y,26,3,board)
    elif name=="stool":
        desk()
        rect(4,9,24,7,stem)
        for x in (10,15,20):rect(x,9,2,7,sun)
    elif name=="basket":
        oval(6,4,20,22,board);oval(8,6,16,18,silk)
        for j in range(5):oval(4+j*4,12+j%2*2,7,7,violet if j%2 else petal)
        rect(5,18,22,9,wood);rect(4,20,24,3,silk)
    elif name=="sorting":
        desk()
        for j in range(6):oval(4+j*4,9+j%2*2,5,6,petal if j%2 else violet)
    elif name=="threads":
        desk()
        rect(4,10,8,6,violet);rect(20,10,8,6,red)
        for j in range(3):rect(13+j*2,6+j,1,7,sun)
    elif name=="dryer":
        rect(5,6,22,22,board);rect(3,4,26,4,stem)
        for i in range(4):
            rect(7,9+5*i,18,4,red if i>1 else berry)
            rect(13,10+5*i,6,2,silk)
    elif name=="wheel":
        oval(6,4,18,19,ink);oval(9,7,12,13,teal)
        rect(11,12,15,3,silk)
        rect(4,20,22,7,wood)
    elif name=="vials":
        desk()
        for x in (5,13,21):
            rect(x,7,6,9,berry);rect(x,5,6,3,silk);rect(x,10,6,3,cream)
    elif name=="parcel":
        rect(5,7,22,19,silk)
        rect(14,7,4,19,red);rect(5,14,22,4,stem)
    elif name=="bulb":
        oval(7,10,18,17,wood);oval(10,12,10,13,silk)
        line([(7,4),(16,12),(22,6)],stem,3)
    elif name=="stigma":
        for j in range(3):line([(6+j*6,26),(8+j*6,16),(7+j*6,10),(13+j*6,5)],red,3)
    else:
        oval(4,8,24,20,board);oval(6,7,20,15,red)
        for j in range(4):line([(8+j*4,15),(11+j*4,10)],silk,1)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["goldpollen."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["crocus","saffron","farm",name],
        theme=["crocus","saffron"], file=f"portable/goldpollen/{name}.png",
        preview=f"portable/goldpollen/{name}.png", version="0.1.0", style="pixel-art",
        source="source/goldpollen.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




unfolding=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    flower(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'crocus.png').tobytes()
    unique.add(cell.tobytes())
    unfolding.paste(cell,(32*frame,0))
assert len(unique)==8
unfolding.save(out/"unfolding.png")
records["goldpollen.crocus"]["animations"]={"flower":dict(file="portable/goldpollen/unfolding.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"goldpollen.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Saffron Crocus Farm Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"goldpollen-v0.1.0-contact-sheet.png")

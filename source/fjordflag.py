"""Draw sixteen fjordflag sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/fjordflag")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["flag","deck","pier","entry","window","stairs","roof","rack","table","salt","buoys","smoker","scale","catch","hook","ring"]):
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
    scarlet,pine,plank,sea,mist="#cb4338","#225346","#a35631","#338d9a","#daebde"
    def wave(f):
        rect(5,4,3,25,plank)
        oval(4,3,5,5,sun)
        for i in range(20):
            y=7+round([0,1,2,1,0,-1,-2,-1][(i//3-f)%8]*min(i/5,1))
            rect(8+i,y,1,12,scarlet)
            rect(8+i,y+4,1,3,mist)
            if i in (5,6,7):rect(8+i,y,1,12,mist)
    def woodwork():
        for x in (5,23):rect(x,20,4,9,soil)
        for i in range(4):rect(4,10+i*3,24,3,[plank,wood][i%2])
    def hut():
        rect(4,5,24,22,scarlet)
        for x in (4,26):rect(x,5,2,22,mist)
        rect(3,4,26,3,pine)
    def cod(x,y):
        oval(x,y+4,6,12,mist)
        poly([(x,y),(x+5,y),(x+3,y+6)],sage)
        rect(x+1,y+12,2,2,pine)
    if name=="flag":wave(0)
    elif name=="deck":woodwork()
    elif name=="pier":
        woodwork()
        for x in (5,23):rect(x,4,4,12,soil)
        line([(7,7),(16,10),(25,7)],cream)
    elif name=="entry":
        hut()
        rect(10,10,12,17,mist);rect(12,12,8,15,pine)
        for x in (6,23):rect(x,11,3,5,sun)
    elif name=="window":
        hut()
        rect(9,10,14,14,mist)
        for x in (10,17):
            for y in (11,18):rect(x,y,5,5,sea)
    elif name=="stairs":
        for j in range(5):
            rect(3+5*j,23-4*j,5,5+4*j,plank)
            rect(3+5*j,21-4*j,5,3,wood)
        line([(4,19),(26,3)],scarlet,2)
    elif name=="roof":
        rect(21,6,4,13,ink)
        poly([(3,23),(16,6),(28,23)],scarlet)
        line([(5,22),(16,6),(27,22)],pine,4)
        rect(14,16,5,5,mist)
    elif name=="rack":
        for x in (3,26):rect(x,5,3,22,soil)
        for x in (6,13,20):cod(x,8)
        rect(3,5,26,4,plank)
    elif name=="table":
        for x in (5,23):rect(x,19,4,10,soil)
        rect(3,15,26,5,wood)
        rect(5,8,16,3,plank);rect(14,7,12,8,mist)
    elif name=="salt":
        oval(6,7,20,15,mist)
        rect(5,13,22,13,wood)
        for y in (14,21):rect(5,y,22,3,pine)
        line([(17,11),(23,4)],plank,3)
    elif name=="buoys":
        rect(3,5,26,3,plank)
        for j in range(3):
            x=4+j*8
            rect(x+3,7,2,10,soil)
            oval(x,12+j*2,8,12,[pine,scarlet,sun][j])
            rect(x,16+j*2,8,3,mist)
    elif name=="smoker":
        rect(13,3,6,9,ink)
        rect(6,10,20,18,scarlet)
        rect(5,8,22,4,pine)
        for j in range(3):rect(10,14+4*j,11,2,soil)
    elif name=="scale":
        rect(6,24,20,4,pine)
        oval(7,9,18,18,sea);oval(9,11,14,14,cream)
        line([(16,18),(20,13)],scarlet)
        poly([(4,5),(28,5),(22,10),(10,10)],soil)
    elif name=="catch":
        for x,y in ((6,7),(13,4),(20,9)):cod(x,y)
        rect(4,23,24,5,plank)
    elif name=="hook":
        oval(16,3,9,9,pine);oval(18,5,5,5,mist)
        line([(20,10),(20,22),(16,26),(10,26),(7,21),(7,15),(12,19)],sea,4)
    else:
        oval(4,4,24,24,scarlet);oval(10,10,12,12,sea)
        for x in (4,22):rect(x,13,6,5,mist)
        for y in (4,22):rect(13,y,5,6,mist)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["fjordflag."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["nordic","fishing","harbour",name],
        theme=["nordic","fishing"], file=f"portable/fjordflag/{name}.png",
        preview=f"portable/fjordflag/{name}.png", version="0.1.0", style="pixel-art",
        source="source/fjordflag.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




waving=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    wave(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'flag.png').tobytes()
    unique.add(cell.tobytes())
    waving.paste(cell,(32*frame,0))
assert len(unique)==8
waving.save(out/"waving.png")
records["fjordflag.flag"]["animations"]={"wave":dict(file="portable/fjordflag/waving.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"fjordflag.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Nordic Fishing Village Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"fjordflag-v0.1.0-contact-sheet.png")

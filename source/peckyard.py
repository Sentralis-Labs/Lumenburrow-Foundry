"""Draw sixteen peckyard sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/peckyard")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["hen","coop","nests","hopper","waterer","roost","bath","rooster","goose","turkey","chick","drake","grain","egg","basket","feather"]):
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
    def peck(f):
        x=[11,10,9,8,8,9,10,11][f]
        y=[9,10,13,17,19,16,12,8][f]
        for i in (15,21): line([(i,20),(i,26),(i-3,26)],sun)
        poly([(19,12),(27,8),(26,18),(19,21)],teal)
        oval(10,11,16,13,wood)
        oval(14,13,10,8,sun)
        oval(x-4,y-5,9,5,red)
        oval(x-5,y-2,11,10,cream)
        rect(x-3,y+1,2,2,ink)
        poly([(x-4,y+2),(x-6,y+5),(x-3,y+5)],sun)
        if f!=4: rect(4,25,3,2,sun)
    if name=="hen": peck(0)
    elif name=="coop":
        rect(6,11,20,12,wood)
        poly([(3,12),(16,4),(28,12)],teal)
        rect(12,14,8,9,ink)
        for j in range(3): rect(10,21+3*j,12,2,sun)
    elif name=="nests":
        rect(3,9,26,16,soil)
        for x in (4,12,20):
            oval(x,12,7,10,cream)
            rect(x,20,8,3,sun)
        rect(3,6,26,5,moss)
    elif name=="hopper":
        poly([(7,10),(25,10),(20,23),(11,23)],moss)
        poly([(4,11),(16,4),(27,11)],teal)
        rect(5,22,22,5,wood)
        rect(8,21,16,3,sun)
    elif name=="waterer":
        rect(12,4,8,9,teal)
        oval(7,8,18,18,wood)
        rect(10,10,12,12,cream)
        rect(5,20,22,5,red)
    elif name=="roost":
        line([(4,26),(12,7),(21,7),(28,26)],soil,3)
        for i in range(4): rect(11-2*i,8+5*i,12+4*i,3,wood)
    elif name=="bath":
        oval(3,8,26,17,wood)
        oval(5,10,22,11,sun)
        for i in range(3): oval(7+6*i,12+i,5,4,soil)
    elif name=="rooster":
        for x in (17,20,23): oval(x,8+x%4,6,14,teal)
        oval(7,12,15,14,wood)
        oval(6,4,11,8,red)
        oval(5,8,11,10,sun)
        rect(8,10,3,3,ink)
        rect(3,13,5,3,wood)
    elif name=="goose":
        oval(8,16,20,11,cream)
        rect(9,9,6,14,cream)
        oval(6,4,10,10,cream)
        rect(8,7,2,2,ink)
        rect(3,10,6,3,sun)
        oval(15,17,10,6,pink)
    elif name=="turkey":
        for i in range(5): oval(3+4*i,5+abs(2-i)*3,9,13,red if i%2 else sun)
        oval(9,13,14,15,wood)
        oval(10,10,9,9,teal)
        rect(12,16,4,7,red)
    elif name=="chick":
        oval(7,12,19,14,sun)
        oval(5,5,15,15,cream)
        rect(9,9,3,3,ink)
        rect(3,13,6,3,wood)
        oval(15,16,8,6,cream)
    elif name=="drake":
        oval(6,13,22,13,plum)
        oval(6,5,13,13,moss)
        rect(9,8,2,2,cream)
        rect(3,13,7,3,sun)
        oval(14,16,12,7,teal)
    elif name=="grain":
        line([(9,26),(20,6)],wood,3)
        for j in range(3):
            oval(8+j*3,15-j*5,6,6,sun)
            oval(14+j*3,18-j*5,6,6,wood)
    elif name=="egg":
        oval(7,4,18,24,soil)
        oval(9,6,14,20,cream)
        oval(10,13,5,5,sun)
    elif name=="basket":
        oval(5,4,22,20,soil)
        oval(8,7,16,15,sage)
        for x in (6,13,19): oval(x,11,8,12,cream)
        rect(4,17,24,9,wood)
        rect(3,16,26,3,soil)
    else:
        poly([(4,24),(10,10),(21,4),(27,6),(22,18),(14,23)],teal)
        line([(5,27),(21,11)],sage,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["peckyard."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["poultry","farm","yard",name],
        theme=["poultry","farm"], file=f"portable/peckyard/{name}.png",
        preview=f"portable/peckyard/{name}.png", version="0.1.0", style="pixel-art",
        source="source/peckyard.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




feeding=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    peck(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'hen.png').tobytes()
    unique.add(cell.tobytes())
    feeding.paste(cell,(32*frame,0))
assert len(unique)==8
feeding.save(out/"feeding.png")
records["peckyard.hen"]["animations"]={"peck":dict(file="portable/peckyard/feeding.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"peckyard.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Chicken Run Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"peckyard-v0.1.0-contact-sheet.png")

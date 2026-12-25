"""Draw sixteen snowmarch sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/snowmarch")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["penguin","chick","gentoo","seal","petrel","orca","nest","berg","tag","scope","drill","sample","pool","krill","flag","chest"]):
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
    snow,ice,water,night,sky="#fafafa","#97e5ed","#3c86bd","#172843","#598eb0"
    def waddle(f):
        x=16+[-1,-2,-2,-1,1,2,2,1][f]
        y=[5,4,3,4,5,4,3,4][f]
        for s in (-1,1):
            d=[0,1,3,2,0,-1,-3,-2][f]*s
            line([(x+s*4,y+10),(x+s*(8+d),y+15-d)],water,3)
            line([(x+s*2,y+16),(16+s*5+d,25-min(2,max(0,d)))],wood,3)
            oval(12+5*s+d,24-min(2,max(0,d)),9,4,sun)
        oval(x-7,y+4,15,18,night)
        oval(x-5,y+8,11,13,snow)
        oval(x-6,y,13,12,night)
        for s in (-1,1):
            rect(x+s*3-1,y+3,2,2,snow)
            rect(x+s*5-1,y+6,2,4,sun)
        poly([(x-2,y+6),(x+2,y+6),(x,y+9)],wood)
    if name=="penguin": waddle(0)
    elif name=="chick":
        oval(7,10,18,16,sky)
        oval(6,4,20,16,night)
        for x in (8,16):
            oval(x,8,8,9,snow)
            rect(x+3,11,2,2,night)
            rect(x,25,7,3,water)
        rect(14,13,4,3,soil)
    elif name=="gentoo":
        oval(6,9,21,13,night)
        oval(7,14,17,9,snow)
        oval(4,9,12,11,night)
        rect(2,15,6,3,sun)
        rect(7,11,7,2,snow)
        line([(17,14),(25,24)],water,4)
        rect(25,10,5,4,wood)
    elif name=="seal":
        oval(7,12,20,12,sky)
        oval(3,8,12,13,ice)
        rect(5,12,3,3,night)
        oval(2,15,7,4,night)
        line([(15,17),(21,26)],water,4)
        rect(24,11,5,5,ice)
    elif name=="petrel":
        poly([(3,8),(17,14),(28,7),(23,17),(16,21),(8,17)],water)
        poly([(3,7),(16,12),(28,6),(21,15),(15,18),(8,14)],snow)
        oval(12,14,7,9,ice)
        rect(14,20,3,4,night)
    elif name=="orca":
        poly([(14,15),(20,4),(21,15),(28,21),(10,22)],night)
        oval(3,10,22,13,night)
        oval(6,18,17,5,snow)
        oval(10,12,6,4,ice)
        line([(20,20),(25,26)],sky,4)
    elif name=="nest":
        oval(4,12,24,13,soil)
        for x in range(4,26,5): oval(x,16+x%3,6,6,sky)
        oval(9,9,7,11,snow)
        oval(16,8,7,12,ice)
    elif name=="berg":
        poly([(3,22),(7,7),(13,12),(19,4),(28,23)],water)
        poly([(3,22),(7,7),(14,13),(19,4),(15,21)],ice)
        rect(3,22,26,3,sky)
    elif name=="tag":
        line([(9,9),(15,3),(22,8)],water)
        rect(6,8,20,18,sun)
        rect(9,11,14,11,snow)
        for i in range(4): rect(10+3*i,12,1+i%2,9,night)
    elif name=="scope":
        line([(8,27),(15,13),(23,27)],sky,3)
        line([(5,17),(24,7)],water,7)
        line([(21,4),(26,11)],ice,4)
        rect(4,15,5,6,sun)
    elif name=="drill":
        rect(15,7,3,20,water)
        for y in (10,15,20): line([(10,y+4),(22,y)],ice,3)
        rect(6,5,20,4,red)
        rect(7,3,4,4,wood)
    elif name=="sample":
        rect(9,7,14,20,sky)
        rect(11,8,10,17,snow)
        rect(12,15,8,9,ice)
        rect(7,5,18,4,red)
        rect(14,16,4,6,water)
    elif name=="pool":
        oval(3,8,26,17,water)
        oval(7,10,19,11,night)
        for x in (6,12,18,23): oval(x-1,17+x%4,6,5,ice)
    elif name=="krill":
        for i in range(5):
            oval(4+4*i,8+i*i//3,7,8,red)
            rect(6+4*i,14+i*i//3,2,5,wood)
        rect(5,10,3,3,night)
        line([(23,16),(28,10)],pink,3)
    elif name=="flag":
        rect(8,5,3,22,night)
        poly([(11,5),(28,11),(11,17)],red)
        rect(5,25,13,3,sky)
    else:
        rect(5,11,22,15,water)
        rect(4,9,24,5,ice)
        rect(10,5,12,4,sky)
        rect(14,14,5,6,sun)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["snowmarch."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["antarctic","penguin","expedition",name],
        theme=["antarctic","wildlife"], file=f"portable/snowmarch/{name}.png",
        preview=f"portable/snowmarch/{name}.png", version="0.1.0", style="pixel-art",
        source="source/snowmarch.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




step=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    waddle(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'penguin.png').tobytes()
    unique.add(cell.tobytes())
    step.paste(cell,(32*frame,0))
assert len(unique)==8
step.save(out/"step.png")
records["snowmarch.penguin"]["animations"]={"waddle":dict(file="portable/snowmarch/step.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"snowmarch.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Antarctic Expedition Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"snowmarch-v0.1.0-contact-sheet.png")

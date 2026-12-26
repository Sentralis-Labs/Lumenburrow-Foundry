"""Draw sixteen crowpen sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/crowpen")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["wing","raven","talon","mask","quill","eye","crown","tower","scroll","shield","moon","blade","banner","chalice","key","signet"]):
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
    soot,paper,seal="#16141e","#fff2cb","#bc3036"
    def keyline():
        for x,y in [(x,y) for x in range(2,30) for y in range(2,30)
                    if cell.getpixel((x,y))[3]==0 and any(cell.getpixel((x+a,y+b))[3] for a,b in ((1,0),(-1,0),(0,1),(0,-1)))]:
            rect(x,y,1,1,paper)
    def hatch(x,y,w,h):
        for i in range(0,w-2,3):
            line([(x+i,y+h),(x+i+2,y)],paper,1)
    def feather(f):
        h=[9,7,5,3,4,6,8,10][f]
        poly([(4,25),(8,13),(16,h+2),(28,h),(21,h+8),(16,h+8),(19,h+10),(12,23),(10,27)],soot)
        line([(6,24),(12,16),(24,h+2)],paper,1)
        for i in range(4):
            line([(10+i*2,21-i*2),(12+i*2,20-i*2)],paper,1)
        oval(4,23,5,5,seal)
    if name=="wing": feather(0)
    elif name=="raven":
        poly([(5,27),(7,12),(13,5),(21,6),(23,11),(28,15),(20,15),(17,20),(23,26)],soot)
        oval(16,9,5,4,paper);rect(18,9,2,3,seal)
        hatch(8,20,10,5)
    elif name=="talon":
        for x in (6,13,20):
            poly([(x,10),(x+6,12),(x+6,20),(x,27),(x+2,20)],soot)
        line([(7,10),(14,6),(24,11)],soot,5)
        line([(9,10),(14,8),(21,10)],paper,1)
        rect(13,4,4,4,seal)
    elif name=="mask":
        poly([(3,5),(16,10),(28,5),(25,16),(19,18),(16,28),(12,18),(6,16)],soot)
        for x in (8,18):oval(x,11,6,4,paper)
        line([(16,12),(16,22)],seal,2)
    elif name=="quill":
        poly([(10,21),(11,13),(19,5),(28,3),(25,13),(20,13),(21,15)],soot)
        line([(4,28),(23,7)],soot,2);line([(11,20),(23,7)],paper,1)
        rect(17,24,11,2,seal)
    elif name=="eye":
        poly([(3,16),(10,8),(19,7),(28,15),(20,23),(12,24)],soot)
        oval(8,10,16,12,paper);oval(12,10,9,12,seal);rect(16,11,2,9,soot)
    elif name=="crown":
        poly([(4,7),(12,14),(16,3),(20,14),(28,7),(24,25),(8,25)],soot)
        hatch(9,20,15,3);oval(14,13,5,6,seal)
    elif name=="tower":
        poly([(7,5),(11,5),(11,9),(15,9),(15,5),(18,5),(18,9),(21,9),(21,5),(25,5),(22,14),(25,27),(7,27),(10,14)],soot)
        rect(14,18,4,10,paper);rect(11,11,10,2,seal)
    elif name=="scroll":
        poly([(7,6),(26,6),(21,25),(4,25)],soot)
        for i in range(3):rect(11-i,10+3*i,10,1,paper)
        oval(15,18,8,9,seal)
    elif name=="shield":
        poly([(5,5),(26,5),(24,20),(16,28),(7,20)],soot)
        poly([(9,8),(23,8),(10,20)],paper)
        hatch(14,15,9,5);oval(13,11,6,6,seal)
    elif name=="moon":
        oval(5,4,22,23,soot)
        oval(12,4,15,17,paper)
        hatch(9,19,9,4);oval(17,9,6,6,seal)
    elif name=="blade":
        poly([(4,27),(10,16),(24,3),(28,3),(26,10),(14,22)],soot)
        line([(12,18),(25,6)],paper,1);line([(6,14),(18,26)],soot,3)
        oval(9,17,6,6,seal)
    elif name=="banner":
        rect(5,4,3,25,soot)
        poly([(7,6),(27,6),(21,13),(27,21),(7,21)],soot)
        hatch(9,9,7,9);rect(16,9,3,9,seal)
    elif name=="chalice":
        poly([(5,5),(26,5),(22,15),(17,18),(17,24),(24,27),(7,27),(14,24),(14,18),(8,15)],soot)
        hatch(10,8,12,5);rect(7,5,18,2,seal)
    elif name=="key":
        oval(3,4,15,15,soot);oval(6,7,9,9,paper);oval(8,9,5,5,seal)
        line([(13,14),(26,27)],soot,4)
        for j in (0,5):line([(19+j,21+j),(23+j,17+j)],soot,3)
    else:
        oval(4,4,24,24,soot);oval(7,7,18,18,paper);oval(9,9,14,14,seal)
        poly([(10,13),(16,15),(22,13),(16,21)],soot)
    keyline()
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["crowpen."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["ink","heraldry","raven",name],
        theme=["ink","heraldry"], file=f"portable/crowpen/{name}.png",
        preview=f"portable/crowpen/{name}.png", version="0.1.0", style="pixel-art",
        source="source/crowpen.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




unfold=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    feather(frame)
    keyline()
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'wing.png').tobytes()
    unique.add(cell.tobytes())
    unfold.paste(cell,(32*frame,0))
assert len(unique)==8
unfold.save(out/"unfold.png")
records["crowpen.wing"]["animations"]={"feather":dict(file="portable/crowpen/unfold.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"crowpen.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Ink Raven Heraldry Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"crowpen-v0.1.0-contact-sheet.png")

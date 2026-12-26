"""Draw sixteen budmail sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/budmail")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["courier","letter","parcel","stamp","seal","inkwell","mailbox","cap","acorn","daisy","berry","pine","bell","potion","basket","lantern"]):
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
    leaf,rose,twig,ice,creamwing,seed="#418559","#eb6063","#773741","#85ded0","#fffbed","#efa948"
    def flap(f):
        w=[3,5,8,9,8,5,3,2][f]
        h=[0,1,2,1,0,-1,-2,-1][f]
        for s in (-1,1):
            p=16+4*s
            poly([(p,16+h),(p+s*w,5+h),(p+s*w,14+h),(p,20+h)],ice)
            poly([(p,16+h),(p+s*w,19+h),(p+s*w,23+h),(p,21+h)],creamwing)
            rect(p-s*2,21+h,2,5,twig)
        poly([(16,10+h),(10,23+h),(22,23+h)],leaf)
        oval(10,6+h,12,12,cream)
        oval(9,5+h,14,6,rose)
        rect(14,5+h,3,3,creamwing)
        for k in (12,18):rect(k,12+h,2,2,ink)
        rect(12,17+h,8,5,creamwing)
        rect(15,18+h,2,2,rose)
    if name=="courier":flap(0)
    elif name=="letter":
        rect(3,8,26,17,creamwing)
        poly([(3,8),(28,8),(16,19)],seed)
        oval(13,15,6,6,rose)
    elif name=="parcel":
        rect(5,7,22,20,wood)
        rect(5,12,22,4,cream)
        rect(14,7,4,20,cream)
        for x in (9,16):oval(x,4,7,6,rose)
    elif name=="stamp":
        rect(7,5,18,22,creamwing)
        for y in range(6,26,4):rect(5,y,22,2,creamwing)
        rect(9,7,14,18,ice)
        oval(12,11,8,9,rose)
        rect(15,19,2,4,leaf)
    elif name=="seal":
        oval(4,5,24,22,twig)
        oval(6,6,20,18,rose)
        poly([(9,17),(16,10),(23,17),(20,17),(20,21),(12,21),(12,17)],cream)
    elif name=="inkwell":
        oval(3,15,16,13,twig)
        rect(6,13,10,5,ink)
        poly([(12,19),(18,6),(28,3),(25,13)],ice)
        line([(12,19),(26,5)],leaf)
    elif name=="mailbox":
        rect(11,16,5,12,wood)
        oval(6,6,20,16,rose)
        rect(6,13,20,8,rose)
        rect(9,11,13,3,twig)
        rect(23,3,2,14,leaf)
        rect(23,3,6,5,leaf)
    elif name=="cap":
        rect(10,13,12,14,creamwing)
        oval(3,5,26,15,rose)
        for x,y in [(9,10),(15,7),(20,12)]:rect(x,y,4,4,cream)
        rect(13,20,6,7,leaf)
    elif name=="acorn":
        oval(6,7,20,21,seed)
        oval(4,6,24,10,twig)
        line([(15,9),(20,3)],wood,3)
        rect(12,18,8,9,leaf)
    elif name=="daisy":
        rect(9,13,14,14,leaf)
        rect(13,19,6,8,rose)
        for x,y in ((3,9),(10,3),(18,5),(21,11),(13,12),(7,12)):oval(x,y,8,7,creamwing)
        oval(11,7,11,9,seed)
    elif name=="berry":
        oval(5,6,22,22,rose)
        for x in (9,15,21):
            rect(x,13,2,3,cream)
            line([(16,9),(x,4)],leaf,4)
        rect(12,18,8,10,twig)
    elif name=="pine":
        rect(10,19,12,9,wood)
        for j in range(3):
            poly([(4+3*j,22-5*j),(16,11-4*j),(28-3*j,22-5*j)],leaf if j%2==0 else moss)
    elif name=="bell":
        rect(9,15,14,12,creamwing)
        poly([(4,20),(11,6),(21,6),(28,20)],plum)
        line([(15,8),(20,3),(26,4)],leaf,3)
        rect(14,20,5,7,rose)
    elif name=="potion":
        oval(6,9,20,20,ice)
        oval(9,15,14,11,plum)
        rect(12,6,8,6,ice)
        rect(11,3,10,5,wood)
        rect(11,14,4,4,creamwing)
    elif name=="basket":
        oval(6,4,20,19,wood)
        oval(9,7,14,16,cream)
        for x in (5,13,20):oval(x,12,7,9,rose)
        rect(5,17,22,10,wood)
        rect(4,17,24,3,seed)
    else:
        rect(8,10,16,15,seed)
        rect(11,13,10,10,creamwing)
        poly([(5,12),(16,4),(27,12)],leaf)
        rect(6,24,20,4,twig)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["budmail."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["fairy","post","woodland",name],
        theme=["fairy","post"], file=f"portable/budmail/{name}.png",
        preview=f"portable/budmail/{name}.png", version="0.1.0", style="pixel-art",
        source="source/budmail.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flutter=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    flap(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'courier.png').tobytes()
    unique.add(cell.tobytes())
    flutter.paste(cell,(32*frame,0))
assert len(unique)==8
flutter.save(out/"flutter.png")
records["budmail.courier"]["animations"]={"flap":dict(file="portable/budmail/flutter.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"budmail.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Fairy Post Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"budmail-v0.1.0-contact-sheet.png")

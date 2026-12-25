"""Draw sixteen pitayapick sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pitayapick")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["flower","fruit","slice","post","root","cutting","hoop","bud","vial","brush","sleeve","lamp","crate","ladder","pollen","jam"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,soil,wood,cream,sun,pink,red,berry,sage,moss,teal,plum="#452130","#6e3741","#b66845","#ffe8b8","#ffb834","#ff659e","#d51c60","#941c4b","#a7d14e","#438660","#2a5856","#894168"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    def pitaya(x,y):
        oval(x-6,y-7,13,15,berry)
        oval(x-5,y-7,11,13,red)
        rect(x-2,y-5,3,6,pink)
        for a,b in ((-6,-2),(3,-3),(-1,2)):
            line([(x+a,y+b),(x+a-2,y+b-3)],sage)
        rect(x-1,y-9,3,3,moss)
    def openpetals(f):
        rect(14,13,4,15,teal)
        line([(16,22),(23,18)],moss,3)
        r=[2,4,7,10,12,11,8,5][f]
        t=5+r//2
        for s in (-1,1):
            draw.polygon([(15,17),(16+s*r,t),(16+s*(r//2),17)],cream)
            line([(16,17),(16+s*(r//2),5)],pink,3)
            line([(16,18),(16+s*r,15)],sage)
        rect(15,6,3,11,cream)
        oval(13,11,7,6,sun)
        rect(15,10,3,3,cream)
    if name=="flower": openpetals(0)
    elif name=="fruit": pitaya(16,17)
    elif name=="slice":
        oval(6,4,20,24,red)
        oval(8,6,16,20,cream)
        for y in (9,13,17,21):
            for x in (11,15,19): rect(x+(y//4)%2,y,2,2,ink)
    elif name=="post":
        rect(14,10,4,18,wood)
        rect(6,11,20,3,soil)
        for x in (5,13,22):
            line([(16,18),(15,9),(x,6),(x,18)],moss,4)
            rect(x-1,15,3,5,pink)
    elif name=="root":
        line([(13,25),(17,16),(11,5)],teal,6)
        line([(17,15),(23,9)],moss,4)
        for x in (8,11,19,22): line([(16,16),(x,21),(x+2,27)],wood,1)
    elif name=="cutting":
        line([(16,18),(12,6)],teal,5)
        line([(15,14),(21,8)],moss,5)
        draw.polygon([(7,16),(24,16),(21,27),(10,27)],wood)
        rect(6,15,20,4,soil)
    elif name=="hoop":
        draw.arc((5,4,26,24),0,360,wood,3)
        for x in (6,23): rect(x,12,3,16,soil)
        for y in (12,17): rect(7,y,18,2,sun)
    elif name=="bud":
        line([(10,26),(17,15)],moss,5)
        oval(12,5,11,14,red)
        line([(14,18),(21,6)],pink,3)
        line([(14,18),(23,12)],sage,3)
    elif name=="vial":
        rect(10,8,12,19,teal)
        rect(12,10,8,15,cream)
        rect(12,17,8,8,sun)
        rect(9,5,14,5,wood)
    elif name=="brush":
        line([(7,26),(20,12)],wood,5)
        line([(16,16),(21,11)],teal,6)
        oval(18,4,9,10,sun)
        rect(22,5,4,3,cream)
    elif name=="sleeve":
        draw.polygon([(14,7),(19,7),(24,25),(8,25)],moss)
        for x in (12,16,20): line([(16,10),(x,24)],cream,1)
        for y in (14,18,22): rect(12,y,9,1,cream)
        rect(12,6,9,4,pink)
    elif name=="lamp":
        rect(14,10,4,17,soil)
        rect(9,25,14,3,teal)
        for x in (4,17):
            rect(x,6,11,12,teal)
            oval(x+1,7,9,9,sun)
            rect(x+3,9,4,4,cream)
    elif name=="crate":
        pitaya(11,14)
        pitaya(21,14)
        rect(4,16,24,11,soil)
        for y in (17,22): rect(6,y,20,3,wood)
    elif name=="ladder":
        for x in (7,21): rect(x,4,4,24,soil)
        for y in (7,12,17,22): rect(10,y,12,3,wood)
    elif name=="pollen":
        for x,y in ((9,11),(20,8),(21,19),(11,22)):
            oval(x-4,y-4,9,9,wood)
            oval(x-3,y-4,7,7,sun)
            rect(x-2,y-2,2,2,cream)
    else:
        oval(9,6,15,21,plum)
        rect(8,10,17,13,berry)
        oval(11,12,11,9,pink)
        rect(13,15,5,3,cream)
        rect(8,5,17,5,sun)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["pitayapick."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["tropical","orchard","pitaya",name],
        theme=["farm","orchard"], file=f"portable/pitayapick/{name}.png",
        preview=f"portable/pitayapick/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pitayapick.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




night=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    openpetals(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'flower.png').tobytes()
    unique.add(cell.tobytes())
    night.paste(cell,(32*frame,0))
assert len(unique)==8
night.save(out/"night.png")
records["pitayapick.flower"]["animations"]={"openpetals":dict(file="portable/pitayapick/night.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"pitayapick.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Dragon Fruit Harvest Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pitayapick-v0.1.0-contact-sheet.png")

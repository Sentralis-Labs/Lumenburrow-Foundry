"""Draw sixteen twistfloor sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/twistfloor")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["balance","rings","horse","vault","spring","mat","bars","chalk","leap","inverted","salute","judge","podium","medal","cup","cart"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,navy,blue,mat,trim,ivory,coral,skin,beech,steel,grey="#1a293d","#233d67","#275090","#4277b8","#71badc","#f4eedf","#ec8140","#e4b784","#c58f64","#55657d","#94a9b4"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def foot(x):
        rect(x-3,25,7,3,steel)
    def face(x,y):
        oval(x-3,y-3,7,7,skin)
        rect(x-3,y+1 if name=='inverted' else y-4,7,3,wood)
        rect(x+1,y,1,1,navy)
    if name=="balance":
        for x in [8,23]:
            rect(x-1,14,3,12,grey)
            foot(x)
        rect(3,10,26,6,beech)
        rect(3,10,26,2,skin)
    elif name=="rings":
        for x in [7,22]:
            rect(x,6,3,13,grey)
            oval(x-3,16,9,10,beech)
            oval(x-1,18,5,6,(0,0,0,0))
        rect(4,4,24,4,mat)
    elif name=="horse":
        for x in [9,22]:
            rect(x,16,2,11,steel)
            line([(x-2,12),(x-2,8),(x+2,8),(x+2,12)],ivory)
            foot(x)
        rect(5,11,22,7,beech)
        rect(5,16,22,2,coral)
    elif name=="vault":
        rect(7,24,18,4,blue)
        rect(13,11,6,14,mat)
        oval(5,8,22,10,coral)
        oval(5,6,22,9,skin)
    elif name=="spring":
        rect(4,24,24,4,steel)
        for x in [13,19,25]:rect(x,24-x//2,2,1+x//2,grey)
        line([(4,23),(26,12)],wood,4)
        line([(4,21),(26,10)],coral)
    elif name=="mat":
        poly([(3,24),(11,13),(28,13),(20,24)],mat)
        poly([(20,24),(28,13),(28,16),(20,27)],blue)
        rect(3,24,18,4,navy)
        line([(8,22),(13,15),(23,15),(18,22),(8,22)],trim,1)
    elif name=="bars":
        for x,y in [(6,9),(17,9),(13,17),(25,17)]:
            rect(x,y,2,11 if y>10 else 19,steel)
            foot(x)
        rect(5,6,15,3,beech)
        rect(12,14,16,3,beech)
    elif name=="chalk":
        rect(14,15,4,13,steel)
        rect(9,25,14,3,navy)
        oval(6,10,20,9,blue)
        oval(6,8,20,7,trim)
        oval(10,7,11,6,ivory)
    elif name=="leap":
        line([(5,21),(15,16),(26,20)],skin,3)
        line([(16,17),(17,10)],mat,5)
        line([(6,9),(17,11),(26,8)],coral,2)
        face(17,7)
    elif name=="inverted":
        line([(12,27),(13,17),(19,17),(20,27)],beech,3)
        face(16,21)
        rect(12,11,8,8,blue)
        line([(13,12),(7,5)],coral,3)
        line([(18,12),(23,4)],coral,3)
    elif name=="salute":
        for x in [13,17]:rect(x,18,3,10,skin)
        line([(8,4),(14,13),(19,13),(25,4)],beech,3)
        rect(12,12,9,9,coral)
        rect(12,17,9,3,blue)
        face(16,9)
    elif name=="judge":
        face(17,11)
        rect(11,15,12,10,navy)
        line([(12,17),(7,16),(7,8)],beech,3)
        rect(3,3,9,9,trim)
        rect(6,5,3,3,ink)
        rect(7,7,2,3,ink)
        rect(5,23,23,5,steel)
    elif name=="podium":
        for j,h in enumerate([12,19,7]):
            x=4+j*8
            rect(x,28-h,8,h,blue if j!=1 else navy)
            rect(x,28-h,8,3,trim)
            for k in range([2,1,3][j]):rect(x+1+2*k,32-h,1,2,ivory)
    elif name=="medal":
        line([(8,4),(16,18),(24,4)],blue,5)
        oval(8,12,16,16,beech)
        oval(10,14,12,12,gold)
        poly([(16,15),(20,20),(16,24),(12,20)],ivory)
    elif name=="cup":
        for x in [4,18]:
            oval(x,9,10,10,beech)
            oval(x+2,11,6,6,(0,0,0,0))
        rect(14,13,4,13,beech)
        rect(9,24,14,4,navy)
        oval(9,4,14,17,gold)
        rect(8,4,16,3,coral)
        rect(12,8,3,8,ivory)
    else:
        for x in [8,21]:
            oval(x-2,21,7,7,ink)
            rect(x,23,3,3,grey)
        for j in range(3):
            rect(6,9+j*5,21,5,mat if j%2 else blue)
            rect(12,10+j*5,8,2,trim)
        rect(4,5,3,20,steel)
        rect(3,5,9,3,grey)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["twistfloor."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["gym","sport","gymnastics",name],
        theme=["modern","urban"], file=f"portable/twistfloor/{name}.png",
        preview=f"portable/twistfloor/{name}.png", version="0.1.0", style="pixel-art",
        source="source/twistfloor.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"twistfloor.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Twistfloor   /   Community gymnastics     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"twistfloor-v0.1.0-contact-sheet.png")

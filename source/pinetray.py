"""Draw sixteen pinetray sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pinetray")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["pine","cascade","wind","shale","copse","cherry","disk","screens","bend","shelf","moss","root","water","spade","feed","stool"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    bark,soil,tip,sun,moss,jade,deep,pink,rose,sky,blue,clay,copper="#744132","#3d2030","#8cae47","#c6d750","#397342","#2c7961","#184b3b","#fcbaa1","#c95368","#84caba","#295379","#a4402a","#e18339"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def dot(x,y,r,c):oval(x-r,y-r,2*r+1,2*r+1,c)
    def pot(x,y,w,c):
        poly([(x-w,y),(x+w,y),(x+w-3,27),(x-w+3,27)],c)
        rect(x-w,y,2*w+1,2,copper)
    def pad(x,y,r=5,c=moss):
        oval(x-r,y-r+1,2*r+1,r+4,deep)
        oval(x-r,y-r,2*r,r+2,c)
        rect(x-1,y-r+1,3,1,tip)
    if name=="pine":
        pot(16,22,9,clay)
        line([(15,22),(17,14),(15,8)],bark,3)
        for x,y in [(10,17),(21,15),(12,11),(17,7)]:pad(x,y,5)
    elif name=="cascade":
        pot(9,14,6,blue)
        line([(8,14),(10,8),(19,12),(25,21)],bark,3)
        for x,y in [(10,8),(17,11),(22,16),(25,22)]:pad(x,y,4,jade)
    elif name=="wind":
        pot(20,22,9,blue)
        line([(22,22),(16,13),(8,10)],bark,3)
        pad(9,10,7);pad(12,16);pad(17,8,4)
    elif name=="shale":
        pot(16,23,11,clay)
        poly([(8,22),(14,11),(20,11),(24,22)],blue)
        line([(12,22),(16,12),(19,8)],bark,2)
        line([(21,21),(16,12),(11,10)],copper)
        pad(10,10);pad(20,7);pad(16,11,4)
    elif name=="copse":
        pot(16,23,13,blue)
        for x,y in [(7,17),(12,9),(20,10),(25,15),(16,5)]:
            rect(x,y,2,23-y,bark)
            pad(x,y,3)
    elif name=="cherry":
        pot(16,22,8,jade)
        rect(14,10,4,13,bark)
        for x,y in [(8,13),(15,8),(23,12),(16,14)]:
            dot(x,y,5,rose);dot(x-1,y-1,4,pink)
    elif name=="disk":
        oval(7,22,18,6,blue)
        rect(13,11,6,14,deep)
        oval(3,8,26,8,bark)
        oval(3,6,26,8,copper)
    elif name=="screens":
        for j in range(3):
            oval(6,18-j*4,20,10,bark)
            oval(6,16-j*4,20,9,copper)
        oval(8,9,16,6,blue)
        for x in range(10,23,3):rect(x,10,1,4,sky)
    elif name=="bend":
        rect(4,24,24,4,bark)
        for x in [6,22]:rect(x,11,4,14,copper)
        rect(3,11,25,3,blue)
        for x in [9,15,21]:
            rect(x,11,2,9,sky)
            rect(x-1,18,4,4,bark)
        dot(25,11,4,clay);dot(25,11,2,sky)
    elif name=="shelf":
        for x in [7,22]:rect(x,9,3,19,bark)
        for j in range(3):
            rect(4,9+j*7,24,3,copper)
            rect(5,11+j*7,20,1,clay)
    elif name=="moss":
        pot(16,19,13,blue)
        for j in range(5):pad(7+j*4,19-j%2,4,tip)
        rect(4,10,24,3,bark)
        for x in range(5,27,4):rect(x,6,2,6,copper)
        for x in [5,25]:rect(x,12,2,9,clay)
    elif name=="root":
        pot(16,21,13,clay)
        dot(14,17,6,bark)
        for x in [6,12,18]:line([(14,17),(x,21)],soil)
        line([(17,20),(24,9)],blue,3)
        line([(21,14),(25,9)],copper,3)
    elif name=="water":
        dot(22,15,6,blue);dot(22,15,4,sky)
        line([(13,21),(4,12)],blue,4)
        rect(10,12,12,16,jade)
        rect(9,11,14,4,sky)
        rect(12,17,3,7,deep)
    elif name=="spade":
        line([(15,19),(23,6)],bark,4)
        poly([(5,27),(7,16),(15,13),(20,21),(12,26)],blue)
        line([(9,23),(15,17)],sky)
    elif name=="feed":
        poly([(7,27),(7,17),(13,10),(10,6),(21,6),(19,11),(25,18),(25,27)],copper)
        rect(11,10,10,2,bark)
        dot(16,20,5,deep);dot(16,19,3,tip)
    else:
        for x in (10,20):rect(x,18,3,10,blue)
        oval(5,15,22,8,jade)
        oval(5,12,22,8,sky)
        pad(16,14,5,tip)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["pinetray."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["bonsai","plant","nursery",name],
        theme=["garden","nature"], file=f"portable/pinetray/{name}.png",
        preview=f"portable/pinetray/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pinetray.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"pinetray.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Pinetray   /   Miniature gardens     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pinetray-v0.1.0-contact-sheet.png")

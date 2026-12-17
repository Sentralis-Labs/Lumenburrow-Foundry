"""Draw sixteen humkey glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/humkey")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["fork","gong","mallet","pipes","horn","prism","lyre","dial","crank","bass","hush","tuner","clapper","flute","pulse","key"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    purple,black,metal,steel,bronze,fire,gold,frost,moss,jade,glow,scarlet="#66396e","#211832","#58416e","#95759f","#bd5d38","#f58f3c","#ffbf54","#fce7ae","#17687a","#14b39d","#8bf8d1","#ce4162"
    def stroke(p,c,w=2):
        draw.line(p,c,width=w)
    def gem(x,y,r):
        poly([(x,y-r),(x+r-1,y),(x,y+r),(x-r+1,y)],moss)
        poly([(x,y-r),(x+r-1,y),(x,y+1),(x-r+1,y)],jade)
        stroke([(x-r+2,y),(x,y-r+2)],glow)
    def disc(x,y,r,c):
        oval(x-r,y-r,2*r+1,2*r+1,c)
    if name=="fork":
        stroke([(16,27),(16,17)],bronze,5)
        stroke([(7,5),(7,15),(13,20),(19,20),(25,15),(25,5)],fire,4)
        rect(6,5,4,5,gold);rect(24,5,4,5,gold)
        gem(16,11,6)
    elif name=="gong":
        for x in (5,24):rect(x,6,3,21,metal)
        rect(3,4,26,4,bronze);rect(5,5,22,1,gold)
        for x in (11,19):rect(x,7,2,6,jade)
        disc(16,18,9,fire);disc(16,18,7,purple);disc(16,18,4,gold)
    elif name=="mallet":
        stroke([(6,26),(21,11)],metal,5);stroke([(6,25),(21,10)],gold)
        stroke([(13,6),(25,18)],bronze,8)
        for x,y in [(12,6),(25,19)]:
            disc(x,y,4,moss);disc(x-1,y-1,2,glow)
        rect(4,23,6,5,jade)
    elif name=="pipes":
        for j in range(5):
            x=5+j*5
            rect(x,7,4,20-j*3,moss)
            rect(x,7,2,17-j*3,jade)
            rect(x-1,5,5,4,gold);rect(x,6,3,2,purple)
        rect(3,13,26,3,bronze);rect(5,13,22,1,fire)
    elif name=="horn":
        poly([(4,8),(11,14),(23,19),(26,14),(28,20),(22,24),(10,19),(4,23)],bronze)
        poly([(6,11),(19,18),(10,17),(6,20)],gold)
        oval(3,7,9,18,moss);oval(5,9,6,14,black)
        stroke([(15,8),(18,6),(21,9)],jade)
        stroke([(20,4),(23,3),(26,7)],jade)
    elif name=="prism":
        poly([(3,23),(16,15),(28,23),(16,29)],metal)
        stroke([(5,22),(16,26),(26,22)],fire)
        gem(16,13,10)
        for x in [5,25]:rect(x,10,2,8,gold)
    elif name=="lyre":
        for x in [12,16,20]:rect(x,9,1,15,jade)
        stroke([(6,5),(9,19),(16,26),(23,19),(26,5)],bronze,4)
        rect(7,7,19,3,gold);gem(16,24,4)
        for x in [6,26]:disc(x,6,3,fire)
    elif name=="dial":
        disc(16,16,13,bronze);disc(16,16,11,metal)
        for x,y in [(8,16),(16,8),(16,24),(24,16),(10,10),(22,22),(10,22),(22,10)]:disc(x,y,2,jade)
        stroke([(16,16),(23,8)],gold,3)
        disc(16,16,4,fire);disc(16,16,2,frost)
    elif name=="crank":
        rect(4,18,23,9,metal);rect(5,19,21,2,steel)
        disc(12,16,8,bronze);disc(12,16,5,black)
        stroke([(12,16),(22,7)],fire,4)
        disc(22,7,4,moss);disc(22,6,2,glow)
        rect(20,22,4,2,gold)
    elif name=="bass":
        oval(5,12,22,15,purple);rect(5,10,22,11,metal)
        stroke([(7,15),(11,22),(15,16),(19,22),(24,15)],fire)
        oval(5,5,22,12,bronze);oval(7,6,18,9,gold);oval(10,8,12,5,purple)
    elif name=="hush":
        poly([(4,7),(16,3),(27,7),(24,21),(16,28),(7,21)],moss)
        poly([(7,9),(16,6),(24,9),(21,19),(16,24),(10,19)],black)
        stroke([(13,11),(13,19)],glow,3);stroke([(19,11),(19,19)],glow,3)
        stroke([(5,25),(26,6)],scarlet,3)
    elif name=="tuner":
        rect(3,10,26,12,metal)
        for j in range(3):
            x=6+j*8
            rect(x,5,4,22,bronze)
            rect(x+1,6,1,20,fire)
            rect(x-1,8+j*6,6,4,jade)
            rect(x,8+j*6,4,1,glow)
    elif name=="clapper":
        disc(16,8,5,gold);disc(16,8,3,purple)
        disc(16,24,4,bronze)
        poly([(5,22),(9,17),(10,10),(16,7),(22,10),(23,17),(27,22)],fire)
        rect(5,21,23,3,bronze);gem(16,15,5)
    elif name=="flute":
        stroke([(6,25),(25,6)],bronze,7)
        stroke([(5,24),(24,5)],gold,3)
        for j in range(3):disc(11+j*4,20-j*4,2,black)
        rect(22,3,6,5,jade);rect(4,23,5,5,moss)
    elif name=="pulse":
        disc(16,16,9,purple);disc(16,16,7,metal)
        stroke([(3,16),(9,16),(12,8),(16,24),(21,12),(23,16),(28,16)],jade,3)
        rect(10,7,4,4,glow);rect(15,23,4,4,gold)
    else:
        disc(11,11,8,bronze);disc(11,11,5,black)
        stroke([(15,15),(26,26)],fire,5)
        for i in (19,23):stroke([(i,i),(i+4,i-4)],bronze,3)
        gem(11,11,4)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["humkey."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["puzzle","sound","device",name],
        theme=["dungeon","fantasy"], file=f"portable/humkey/{name}.png",
        preview=f"portable/humkey/{name}.png", version="0.1.0", style="pixel-art",
        source="source/humkey.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"humkey.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Humkey   /   Echo mechanisms     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"humkey-v0.1.0-contact-sheet.png")

"""Draw sixteen boughbell sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/boughbell")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["apple","pear","cherry","plum","fan","cordon","bee","moth","picker","ladder","press","windfalls","crate","pruner","cart","yoke"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    bark,soil,clay,oak,straw,leaf,green,lime,zinc,cream,pink,plum="#452e42","#744035","#b95432","#d47e4c","#f7c676","#265444","#518642","#bdda58","#49748a","#f8e8ce","#ec91a2","#793864"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w,joint="curve")
    def sap():
        oval(6,24,20,5,leaf);rect(13,14,6,14,soil);rect(14,16,2,10,oak)
    def crown(x,y,r):
        oval(x-r,y-r,2*r,2*r,leaf)
        oval(x-r,y-r,2*r-1,2*r-3,green)
        rect(x-r+2,y-r+2,r-1,2,lime)
    def fruit(x,y,c):
        oval(x-2,y-1,5,5,c);rect(x-1,y,2,1,cream)
    if name=="apple":
        sap()
        for x,y in ((10,15),(22,15),(16,10)):
            crown(x,y,8)
        for x,y in ((7,14),(15,17),(19,9),(25,15),(12,6)):
            fruit(x,y,red)
    elif name=="pear":
        sap()
        for j in range(3):
            crown(16,17-5*j,9-j*2)
        for x,y in ((10,16),(20,16),(15,10)):
            fruit(x,y,gold);rect(x-1,y-3,3,4,straw)
    elif name=="cherry":
        sap()
        line([(7,11),(14,20),(25,10)],soil,3)
        for x,y in ((9,10),(22,8),(15,12)):
            oval(x-6,y-5,13,11,plum);oval(x-6,y-6,13,9,pink)
            rect(x-2,y-4,4,2,cream)
        for x,y in ((6,14),(21,12),(25,11)):
            rect(x,y,1,4,soil);rect(x-1,y+3,3,3,red)
    elif name=="plum":
        sap()
        for x,y in ((7,16),(9,8),(15,14),(21,10),(24,17)):
            crown(x,y,5)
        for x,y in ((5,15),(10,9),(18,14),(24,18)):
            oval(x-2,y-2,5,7,plum);rect(x-1,y-1,2,2,pink)
    elif name=="fan":
        sap()
        for x in (4,10,16,22,28):
            line([(16,24),(x,12),(x,6)],soil,2)
            oval(x-2,4,4,7,green);rect(x-1,7,2,2,lime)
        rect(4,14,24,2,oak)
        for x in (8,14,21):
            fruit(x,12,clay)
    elif name=="cordon":
        sap()
        for x in (4,25):
            rect(x,4,3,24,oak)
        for j in range(3):
            y=6+j*6
            rect(4,y,23,2,soil)
            for x in (9,16,22):
                oval(x-3,y-2,7,4,green);rect(x,y,3,3,gold)
    elif name=="bee":
        oval(9,25,14,3,leaf)
        for x in (3,18):
            oval(x,6,11,11,zinc);oval(x+1,7,8,7,sky)
        oval(10,6,12,17,bark);rect(10,12,12,3,gold);rect(11,18,10,3,gold)
        rect(12,8,2,2,cream);rect(18,8,2,2,cream)
    elif name=="moth":
        oval(9,25,14,3,leaf)
        for s in (-1,1):
            poly([(16,12),(16+s*12,6),(16+s*10,17),(16+s*4,21)],plum)
            oval(13+s*7,10,6,6,pink)
            oval(12+s*5,15,7,8,clay)
            line([(16,12),(16+s*4,4)],bark)
        rect(15,10,3,11,bark)
    elif name=="picker":
        oval(10,25,12,4,soil)
        line([(12,27),(21,9)],oak,4)
        oval(14,5,13,10,zinc);oval(15,4,11,8,straw)
        for x in (15,19,23):
            rect(x,3,2,6,zinc)
        fruit(19,10,red)
    elif name=="ladder":
        oval(5,24,23,5,bark)
        for x in (9,21):
            line([(x,6),(x+6,23)],soil,3)
            line([(x-4,26),(x,6)],oak,3)
        for j in range(5):
            rect(9-j,5+j*4,13,2,straw)
        rect(7,4,17,3,clay)
    elif name=="press":
        oval(4,24,24,5,leaf)
        for x in (6,23):
            rect(x,5,4,22,soil)
        rect(4,6,24,4,oak);rect(14,3,4,16,zinc)
        rect(10,3,12,2,bark);rect(10,14,12,4,clay)
        rect(9,18,14,7,oak)
        for x in (10,14,18):
            rect(x,19,2,6,straw)
    elif name=="windfalls":
        oval(3,11,26,17,leaf);oval(4,9,21,12,green)
        for x,y in ((8,15),(15,20),(23,18),(19,12),(12,11)):
            fruit(x,y,red);rect(x,y-3,2,2,lime)
    elif name=="crate":
        oval(4,24,24,5,bark);rect(5,12,22,15,soil)
        for x in (8,15,22):
            fruit(x,10,gold);fruit(x+2,14,red)
        for y in (16,22):
            rect(4,y,24,4,oak);rect(5,y,22,1,straw)
        for x in (6,23):
            rect(x,15,3,12,clay)
    elif name=="pruner":
        oval(6,25,20,4,leaf)
        line([(8,26),(19,11),(18,4)],zinc,4)
        line([(22,26),(10,13),(13,6)],zinc,4)
        line([(8,25),(13,18)],clay,5);line([(22,25),(17,18)],red,5)
        rect(13,13,5,5,straw)
    elif name=="cart":
        rect(4,11,23,12,soil)
        rect(5,12,21,5,oak)
        for x in (6,13,20):
            oval(x,8,6,7,red);rect(x+2,6,3,3,green)
        for x in (5,19):
            oval(x,19,9,10,bark);oval(x+2,21,5,6,straw)
        rect(4,16,24,3,clay);rect(26,5,3,13,oak)
    elif name=="yoke":
        oval(3,24,26,5,bark)
        for x in (5,19):
            rect(x,14,9,11,clay);oval(x,10,9,9,oak)
            rect(x+2,11,5,4,straw);rect(x+2,19,5,3,cream)
        line([(9,12),(9,6),(23,6),(23,12)],soil,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["boughbell."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["orchard","harvest","sprite",name],
        theme=["nature","rural"], file=f"portable/boughbell/{name}.png",
        preview=f"portable/boughbell/{name}.png", version="0.1.0", style="pixel-art",
        source="source/boughbell.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"boughbell.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Boughbell   /   Orchard     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"boughbell-v0.1.0-contact-sheet.png")

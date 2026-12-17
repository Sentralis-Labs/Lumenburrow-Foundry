"""Draw sixteen jarvine sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/jarvine")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["trellis","melon","blossom","arbor","stake","pumpkin","basket","dill","crock","brine","scoop","slicer","jars","wash","knife","grower"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    dirt,soil,bark,wooden,tan,cream,ivory,pine,fern,leaf,lime,sun,squash,tomato,tin="#3a2630","#5e3932","#835034","#ae6e39","#cf9751","#f4ce81","#fff0b8","#224438","#3f6734","#66973b","#a4c54e","#ffc73c","#e67829","#bd392b","#667480"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def sprout(x,y):
        poly([(x,y),(x-6,y-1),(x-7,y-5),(x-3,y-5)],fern)
        poly([(x,y),(x+4,y-6),(x+7,y-5),(x+5,y-1)],leaf)
        line([(x,y-3),(x,y+2)],lime)
    def pickle(x,y):
        oval(x-2,y-6,5,12,pine)
        rect(x-1,y-4,1,7,leaf)
    def jar(x,y):
        rect(x-3,y-7,7,11,fern)
        rect(x-3,y-8,7,3,tan)
        rect(x-2,y-2,5,4,cream)
        rect(x,y-1,2,2,squash)
    if name=="trellis":
        for x in (5,24):rect(x,6,3,22,bark)
        for y in (8,15,22):rect(4,y,24,3,tan)
        for x,y in [(10,16),(16,21),(22,14)]:
            pickle(x,y)
            sprout(x,y-5)
    elif name=="melon":
        sprout(22,22)
        oval(4,11,19,17,fern)
        for x in (7,12,17):rect(x,14,2,11,lime)
        line([(13,12),(18,7),(23,7)],leaf)
    elif name=="blossom":
        sprout(10,18)
        sprout(21,16)
        sprout(16,27)
        for x,y in [(17,12),(9,23),(23,20)]:
            oval(x-4,y-4,9,9,sun)
            rect(x-2,y-2,4,4,squash)
    elif name=="arbor":
        for x in (5,24):rect(x,9,3,19,bark)
        rect(3,7,26,4,wooden)
        for x,y in [(9,16),(16,19),(22,15)]:
            rect(x-1,9,3,y-8,leaf)
            oval(x-3,y-2,7,7,lime)
            sprout(x,9)
    elif name=="stake":
        rect(14,4,3,24,bark)
        for x,y in [(10,14),(21,11),(21,23),(10,25)]:
            line([(15,y-4),(x,y)],fern)
            sprout(x,y-2)
            oval(x-3,y-2,7,7,tomato)
    elif name=="pumpkin":
        line([(15,18),(17,8),(12,6)],fern,4)
        for x in [9,22,15]:
            oval(x-6,13,13,15,bark)
            oval(x-4,13,10,14,squash)
            line([(x-2,15),(x-3,19),(x-2,24)],tan,1)
    elif name=="basket":
        line([(7,19),(10,8),(22,8),(25,19)],bark,2)
        for x in (9,16,23):pickle(x,16)
        poly([(3,17),(29,17),(24,28),(8,28)],wooden)
        for y in [19,23]:rect(7,y,18,2,tan)
    elif name=="dill":
        for x in (8,16,24):
            line([(16,6),(x,21)],leaf)
            for j in (-3,0,3):
                line([(x,17),(x+j,24)],fern,1)
                oval(x+j-1,22,3,5,wooden)
        rect(11,8,10,4,tan)
    elif name=="crock":
        oval(6,10,20,18,pine)
        rect(7,16,18,3,cream)
        rect(6,9,20,4,tan)
        oval(11,4,10,7,tin)
    elif name=="brine":
        rect(4,14,24,14,wooden)
        oval(4,10,24,10,bark)
        oval(6,11,20,7,pine)
        for x in [9,16,23]:line([(x-1,16),(x+1,12)],lime,3)
        rect(4,22,24,3,tin)
    elif name=="scoop":
        line([(11,21),(26,6)],bark,4)
        oval(4,15,14,13,wooden)
        oval(5,15,11,9,tan)
    elif name=="slicer":
        poly([(4,22),(17,6),(28,12),(14,28)],wooden)
        line([(11,14),(21,20)],tin,5)
        line([(16,12),(22,8)],fern,5)
    elif name=="jars":
        for x in [8,16,24]:jar(x,20)
        rect(3,24,26,4,bark)
        rect(3,6,26,3,wooden)
        for x in [3,28]:rect(x,7,2,21,wooden)
    elif name=="wash":
        for x in (5,24):rect(x,19,3,9,bark)
        rect(3,15,26,6,wooden)
        oval(5,8,22,10,tin)
        for x in [10,16,22]:oval(x-3,7,6,6,tomato)
    elif name=="knife":
        line([(5,27),(13,19)],bark,5)
        poly([(10,19),(27,4),(25,14),(15,23)],tin)
        line([(15,18),(24,10)],cream)
    else:
        for x in (8,15):rect(x,21,5,7,bark)
        rect(8,12,12,12,tomato)
        oval(9,5,12,11,tan)
        oval(7,3,16,6,cream)
        rect(5,7,21,3,wooden)
        rect(17,11,2,2,soil)
        line([(10,16),(15,21),(22,20)],leaf,3)
        jar(25,18)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["jarvine."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["vegetables","farm","harvest",name],
        theme=["rural","garden"], file=f"portable/jarvine/{name}.png",
        preview=f"portable/jarvine/{name}.png", version="0.1.0", style="pixel-art",
        source="source/jarvine.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"jarvine.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Jarvine   /   Pickle farm     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"jarvine-v0.1.0-contact-sheet.png")

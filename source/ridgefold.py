"""Draw sixteen ridgefold glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/ridgefold")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["hills","wetland","pass","delta","caldera","dunes","gorge","atoll","waterfall","mesa","fjord","grove","spring","glacier","cavern","basin"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    moss,grass,rock,sand,ice,blue = "#40704e","#b1d356","#896478","#e88e45","#dff6ed","#436699"
    def line(points,c,w=2):
        draw.line(points,c,width=w,joint="curve")
    def summit(x,y,h):
        poly([(x-h//2,y+h),(x,y),(x+h//2,y+h)],rock)
        poly([(x-h//2,y+h),(x,y),(x-2,y+h)],sand)
        poly([(x-h//5,y+h//3),(x,y),(x+h//5,y+h//3),(x+1,y+h//4),(x-1,y+h//3)],ice)
    if name=="hills":
        for x,y in ((10,6),(4,12),(14,16)):
            oval(x,y,16,11,moss)
            poly([(x,y+5),(x+4,y),(x+10,y),(x+4,y+3)],grass)
    elif name=="wetland":
        for y in (19,23,27):
            rect(y%3+3,y,21,2,teal)
            rect(12,y,8,1,sky)
        for x,y in ((9,9),(15,4),(22,8)):
            rect(x,y,2,14,moss);rect(x-1,y,4,7,sand)
            line([(x,20),(x-4,14)],grass)
    elif name=="pass":
        summit(9,6,15);summit(23,4,13)
        line([(15,10),(17,17),(13,22),(20,28)],gold,3)
        line([(14,22),(19,27)],light,1)
    elif name=="delta":
        poly([(3,21),(16,11),(28,21),(27,27),(4,27)],grass)
        for x in (4,14,26):
            line([(12,4),(17,10),(15,16),(x,24)],teal,4)
        rect(3,24,26,4,teal);rect(9,25,9,1,sky)
    elif name=="caldera":
        poly([(3,25),(9,10),(23,10),(28,25)],rock)
        poly([(3,25),(9,10),(13,10),(9,25)],sand)
        oval(8,7,16,9,shadow);oval(10,9,12,6,red)
        line([(11,11),(15,12),(15,18),(20,21),(20,26)],gold,3)
        rect(16,4,6,2,rock)
    elif name=="dunes":
        for x,y in ((12,6),(4,12),(10,19)):
            poly([(x,y+7),(x+6,y+4),(x+10,y),(x+16,y+7)],sand)
            poly([(x,y+7),(x+10,y),(x+7,y+7)],gold)
            rect(x+6,y+2,2,1,light)
    elif name=="gorge":
        for x,y in ((4,6),(19,3)):
            poly([(x,y),(x+9,y),(x+7,22),(x+2,25)],wood)
            rect(x,y,10,5,sand);rect(x+2,y+5,2,8,gold)
        line([(16,11),(15,19),(18,23),(10,28)],sky,2)
    elif name=="atoll":
        oval(3,7,26,19,teal);oval(5,8,22,15,light)
        oval(8,10,16,11,sky);oval(10,12,12,7,blue)
        rect(12,18,5,7,teal);oval(5,11,5,7,grass);oval(18,7,7,4,moss)
    elif name=="waterfall":
        rect(3,5,26,17,rock);rect(3,5,26,4,moss)
        rect(9,5,13,18,teal);rect(11,6,6,15,sky);rect(13,7,2,11,ice)
        oval(4,20,24,8,blue)
        for x,y in ((7,18),(13,19),(18,17)):
            oval(x,y,7,6,ice)
        rect(12,25,9,1,sky)
    elif name=="mesa":
        poly([(3,26),(8,20),(10,8),(23,8),(24,19),(28,26)],wood)
        rect(8,6,17,5,sand);rect(8,6,17,2,light)
        rect(12,11,3,12,sand);rect(18,12,3,7,rock)
        rect(7,21,17,2,gold)
    elif name=="fjord":
        poly([(3,4),(13,7),(10,12),(15,17),(3,28)],rock)
        poly([(22,4),(28,4),(28,26),(19,19),(23,16),(17,11)],blue)
        line([(16,6),(14,11),(19,16),(16,21),(21,27)],sky,3)
        rect(4,5,7,3,ice);rect(22,4,7,3,ice)
    elif name=="grove":
        for x,y in ((15,3),(8,10),(23,11)):
            rect(x-1,y+9,3,8,wood)
            poly([(x-6,y+12),(x,y),(x+6,y+12)],moss)
            poly([(x-5,y+8),(x,y),(x,y+7)],grass)
    elif name=="spring":
        oval(4,17,24,10,moss);oval(6,18,20,7,teal)
        for x,y in ((5,14),(10,6),(23,7),(27,14)):
            line([(16,21),(x, y),(x-1,y+3)],sky)
        rect(13,21,8,2,ice)
    elif name=="glacier":
        poly([(3,23),(9,4),(14,10),(22,4),(28,23),(15,28)],blue)
        poly([(3,23),(9,4),(14,10),(10,24)],ice)
        poly([(14,10),(22,4),(19,20),(10,24)],sky)
        line([(22,6),(24,17),(21,24)],teal)
    elif name=="cavern":
        oval(4,5,24,23,rock);rect(4,16,24,10,rock)
        oval(8,10,16,17,ink);rect(8,17,16,11,ink)
        for x,y in ((10,16),(14,20),(19,15)):
            poly([(x,9),(x+3,9),(x+1,y)],sand)
        rect(3,25,8,3,moss);rect(22,24,7,4,moss)
    elif name=="basin":
        for j,c in enumerate((grass,moss,gold,teal)):
            oval(3+j*3,5+j*2,26-j*6,22-j*4,c)
        rect(14,14,4,2,sky)
        line([(4,9),(9,10),(12,13)],teal)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["ridgefold."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["cartography","terrain","icon",name],
        theme=["fantasy","exploration"], file=f"portable/ridgefold/{name}.png",
        preview=f"portable/ridgefold/{name}.png", version="0.1.0", style="pixel-art",
        source="source/ridgefold.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"ridgefold.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Ridgefold   /   Terrain     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"ridgefold-v0.1.0-contact-sheet.png")

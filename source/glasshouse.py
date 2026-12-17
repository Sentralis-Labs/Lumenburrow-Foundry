"""Draw sixteen glasshouse glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/glasshouse")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["sulfur","cinnabar","lodestone","quicksilver","mandrake","thistle","saffron","willow","scale","antler","quill","eye","quartz","opal","geode","shard"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    violet, amethyst, moss,leaf,slate,pearl,amber = "#745088","#bd87e0","#347056","#95c944","#64718a","#d9ecdb","#f4823e"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w,joint="curve")
    def glint(x,y,c):
        rect(x-2,y,5,1,c);rect(x,y-2,1,5,c)
    if name=="sulfur":
        poly([(3,23),(8,10),(17,5),(25,8),(29,22),(18,28),(8,27)],amber)
        poly([(3,23),(8,10),(17,5),(25,8),(17,15),(11,14),(11,22)],gold)
        poly([(11,22),(17,15),(25,8),(23,19)],light)
        rect(17,20,4,4,wood)
    elif name=="cinnabar":
        for x,y in ((5,11),(13,4),(17,14),(8,18)):
            poly([(x,y+4),(x+8,y),(x+11,y+7),(x+4,y+11)],wood)
            poly([(x,y+4),(x+8,y),(x+7,y+7),(x+4,y+11)],red)
            rect(x+3,y+4,4,2,amber)
    elif name=="lodestone":
        poly([(4,11),(15,4),(24,8),(28,21),(17,26),(7,24)],slate)
        poly([(15,4),(16,13),(28,21),(24,8)],pearl)
        poly([(15,14),(16,26),(28,21)],shadow)
        line([(3,19),(8,21),(18,18),(28,12)],sky)
        glint(23,20,light)
    elif name=="quicksilver":
        poly([(16,3),(27,17),(5,17)],slate);oval(5,9,22,19,slate)
        oval(6,11,16,14,pearl);oval(12,9,14,11,teal)
        oval(11,10,7,4,light);glint(21,21,sky)
    elif name=="mandrake":
        for x,y in ((4,6),(15,3),(27,7)):
            line([(15,13),(x,y)],moss,4)
        oval(9,10,14,11,wood)
        for j in (-1,1):
            line([(15+j*3,17),(15+j*6,23),(15+j*4,27)],amber,3)
            line([(15+j*4,14),(15+j*11,18)],wood)
            rect(14+j*3,13,2,3,ink)
    elif name=="thistle":
        line([(12,27),(17,13)],moss,3)
        poly([(13,24),(5,15),(12,19),(10,14),(16,23)],leaf)
        poly([(15,22),(25,15),(22,20),(28,19)],moss)
        oval(11,6,13,11,moss)
        for j in range(4):
            x=10+j*3
            poly([(x,11),(x+1,3+j%2*2),(x+4,11)],amethyst if j%2 else violet)
    elif name=="saffron":
        for j in range(5):
            x=5+j*4
            line([(13+j,27),(x,15),(x+3,6+j%2*5)],red if j%2 else amber)
            oval(x+1,4+j%2*5,5,5,gold)
        rect(10,21,10,3,wood)
    elif name=="willow":
        line([(6,27),(22,5)],wood,3)
        for j in range(3):
            x=11+j*5;y=21-j*7
            poly([(x,y),(x-4,y-5),(x-2,y-4),(x+1,y)],moss)
            poly([(x,y),(x+7,y-1),(x+3,y+5)],leaf)
    elif name=="scale":
        poly([(5,8),(16,3),(27,8),(24,21),(16,28),(8,21)],teal)
        poly([(7,8),(16,5),(24,8),(15,16)],sky)
        poly([(16,14),(26,8),(22,20),(16,24)],moss)
        line([(8,13),(15,19),(23,14)],leaf,2)
    elif name=="antler":
        for a,b in ((10,6),(18,3),(25,7)):
            line([(a-1,18),(a,b)],amber,3)
        line([(6,26),(10,18),(22,16),(27,12)],wood,4)
        line([(10,19),(4,11)],amber,3);rect(4,24,7,4,light)
    elif name=="quill":
        poly([(9,23),(11,11),(24,3),(28,4),(23,16)],violet)
        poly([(9,23),(27,4),(25,16),(16,21)],amethyst)
        line([(4,28),(22,9)],pearl)
        line([(17,20),(23,17)],ink)
    elif name=="eye":
        oval(4,5,24,22,pearl);oval(9,6,17,19,gold)
        poly([(17,6),(21,15),(17,24),(14,16)],shadow)
        oval(12,10,5,4,light)
        line([(6,18),(8,20),(9,24)],red)
    elif name=="quartz":
        for x,h in ((6,12),(21,9),(13,3)):
            poly([(x,24),(x,h+5),(x+4,h),(x+8,h+5),(x+7,27)],violet)
            poly([(x,h+5),(x+4,h),(x+4,24),(x,24)],amethyst)
            rect(x+2,h+5,2,5,pearl)
    elif name=="opal":
        oval(5,4,22,24,violet);oval(6,5,19,19,amethyst)
        oval(9,6,14,16,sky);rect(15,14,7,5,teal)
        glint(11,11,light);glint(19,21,gold)
    elif name=="geode":
        poly([(4,22),(5,11),(15,4),(25,9),(28,22),(17,28)],slate)
        oval(7,8,17,17,violet);oval(9,10,13,13,shadow)
        for x,y in ((9,17),(16,18),(15,11),(20,14)):
            poly([(x-2,y+3),(x,y-2),(x+3,y+2)],amethyst)
        glint(10,13,pearl)
    elif name=="shard":
        poly([(3,27),(14,8),(27,3),(20,21)],teal)
        poly([(3,27),(17,14),(27,3),(20,21)],sky)
        line([(8,20),(14,10),(23,6)],pearl)
        glint(23,23,gold);glint(7,8,light)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["glasshouse."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["alchemy","ingredient","fantasy",name],
        theme=["fantasy","magic"], file=f"portable/glasshouse/{name}.png",
        preview=f"portable/glasshouse/{name}.png", version="0.1.0", style="pixel-art",
        source="source/glasshouse.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"glasshouse.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Glasshouse   /   Alchemy supplies     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"glasshouse-v0.1.0-contact-sheet.png")

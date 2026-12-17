"""Draw sixteen ironworks glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/ironworks")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["hydrant","cabinet","meter","signal","barrier","pylon","flasher","detour","drain","manhole","pump","reel","auger","spanner","drill","shovel"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    asphalt,grey,zinc,white,blue,orange,yellow = "#465063","#8799aa","#ccdae0","#fff8e5","#267faa","#ff7135","#ffca37"
    def line(p,c,w=2):
        draw.line(p,c,width=w,joint="curve")
    def foot(x=5,w=22):
        rect(x,25,w,3,asphalt)
    def block(x,y,w,h,c,s):
        rect(x,y,w,h,c);rect(x+w-4,y,4,h,s);rect(x,y,w,2,zinc)
    def hazard(x,y,n):
        rect(x,y,n*5,5,yellow)
        for j in range(n):
            line([(x+j*5,y+4),(x+j*5+3,y)],asphalt)
    if name=="hydrant":
        capred='#a12f40'
        foot()
        oval(8,4,16,13,red);rect(9,10,14,16,red)
        rect(7,9,18,3,asphalt);rect(13,3,6,3,grey)
        rect(4,14,24,6,"#a12f40")
        for x in (3,25):rect(x,13,4,8,grey)
        oval(11,12,10,11,orange);oval(13,14,6,7,capred);rect(15,15,3,3,white)
        rect(8,23,16,2,capred)
    elif name=="cabinet":
        foot()
        block(6,4,20,22,grey,asphalt);rect(8,7,12,16,zinc)
        for y in (18,20,22):rect(9,y,10,1,asphalt)
        poly([(9,16),(14,8),(19,16)],yellow)
        rect(13,11,2,3,ink)
    elif name=="meter":
        foot(10,12);rect(13,12,6,14,asphalt);rect(13,13,2,11,grey)
        oval(7,3,18,16,blue);rect(8,9,16,10,blue)
        oval(10,5,12,9,white);line([(16,12),(19,7)],red)
        rect(10,12,12,5,asphalt);rect(14,13,6,2,zinc)
    elif name=="signal":
        foot(9,14);rect(14,3,4,23,grey);block(10,3,12,20,asphalt,ink)
        for j,c in enumerate([red,yellow,"#58da83"]):
            y=5+6*j
            rect(8,y-1,15,2,grey);oval(12,y,6,5,c);rect(13,y,2,2,white)
    elif name=="barrier":
        for x in (7,22):
            rect(x,8,3,19,grey);rect(x-3,25,9,3,asphalt)
            oval(x-1,4,5,6,orange);rect(x,5,2,2,yellow)
        hazard(3,11,5);hazard(3,18,5)
    elif name=="pylon":
        foot(3,26)
        poly([(7,25),(14,5),(18,5),(25,25)],orange)
        poly([(10,18),(11,14),(21,14),(22,18)],white)
        rect(13,10,6,2,white);rect(5,23,22,3,orange)
    elif name=="flasher":
        foot(6,20);block(8,18,16,8,yellow,orange)
        oval(10,6,12,14,orange);rect(10,13,12,6,orange)
        rect(13,10,3,6,white);rect(8,17,16,3,asphalt)
        for x in (5,24):rect(x,10,3,2,yellow)
        rect(15,2,2,3,yellow)
    elif name=="detour":
        foot(8,16);rect(14,12,4,14,grey)
        poly([(5,12),(16,2),(27,12),(16,23)],orange)
        line([(12,16),(12,11),(20,11)],ink,3)
        poly([(17,7),(22,11),(17,15)],ink)
    elif name=="drain":
        poly([(3,15),(18,6),(29,16),(14,26)],asphalt)
        poly([(3,13),(18,4),(29,14),(14,24)],grey)
        for j in range(5):
            x=7+2*j;y=13+2*j
            line([(x,y),(x+11,y-6)],ink)
    elif name=="manhole":
        oval(3,8,26,17,ink);oval(3,6,26,16,grey)
        oval(6,8,20,12,asphalt);oval(8,10,16,8,grey)
        for j in range(3):rect(10,11+j*2,12,1,asphalt)
        rect(6,13,3,2,ink);rect(23,13,3,2,ink)
    elif name=="pump":
        foot(4,24);block(6,9,19,16,blue,asphalt)
        line([(10,9),(10,5),(19,5),(19,10)],grey,3)
        oval(8,11,12,12,zinc);oval(10,13,8,8,asphalt)
        line([(14,17),(6,17),(4,21),(4,25)],orange,4)
        rect(22,14,6,6,grey);rect(26,13,3,8,zinc)
    elif name=="reel":
        foot(5,22);line([(9,25),(16,9),(23,25)],grey,3)
        oval(6,4,20,20,blue);oval(8,6,16,16,orange)
        oval(10,8,12,12,wood);oval(12,10,8,8,orange)
        oval(14,12,4,4,ink)
        line([(19,18),(25,22),(28,19)],orange)
        rect(25,15,4,6,asphalt)
    elif name=="auger":
        rect(14,12,4,15,asphalt)
        for y in range(14,26,4):line([(12,y+3),(20,y)],grey)
        block(10,5,13,9,orange,red)
        rect(4,8,24,3,asphalt)
        for x in (3,25):rect(x,7,4,6,grey)
        rect(12,4,7,6,yellow)
    elif name=="spanner":
        line([(7,25),(22,10)],grey,6)
        line([(8,23),(21,10)],zinc)
        oval(3,20,9,9,grey);rect(6,23,3,3,ink)
        poly([(15,13),(15,7),(20,3),(22,3),(19,9),(23,12),(28,7),(28,13),(24,16),(19,16)],zinc)
        line([(17,12),(21,15)],grey)
    elif name=="drill":
        rect(13,13,7,12,asphalt);block(9,23,14,5,orange,red)
        block(8,6,19,11,orange,red)
        rect(5,8,6,7,asphalt);rect(2,10,4,3,grey)
        for x in (18,21):rect(x,9,2,5,asphalt)
        rect(11,17,4,3,yellow)
    elif name=="shovel":
        line([(9,22),(22,9)],wood,4)
        line([(20,8),(24,4),(27,8),(24,12),(20,8)],orange,3)
        poly([(3,28),(4,20),(10,14),(18,22),(12,28)],grey)
        poly([(3,28),(4,20),(10,14),(13,17)],zinc)
        line([(9,23),(14,17)],asphalt)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["ironworks."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["utility","street","maintenance",name],
        theme=["modern","urban"], file=f"portable/ironworks/{name}.png",
        preview=f"portable/ironworks/{name}.png", version="0.1.0", style="pixel-art",
        source="source/ironworks.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"ironworks.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Ironworks   /   Street utilities     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"ironworks-v0.1.0-contact-sheet.png")

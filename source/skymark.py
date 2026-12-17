"""Draw sixteen skymark glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/skymark")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["express","freight","satchel","capsule","stamp","bearing","telescope","flag","dirigible","weight","parachute","key","inkwell","itinerary","posthorn","altimeter"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    navy,blue,pink,copper,brown,ice="#2c315d","#526091","#ff8381","#db7934","#743f36","#d7ffff"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def seal(x,y):
        oval(x-4,y-4,9,9,brown)
        oval(x-3,y-4,7,7,red)
        rect(x-1,y-3,3,3,pink)
    if name=="express":
        rect(4,9,24,15,gold)
        poly([(4,9),(27,9),(16,20)],light)
        for i in range(4):
            line([(5+6*i,23),(7+6*i,21)],red)
        seal(16,17)
    elif name=="freight":
        rect(5,6,22,21,brown)
        for j in range(3):rect(6,7+6*j,20,5,copper)
        for x in (8,21):rect(x,6,3,21,navy)
        rect(12,11,8,9,light)
        line([(13,16),(16,13),(18,16)],teal)
        rect(15,14,2,5,teal)
        seal(23,22)
    elif name=="satchel":
        line([(9,13),(9,7),(13,4),(20,4),(23,7),(23,13)],brown,4)
        rect(4,11,24,16,brown)
        rect(6,16,20,10,copper)
        poly([(4,10),(27,10),(27,16),(16,21),(4,16)],navy)
        rect(5,11,22,2,blue)
        rect(13,15,6,8,gold);rect(15,17,2,4,light)
    elif name=="capsule":
        line([(8,23),(23,8)],teal,10)
        line([(7,21),(21,7)],sky,3)
        for x,y in [(8,23),(23,8)]:
            line([(x-4,y-4),(x+4,y+4)],copper,5)
            line([(x-4,y-5),(x+4,y+3)],light)
        seal(15,16)
    elif name=="stamp":
        for i in range(5):
            for x in [6,24]:rect(x,5+5*i,3,3,blue)
            for y in [4,25]:rect(6+i*4,y,3,3,blue)
        rect(7,5,19,22,blue);rect(9,7,15,18,red)
        oval(10,11,13,7,light);rect(14,19,5,3,light)
        line([(10,10),(10,17)],pink)
    elif name=="bearing":
        rect(13,3,6,6,copper)
        oval(5,6,22,22,gold);oval(7,8,18,18,navy)
        for x,y in [(15,9),(8,16),(22,16),(15,23)]:rect(x,y,2,2,sky)
        poly([(10,23),(14,14),(22,11),(18,19)],light)
        poly([(14,14),(22,11),(18,19)],red)
    elif name=="telescope":
        line([(6,25),(24,7)],brown,4)
        for x,y,w,c in [(6,25,5,brown),(10,21,7,copper),(15,16,9,navy),(20,11,11,gold)]:
            line([(x,y),(x+4,y-4)],c,w)
        line([(20,4),(27,11)],teal,4)
        line([(21,4),(27,10)],sky)
    elif name=="flag":
        rect(6,4,3,24,brown);rect(5,3,5,4,gold)
        poly([(9,6),(28,10),(9,21)],red)
        poly([(10,10),(22,11),(10,16)],light)
    elif name=="dirigible":
        rect(12,19,10,6,brown)
        for x in [13,18]:rect(x,20,3,3,sky)
        poly([(20,13),(28,5),(28,20)],red)
        oval(3,6,23,13,navy)
        rect(4,11,21,4,light)
        for x in [9,19]:rect(x,7,2,11,gold)
        line([(13,12),(16,14)],red)
    elif name=="weight":
        oval(11,3,10,11,gold);oval(14,5,4,7,navy)
        poly([(10,11),(22,11),(27,26),(5,26)],blue)
        rect(5,24,23,3,navy)
        poly([(16,12),(21,18),(16,23),(11,18)],gold)
        rect(15,16,3,4,light)
    elif name=="parachute":
        for x in [4,16,27]:line([(x,13),(16,24)],brown)
        poly([(3,14),(7,7),(12,4),(20,4),(25,7),(28,14)],red)
        poly([(11,14),(15,4),(17,4),(21,14)],light)
        rect(11,20,10,8,copper);rect(15,20,2,8,light)
    elif name=="key":
        line([(6,26),(22,10)],copper,5)
        line([(5,25),(21,9)],gold)
        line([(8,23),(12,27)],gold,4)
        line([(12,19),(16,23)],gold,3)
        oval(14,4,14,14,gold);oval(17,7,8,8,teal)
        rect(20,8,3,5,sky)
    elif name=="inkwell":
        poly([(12,19),(15,9),(26,3),(24,13),(19,15),(21,11)],sky)
        line([(12,21),(23,7)],teal)
        rect(8,15,10,5,gold);rect(5,19,16,9,navy)
        rect(7,20,3,5,blue);rect(12,21,7,4,light)
    elif name=="itinerary":
        poly([(4,6),(11,9),(20,5),(27,8),(27,26),(20,23),(11,27),(4,24)],sky)
        poly([(11,9),(20,5),(20,23),(11,27)],gold)
        line([(6,21),(11,15),(16,18),(23,11)],teal)
        oval(5,19,5,5,navy);seal(22,11)
    elif name=="posthorn":
        oval(6,10,17,17,copper);oval(10,14,9,9,navy)
        line([(5,9),(14,12),(23,12)],gold,4)
        poly([(16,11),(27,4),(27,20)],gold)
        rect(25,4,3,16,brown);rect(4,6,3,6,brown)
        rect(9,22,4,3,red)
    else:
        for x in (5,23):rect(x,13,4,12,copper)
        rect(4,23,24,4,navy)
        oval(7,6,18,18,gold);oval(9,8,14,14,teal)
        poly([(10,16),(12,10),(19,10),(22,16)],sky)
        line([(11,16),(21,16)],navy)
        line([(16,17),(20,11)],red)
        rect(15,14,3,4,light)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["skymark."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["courier","airship","inventory",name],
        theme=["fantasy","travel"], file=f"portable/skymark/{name}.png",
        preview=f"portable/skymark/{name}.png", version="0.1.0", style="pixel-art",
        source="source/skymark.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"skymark.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Skymark   /   Airmail     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"skymark-v0.1.0-contact-sheet.png")

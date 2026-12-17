"""Draw sixteen orbitglass glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/orbitglass")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["quadrant","astrolabe","sundial","orrery","lunar","eclipse","comet","cluster","telescope","prism","mirror","lens","logbook","compasses","chart","hourglass"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    navy,iris,lav,silver,brass,copper="#2a3759","#745aa5","#bf9deb","#b7d5e0","#d68831","#a75743"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w,joint="curve")
    def jewel(x,y,c):
        oval(x-2,y-2,5,5,c);rect(x-1,y-1,2,1,light)
    def cross(x,y,c):
        rect(x-3,y,7,1,c);rect(x,y-3,1,7,c)
    def ring(x,y,w,h,c,n=2):
        draw.ellipse((x,y,x+w-1,y+h-1),outline=c,width=n)
    if name=="quadrant":
        poly([(5,4),(27,5),(26,13),(21,21),(13,26),(5,27)],brass)
        poly([(8,8),(23,8),(18,18),(8,23)],navy)
        line([(6,5),(17,24)],gold,1);jewel(18,25,teal)
        line([(4,3),(28,3)],light)
        for x,y in ((9,24),(14,22),(21,17),(24,12)):
            rect(x,y,2,2,light)
    elif name=="astrolabe":
        ring(12,2,8,7,gold)
        oval(4,6,24,24,brass);oval(6,8,20,20,navy)
        ring(8,10,16,16,gold,1);ring(11,11,10,15,silver,1)
        line([(6,23),(25,12)],gold);jewel(16,17,red)
    elif name=="sundial":
        oval(3,12,26,15,copper);oval(3,10,26,14,gold)
        oval(5,12,22,10,brass)
        for x,y in ((7,17),(10,20),(15,21),(20,19),(23,16)):
            rect(x,y,2,2,light)
        poly([(10,17),(15,5),(17,17)],silver)
        poly([(15,5),(17,17),(23,19)],navy)
    elif name=="orrery":
        rect(15,9,2,18,brass);rect(9,26,14,3,gold)
        ring(3,10,26,11,silver);ring(8,4,15,21,lav,1)
        oval(12,11,9,9,gold);cross(15,14,light)
        jewel(6,12,sky);jewel(22,8,red);jewel(24,19,teal)
    elif name=="lunar":
        rect(6,5,20,23,navy)
        for y in (4,25):
            rect(4,y,24,3,copper)
        oval(9,9,13,13,silver);oval(13,8,11,12,navy)
        cross(21,16,gold);rect(19,9,2,2,light)
    elif name=="eclipse":
        for a,b in ((12,0),(0,12),(9,9),(9,-9)):
            line([(16-a,16-b),(16+a,16+b)],brass)
        oval(6,6,21,21,gold)
        oval(8,9,18,18,navy)
        cross(9,9,light)
    elif name=="comet":
        poly([(3,20),(11,12),(28,4),(17,15),(26,12),(14,27)],iris)
        line([(10,20),(22,10)],lav)
        oval(3,14,15,15,navy);oval(5,16,10,10,sky)
        cross(9,20,light)
    elif name=="cluster":
        pts=[(5,10),(10,20),(18,17),(24,24),(25,10),(18,17),(15,5)]
        line(pts,navy)
        for x,y in pts:
            jewel(x,y,iris)
        cross(11,10,brass)
    elif name=="telescope":
        for x in (6,16,25):
            line([(15,15),(x,28)],copper)
        line([(4,19),(24,7)],brass,5)
        line([(13,13),(24,7)],gold,8)
        line([(22,3),(28,12)],teal,3)
        line([(3,16),(6,21)],silver,3)
        jewel(15,16,lav)
    elif name=="prism":
        poly([(4,24),(10,6),(17,6),(24,24)],iris)
        poly([(4,24),(10,6),(16,24)],sky)
        poly([(7,21),(10,10),(12,21)],light)
        rect(2,15,8,2,silver)
        for j,c in enumerate((red,gold,teal,lav)):
            line([(18,16),(28,10+j*4)],c)
    elif name=="mirror":
        rect(14,16,4,11,brass);rect(8,26,16,3,copper)
        ring(5,8,22,16,gold)
        oval(8,3,16,19,brass);oval(10,5,12,15,teal)
        line([(12,14),(17,7)],sky)
        cross(17,14,light)
    elif name=="lens":
        oval(4,5,24,23,lav);oval(8,7,18,19,teal)
        oval(11,9,12,14,sky)
        line([(11,21),(21,11)],silver)
        cross(13,12,light)
    elif name=="logbook":
        rect(5,6,22,22,navy);rect(5,4,22,22,iris)
        rect(7,4,3,22,brass);rect(15,22,5,7,red)
        line([(13,17),(16,11),(21,15),(23,8)],lav,1)
        for x,y in ((13,17),(16,11),(21,15),(23,8)):
            rect(x,y,2,2,light)
    elif name=="compasses":
        for x in (6,26):
            line([(16,8),(x,27)],navy,4)
            line([(16,8),(x,25)],brass)
        rect(7,16,19,3,iris)
        oval(11,3,11,10,copper);jewel(16,7,gold)
    elif name=="chart":
        rect(5,4,22,24,navy)
        ring(7,7,18,18,teal,1)
        line([(16,5),(16,26)],lav,1);line([(6,16),(25,16)],lav,1)
        line([(9,17),(13,11),(18,14),(22,9)],silver)
        cross(19,20,gold);rect(8,22,2,2,sky)
    elif name=="hourglass":
        poly([(6,6),(25,6),(17,16),(25,26),(6,26),(14,16)],navy)
        poly([(10,9),(21,9),(15,15)],gold)
        poly([(9,24),(15,19),(22,24)],gold)
        rect(15,13,1,8,brass)
        for y in (3,25):
            rect(4,y,24,4,copper);rect(4,y,24,1,brass)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["orbitglass."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["astronomy","instrument","icon",name],
        theme=["fantasy","astronomy"], file=f"portable/orbitglass/{name}.png",
        preview=f"portable/orbitglass/{name}.png", version="0.1.0", style="pixel-art",
        source="source/orbitglass.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"orbitglass.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Orbitglass   /   Observatory     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"orbitglass-v0.1.0-contact-sheet.png")

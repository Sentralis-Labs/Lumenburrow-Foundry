"""Draw sixteen friezegold glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/friezegold")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["swallow","dolphin","lily","tides","horns","rosette","urn","eye","olive","sunboat","lion","loom","ibex","labyrinth","grain","wheel"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    from math import sin,cos,pi
    lapis,sea,patina,coal,earth,oxide,red,ochre,fleece="#395e9e","#157683","#55b79e","#401f35","#9e4035","#c14c2f","#f16c38","#f7ac3a","#f7d082"
    def stroke(p,c,w=2):
        draw.line(p,c,width=w)
    def ray(a,r):
        return (round(16+r*cos(a)),round(16+r*sin(a)))
    def curl(x,y,s,c):
        stroke([(x+s*u,y+v) for u,v in [(0,0),(0,-2),(3,-2),(3,2),(-2,2),(-2,-5),(5,-5),(5,5),(-5,5)]],c)
    def seed(x,y,c):
        poly([(x,y-3),(x+2,y),(x,y+3),(x-2,y)],c)
    if name=="swallow":
        poly([(4,11),(13,12),(18,4),(25,3),(18,10),(17,14),(24,21),(24,28),(14,18),(6,22),(9,16)],lapis)
        poly([(8,15),(20,12),(28,14),(17,17)],oxide)
        rect(21,13,2,2,fleece)
        stroke([(16,11),(20,6)],patina)
        stroke([(16,18),(22,23)],patina)
    elif name=="dolphin":
        poly([(5,18),(9,10),(17,8),(13,4),(20,6),(22,10),(26,13),(29,14),(27,17),(22,17),(14,23),(15,18),(9,17),(6,23),(10,26),(3,27)],lapis)
        stroke([(8,17),(14,15),(19,17),(25,16)],patina)
        rect(21,12,2,2,ochre)
        for x,y in [(4,8),(10,5),(22,23)]:seed(x,y,sea)
    elif name=="lily":
        for s in [-1,1]:
            poly([(16,15),(16+s*9,3),(16+s*11,8),(16+s*6,15)],oxide)
            poly([(16,26),(16+12*s,15),(16+10*s,23)],sea)
            stroke([(16,14),(16+7*s,9)],red)
        rect(15,13,3,15,sea)
        poly([(16,3),(20,10),(16,17),(12,10)],ochre)
    elif name=="tides":
        curl(8,11,1,sea);curl(23,21,-1,oxide)
        stroke([(3,18),(13,18),(18,13),(28,13)],ochre)
        seed(8,24,red);seed(23,7,sea)
    elif name=="horns":
        for s in [-1,1]:
            poly([(16,22),(16+7*s,14),(16+12*s,4),(16+11*s,18),(16+7*s,25),(16,25)],earth)
            stroke([(16+8*s,17),(16+11*s,11)],ochre)
        rect(6,24,21,3,oxide)
        oval(11,5,11,11,ochre);oval(13,7,7,7,red)
    elif name=="rosette":
        for j in range(8):
            a=pi*j/4
            poly([ray(a,3),ray(a-.34,9),ray(a,13),ray(a+.34,9)],oxide if j%2 else sea)
        oval(11,11,11,11,ochre);oval(13,13,7,7,earth)
    elif name=="urn":
        for x in (4,18):
            oval(x,8,10,12,earth);oval(x+2,10,6,8,fleece)
        poly([(10,4),(22,4),(20,9),(24,13),(19,26),(13,26),(8,13),(12,9)],oxide)
        rect(9,4,14,3,lapis);rect(11,25,10,3,earth)
        rect(10,13,13,5,ochre);stroke([(10,14),(13,17),(16,14),(19,17),(22,14)],earth)
    elif name=="eye":
        poly([(3,16),(11,8),(21,8),(29,16),(21,24),(11,24)],lapis)
        poly([(5,16),(13,11),(19,11),(27,16),(18,21),(14,21)],fleece)
        oval(11,11,11,11,sea);oval(13,13,7,7,coal);rect(16,13,2,2,ochre)
        for x in [10,16,22]:rect(x,24,2,4,oxide)
    elif name=="olive":
        stroke([(7,28),(11,17),(21,5)],earth)
        for x,y in [(9,20),(13,14),(18,8)]:
            poly([(x,y),(x-5,y-4),(x-4,y-6),(x,y-4)],sea)
            poly([(x,y),(x+9,y-3),(x+6,y+2)],patina)
            oval(x+3,y+2,5,6,lapis)
    elif name=="sunboat":
        oval(10,4,12,12,ochre);oval(13,7,6,6,oxide)
        poly([(3,13),(10,18),(22,18),(28,13),(24,22),(8,22)],oxide)
        for j in range(4):
            stroke([(10+j*4,19),(7+j*4,25)],ochre)
        stroke([(4,26),(10,24),(16,27),(23,24),(27,26)],sea)
    elif name=="lion":
        poly([(4,4),(12,7),(16,5),(20,7),(28,4),(26,19),(16,29),(6,19)],oxide)
        poly([(6,10),(14,11),(16,9),(20,11),(26,10),(20,21),(16,25),(12,21)],ochre)
        for x in [10,19]:rect(x,12,4,3,lapis)
        poly([(12,17),(20,17),(16,21)],earth)
        stroke([(13,22),(16,21),(19,22)],earth,1)
    elif name=="loom":
        for j in range(4):
            x=5+6*j
            stroke([(x,5),(x,25)],earth)
            seed(x,25,red)
        for j in range(3):
            y=8+j*5
            stroke([(4,y),(10,y+3),(16,y),(22,y+3),(28,y)],sea if j!=1 else ochre,3)
        rect(3,4,26,3,oxide)
    elif name=="ibex":
        stroke([(8,15),(4,11),(5,6),(12,4),(21,10)],earth)
        stroke([(14,13),(10,9),(16,6),(23,10)],ochre)
        poly([(4,16),(14,17),(20,9),(24,9),(28,14),(21,14),(18,22),(7,21)],oxide)
        rect(22,10,2,2,coal)
        for x in [8,16]:stroke([(x,20),(x-2,24),(x+1,27)],earth)
    elif name=="labyrinth":
        stroke([(15,28),(4,28),(4,4),(27,4),(27,27),(19,27),(19,22),(23,22),(23,9),(9,9),(9,23),(14,23),(14,14),(18,14),(18,18)],sea,3)
        rect(16,16,5,5,oxide)
    elif name=="grain":
        for j in range(3):
            x=8+j*8
            y=6+(j%2)*-2
            stroke([(16,27),(x,17),(x,y)],earth)
            for k in range(3):
                for s in [-1,1]:
                    stroke([(x,y+4*k+4),(x+s*3,y+4*k)],ochre if k%2 else oxide,2)
        rect(11,23,11,3,lapis)
    else:
        oval(6,6,21,21,oxide);oval(9,9,15,15,ochre)
        for j in range(6):
            a=j*pi/3
            stroke([ray(a,3),ray(a,12)],earth)
            poly([ray(a-.16,10),ray(a,13),ray(a+.16,10)],sea)
        oval(12,12,9,9,sea);oval(14,14,5,5,fleece)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["friezegold."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["fresco","ornament","wall",name],
        theme=["ancient","fantasy"], file=f"portable/friezegold/{name}.png",
        preview=f"portable/friezegold/{name}.png", version="0.1.0", style="pixel-art",
        source="source/friezegold.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"friezegold.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Friezegold   /   Palace motifs     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"friezegold-v0.1.0-contact-sheet.png")

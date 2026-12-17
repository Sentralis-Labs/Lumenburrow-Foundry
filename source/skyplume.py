"""Draw sixteen skyplume sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/skyplume")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["carrier","nest","fisher","chick","shelf","pad","windbreak","sling","handler","whistle","egg","hatch","vane","perch","dispatch","plume"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,stone,ash,cloud,cream,wood,honey,red,teal,jade="#1d1d35","#454467","#817d98","#cec6b7","#fff5d9","#88422c","#ffb53c","#cc4146","#126061","#42b6a3"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def crest(x,y,s=1):
        poly([(x-4,y),(x-4,y-7),(x,y-4),(x+4,y-7),(x+4,y)],cloud)
        oval(x-4,y-4,9,9,cream)
        poly([(x-3*s,y),(x-7*s,y+2),(x-5*s,y+5),(x-s,y+1)],honey)
        rect(x-s-1,y-2,2,2,ink)
    if name=="carrier":
        line([(21,22),(27,17),(27,12)],wood)
        for x in (9,18):rect(x,20,3,8,honey)
        oval(7,12,17,12,wood)
        poly([(13,17),(26,10),(22,19),(14,21)],teal)
        line([(14,18),(23,14)],jade)
        rect(13,8,9,6,red)
        rect(16,8,2,6,honey)
        crest(10,12)
    elif name=="nest":
        for x,s in [(10,-1),(22,1)]:
            oval(x-6,12,12,13,stone)
            crest(x,12,s)
        poly([(3,20),(28,20),(24,27),(8,27)],wood)
        for x in (7,13,19):line([(x,21),(x+4,25)],honey)
    elif name=="fisher":
        poly([(11,16),(15,3),(18,11),(29,5),(25,17),(17,21)],stone)
        line([(17,16),(26,10)],ash)
        oval(9,14,13,7,wood)
        crest(10,18)
        oval(10,23,11,5,jade)
        poly([(19,25),(25,22),(25,28)],teal)
        rect(12,24,2,2,ink)
    elif name=="chick":
        oval(10,16,13,12,wood)
        oval(18,18,7,6,cloud)
        crest(14,15)
        for x in (9,16):rect(x,26,4,2,honey)
    elif name=="shelf":
        poly([(5,11),(27,11),(18,27),(10,24)],stone)
        poly([(7,13),(17,15),(12,24)],ash)
        oval(3,6,26,11,wood)
        oval(6,6,20,8,honey)
        for x in (8,14,20):line([(x,15),(x+4,11)],wood)
    elif name=="pad":
        rect(3,17,26,10,stone)
        poly([(8,8),(23,8),(28,18),(3,18)],ash)
        for x in (8,11,19,22):rect(x,11,2,6,honey)
        for i in range(3):rect(11-i,19+i*3,10+i*2,2,cloud)
    elif name=="windbreak":
        for i in range(5):rect(5,8+3*i,22,3,honey if i==1 else teal)
        for x in (4,15,25):
            rect(x,6,3,22,wood)
            poly([(x-1,7),(x+1,3),(x+3,7)],honey)
    elif name=="sling":
        line([(6,18),(15,5),(25,18)],wood)
        rect(10,12,12,9,red)
        rect(14,12,3,9,cream)
        poly([(4,17),(27,17),(23,27),(8,27)],teal)
        rect(5,18,22,2,honey)
        rect(7,23,18,2,jade)
    elif name=="handler":
        for x in (10,17):rect(x,19,4,9,wood)
        rect(9,13,13,10,teal)
        line([(20,16),(26,13),(26,8)],wood,4)
        oval(9,5,12,11,honey)
        rect(17,10,2,2,ink)
        rect(7,5,16,4,red)
        line([(11,6),(6,3)],cream,3)
        rect(10,15,11,2,jade)
    elif name=="whistle":
        line([(14,16),(6,18),(5,24),(11,27),(17,23)],red)
        oval(11,12,13,13,honey)
        poly([(11,18),(5,7),(10,5),(20,14)],honey)
        oval(14,15,7,7,wood)
        rect(7,9,5,2,cream)
    elif name=="egg":
        oval(8,6,16,22,cloud)
        oval(10,7,11,17,cream)
        for x,y in [(12,19),(17,13),(17,22)]:oval(x,y,3,3,ash)
    elif name=="hatch":
        crest(16,12)
        poly([(6,15),(11,20),(15,16),(20,20),(25,15),(22,25),(17,27),(11,26)],cloud)
        rect(13,22,5,2,cream)
    elif name=="vane":
        rect(14,4,3,24,wood)
        poly([(17,6),(27,10),(17,14)],red)
        line([(6,18),(26,18)],honey)
        poly([(4,18),(11,14),(11,22)],honey)
    elif name=="perch":
        rect(9,24,14,4,stone)
        line([(8,11),(16,18),(24,11)],wood)
        rect(14,11,4,15,wood)
        rect(4,7,24,6,teal)
        for x in (7,22):rect(x,7,3,6,honey)
    elif name=="dispatch":
        rect(5,9,22,18,ash)
        rect(6,10,20,16,cloud)
        poly([(5,10),(26,10),(16,21)],cream)
        oval(12,16,8,8,red)
        rect(15,18,2,4,honey)
    else:
        poly([(7,22),(9,12),(19,5),(27,3),(23,14),(14,22)],teal)
        line([(11,17),(19,10),(25,6)],jade,4)
        line([(5,27),(20,11)],honey)
        line([(16,15),(24,15)],cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["skyplume."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["griffin","courier","cliff",name],
        theme=["fantasy","medieval"], file=f"portable/skyplume/{name}.png",
        preview=f"portable/skyplume/{name}.png", version="0.1.0", style="pixel-art",
        source="source/skyplume.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"skyplume.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Skyplume   /   Griffin roost     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"skyplume-v0.1.0-contact-sheet.png")

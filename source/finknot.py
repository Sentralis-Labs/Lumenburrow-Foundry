"""Draw sixteen finknot glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/finknot")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["float","hook","sinker","spinner","minnow","fly","frog","worm","net","creel","tackle","line","pliers","bell","rod","pail"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    moss,reed,clay,coral,milk,navy,sea,steel,blue="#457356","#aac953","#90432e","#fb5644","#fff2c5","#202744","#278b89","#afb9ce","#415274"
    def stroke(p,c,w=2):
        draw.line(p,c,width=w)
    def dot(x,y,r,c):
        oval(x-r,y-r,r*2+1,r*2+1,c)
    def eye(x,y):
        dot(x,y,2,navy);rect(x-1,y-1,2,2,milk)
    if name=="float":
        rect(14,3,4,26,navy);rect(15,3,2,7,coral)
        oval(8,7,16,18,navy);oval(9,8,14,16,milk)
        draw.pieslice((9,8,22,22),180,360,coral);rect(9,14,14,2,navy)
        rect(12,10,3,2,milk)
    elif name=="hook":
        p=[(22,9),(22,21),(18,26),(11,26),(6,21),(6,13)]
        stroke(p,navy,5);stroke(p,steel,2)
        poly([(4,15),(6,10),(12,18)],blue)
        dot(22,7,4,steel);dot(22,7,2,navy)
    elif name=="sinker":
        dot(16,7,4,blue);dot(16,7,2,steel)
        poly([(6,21),(14,9),(18,9),(26,21),(22,27),(10,27)],navy)
        poly([(7,21),(15,10),(17,10),(21,24),(11,24)],steel)
        stroke([(13,18),(16,13)],milk)
    elif name=="spinner":
        stroke([(6,24),(24,6)],steel)
        dot(24,6,3,coral);dot(9,22,3,reed)
        poly([(10,18),(14,7),(21,7),(24,14),(17,21)],gold)
        stroke([(12,17),(16,10),(20,10)],milk)
        stroke([(4,20),(6,26),(13,26)],steel)
    elif name=="minnow":
        poly([(3,10),(11,15),(4,24)],coral)
        oval(8,10,21,13,sea);oval(9,14,19,9,navy);oval(10,15,17,7,milk)
        stroke([(9,14),(14,11),(24,11)],reed)
        eye(23,15);stroke([(15,22),(15,26),(19,25)],steel)
    elif name=="fly":
        oval(4,5,11,17,sea);oval(5,6,9,15,sky);oval(12,3,11,17,blue);oval(13,4,9,15,milk)
        poly([(3,14),(11,18),(4,23)],gold)
        stroke([(9,19),(22,16),(25,21),(18,25),(16,23)],steel)
        stroke([(10,18),(21,16)],coral,5)
        rect(14,15,2,6,navy);eye(23,16)
    elif name=="frog":
        for y in (8,24):
            stroke([(15,16),(9,y),(4,y+2)],moss,4)
        oval(8,9,19,15,moss);oval(10,11,14,10,reed)
        eye(23,12);eye(23,20);rect(13,14,4,3,sea)
    elif name=="worm":
        p=[(5,18),(5,10),(10,6),(15,9),(12,21),(17,26),(25,23),(26,14)]
        stroke(p,navy,6);stroke(p,coral,4)
        for x,y in [(5,13),(14,12),(13,19),(25,19)]:
            rect(x-2,y,5,2,gold)
    elif name=="net":
        stroke([(16,16),(26,26)],clay,5)
        dot(13,13,10,navy);dot(13,13,8,sea)
        for j in (9,13,17):
            rect(j,7,1,13,sky);rect(7,j,13,1,sky)
        rect(24,22,2,4,gold)
    elif name=="creel":
        stroke([(6,15),(9,6),(21,6),(26,15)],clay,3)
        oval(4,11,24,17,clay);rect(5,13,22,9,gold)
        for j in (9,14,19,24):
            rect(j,13,2,11,wood)
        rect(4,11,24,4,reed);rect(5,18,22,2,milk)
        rect(13,11,6,6,navy)
    elif name=="tackle":
        rect(10,5,13,7,navy);rect(12,7,9,4,steel)
        rect(3,10,26,16,navy);rect(4,11,24,6,coral)
        rect(4,18,24,6,sea);rect(6,12,17,2,milk)
        for x in (7,21):
            rect(x,16,4,5,gold)
    elif name=="line":
        oval(5,17,22,11,blue);rect(7,9,18,13,sea)
        for j in range(3):
            rect(7,14+j*3,18,1,sky)
        oval(5,4,22,11,steel);oval(10,6,12,7,navy)
        stroke([(17,19),(28,23),(25,27)],sky,1)
    elif name=="pliers":
        for x in (6,26):
            stroke([(x,26),(16,14),(31-x,7),(21 if x==6 else 10,4)],steel,3)
            stroke([(x,26),(16,16)],coral,5)
        dot(16,14,4,navy);dot(16,14,2,steel)
    elif name=="bell":
        stroke([(6,26),(16,10),(24,26)],steel,3)
        rect(14,4,4,9,navy)
        for x in (8,22):
            dot(x,10,6 if x==8 else 5,gold)
            rect(x-2,7,3,2,milk);rect(x,11,2,4,clay)
    elif name=="rod":
        stroke([(4,27),(19,8),(27,5)],clay,3)
        stroke([(5,26),(10,20)],moss,5)
        stroke([(15,14),(20,8),(27,5)],gold,1)
        rect(26,6,1,16,steel)
        dot(15,21,4,blue);dot(15,21,2,sky);rect(25,21,3,5,coral)
    elif name=="pail":
        stroke([(6,15),(10,5),(21,5),(26,15)],steel)
        poly([(4,12),(28,12),(23,27),(8,27)],sea)
        oval(4,8,25,9,steel);oval(6,10,21,5,navy)
        oval(9,12,16,3,sky);rect(11,18,3,7,sky)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["finknot."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["inventory","fishing","tackle",name],
        theme=["rural","marsh"], file=f"portable/finknot/{name}.png",
        preview=f"portable/finknot/{name}.png", version="0.1.0", style="pixel-art",
        source="source/finknot.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"finknot.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Finknot   /   Fishing tackle     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"finknot-v0.1.0-contact-sheet.png")

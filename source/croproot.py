"""Draw sixteen croproot sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/croproot")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["rows","potatoes","carrot","beet","bunch","fork","sieve","crate","cellar","aisle","bin","clamp","hatch","shelf","grower","sack"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    soil,dirt,clay,woodgrain,straw,cream,olive,leaf,lime,beet,berry,orange,iron="#4c2a31","#764132","#a85934","#cb7c42","#efaf56","#ffda8a","#355441","#619044","#a5c852","#823554","#c74555","#ef6a2d","#586075"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def top(x,y):
        poly([(x,y),(x-4,y-2),(x-5,y-6),(x-2,y-5)],olive)
        poly([(x,y),(x+1,y-6),(x+5,y-7),(x+4,y-3)],leaf)
        rect(x-1,y-6,2,6,lime)
    def tuber(x,y):
        oval(x-4,y-3,8,7,woodgrain)
        oval(x-3,y-3,6,5,straw)
        rect(x-2,y-2,2,2,dirt)
    if name=="rows":
        poly([(3,25),(8,9),(24,9),(29,25),(26,28),(4,28)],soil)
        for x in (9,16,23):
            line([(x,10),(x,25)],clay,5)
            top(x,11)
            top(x,19)
    elif name=="potatoes":
        oval(3,15,26,13,dirt)
        for x,y in [(8,20),(13,15),(20,14),(25,19),(16,23)]:tuber(x,y)
    elif name=="carrot":
        poly([(9,12),(22,12),(18,22),(13,28)],orange)
        for y in (15,19,22):rect(13,y,4,1,clay)
        top(16,13)
        top(13,10)
    elif name=="beet":
        oval(7,11,18,14,beet)
        oval(10,11,14,10,berry)
        line([(16,22),(17,25),(13,28)],beet)
        top(13,12)
        top(20,11)
    elif name=="bunch":
        for x in (9,16,23):
            poly([(x-4,10),(x+4,10),(x+1,27)],straw)
            line([(x,18),(x+1,25)],cream,1)
            top(x,11)
        rect(6,14,20,4,clay)
        rect(12,13,5,6,dirt)
    elif name=="fork":
        line([(15,19),(22,5)],woodgrain,3)
        line([(17,4),(26,8)],dirt,3)
        for x in range(7,23,4):
            y=17+(x-7)//3
            line([(x,y),(x-3,y+6)],iron)
        line([(6,16),(22,21)],iron,3)
    elif name=="sieve":
        for x in (5,24):rect(x,9,3,19,dirt)
        rect(5,7,22,14,clay)
        rect(7,9,18,10,iron)
        for x in range(9,25,4):rect(x,9,1,10,soil)
        for y in (12,16):rect(7,y,18,1,soil)
        tuber(12,12)
        tuber(21,15)
    elif name=="crate":
        for x in (9,16,23):
            oval(x-4,11,8,10,berry)
            top(x,12)
        rect(5,18,22,10,dirt)
        for y in [18,24]:rect(5,y,22,3,woodgrain)
    elif name=="cellar":
        poly([(3,27),(9,8),(23,8),(29,27)],dirt)
        poly([(3,25),(9,6),(23,6),(29,25),(22,12),(10,12)],leaf)
        rect(9,11,15,17,clay)
        rect(12,14,9,14,ink)
        rect(8,10,17,4,woodgrain)
    elif name=="aisle":
        rect(5,5,22,23,soil)
        for i in range(3):
            x,y=5+i*3,6+i*3
            for u in [x,30-x]:rect(u,y,2,22-y-i*2,clay)
            rect(x,y,32-2*x,2,woodgrain)
        line([(7,27),(14,21),(18,21),(25,27)],straw)
    elif name=="bin":
        for x in (10,17,22):tuber(x,9)
        rect(5,11,22,16,soil)
        for y in range(11,27,4):rect(4,y,24,2,woodgrain)
        for x in [6,23]:rect(x,9,3,19,dirt)
    elif name=="clamp":
        rect(5,7,22,20,dirt)
        for y in range(9,26,4):rect(6,y,20,3,straw)
        rect(4,5,24,4,clay)
        for x in [9,20]:
            rect(x,5,3,22,iron)
            rect(x-1,13,5,5,soil)
    elif name=="hatch":
        poly([(3,26),(10,10),(22,10),(29,26)],clay)
        for x in range(8,27,4):line([(x,24),(8+x//2,11)],dirt)
        for x in [9,20]:rect(x,9,4,7,iron)
        draw.rectangle((12,18,20,23),outline=ink,width=2)
    elif name=="shelf":
        for x in (6,24):line([(x,5),(x,24)],woodgrain)
        for x in [10,16,22]:
            oval(x-3,14,7,10,woodgrain)
            oval(x-2,15,5,8,cream)
            rect(x-1,12,2,8,straw)
        rect(4,23,24,4,dirt)
        rect(4,5,24,3,clay)
    elif name=="grower":
        for x in [9,17]:rect(x,20,5,8,dirt)
        rect(9,13,13,10,olive)
        oval(11,5,11,10,woodgrain)
        rect(18,10,2,2,ink)
        oval(8,3,16,7,straw)
        rect(5,7,22,3,clay)
        line([(11,15),(14,19),(24,17)],lime,3)
        oval(20,15,9,9,berry)
        top(24,16)
    else:
        oval(7,10,18,18,straw)
        poly([(9,4),(23,4),(16,15)],woodgrain)
        rect(10,10,12,3,soil)
        poly([(12,17),(20,17),(15,25)],orange)
        rect(14,14,4,4,leaf)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["croproot."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["root","harvest","cellar",name],
        theme=["medieval","rural"], file=f"portable/croproot/{name}.png",
        preview=f"portable/croproot/{name}.png", version="0.1.0", style="pixel-art",
        source="source/croproot.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"croproot.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Croproot   /   Earthen stores     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"croproot-v0.1.0-contact-sheet.png")

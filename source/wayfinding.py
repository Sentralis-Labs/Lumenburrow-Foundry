"""Draw four wayfinding glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/wayfinding")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#261f31", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (128, 32))
records = {}
for i, name in enumerate(["inn", "water", "market", "stable"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    if name == "inn":
        rect(3,8,5,19,ink)
        rect(4,10,2,14,wood)
        rect(4,9,3,2,gold)
        rect(7,12,9,6,ink)
        rect(8,13,6,3,light)
        rect(7,16,21,8,ink)
        rect(7,19,19,3,wood)
        rect(7,18,19,1,gold)
        rect(13,13,14,9,ink)
        rect(14,14,12,6,teal)
        rect(15,14,9,2,sky)
        rect(18,17,3,3,light)
        rect(24,12,5,15,ink)
        rect(25,13,3,2,gold)
        rect(25,15,2,10,wood)
    elif name == "water":
        for y,r in enumerate([1,1,2,2,3,4,4,5,6,6,7,8,8,9,9,10,10,10,10,10,9,9,8,7,6,4],3):
            rect(16-r,y,2*r,1,ink)
            if r>2 and y<27:
                rect(18-r,y,2*r-4,1,teal)
            if r>4 and y<23:
                rect(19-r,y,2*r-8,1,sky)
        for x,y in [(13,13),(12,15),(11,17),(10,19)]:
            rect(x,y,2,2,light)
        rect(19,23,2,1,sky)
    elif name == "market":
        rect(5,11,22,17,ink)
        rect(7,14,18,11,shadow)
        rect(7,20,18,6,wood)
        rect(6,20,20,2,gold)
        rect(8,17,4,3,red)
        rect(13,16,4,4,gold)
        rect(20,17,3,3,teal)
        for y in range(5,16):
            left = max(3,7-(y-5)//2)
            rect(left,y,32-left*2,1,ink)
            if 7<=y<=13:
                for x in range(left+1,31-left):
                    band = (x-left-1)*5//(30-2*left)
                    rect(x,y,1,1,light if band%2 else red)
        for x in range(4,28,5):
            rect(x,14,4,1,wood if x%2==0 else gold)
    else:
        for x in (5,19):
            rect(x,4,8,5,ink)
            rect(x+1,5,6,3,light)
        for y in range(8,29):
            inset = max(0,(y-19)//2) + max(0,y-25)
            for x in range(4+inset,28-inset):
                d = abs(x-15.5)
                if y<21 and d<4.5-(max(0,y-17)//2):
                    continue
                c = ink if d>=10-inset or y>=27 or (y<22 and d<6-(max(0,y-17)//2)) else gold
                rect(x,y,1,1,c)
        for x,y in [(7,10),(7,15),(8,20),(12,24)]:
            for a in (x,30-x):
                rect(a,y,2,2,wood)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["wayfinding."+name] = dict(
        name=name.title(), description=f"Pixel-art {name} wayfinding marker",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["map","marker","navigation",name],
        theme=["medieval","travel"], file=f"portable/wayfinding/{name}.png",
        preview=f"portable/wayfinding/{name}.png", version="0.1.0", style="pixel-art",
        source="source/wayfinding.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"wayfinding.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(800,480),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",22)
pen.text((28,20),"Wayfinding    /    32 px    •    v0.1.0    /    CC0 1.0",fill=light,font=font)
pen.rectangle((0,270,799,479),fill=light)
for i,key in enumerate(records):
    x=i*200
    icon=atlas.crop((i*32,0,i*32+32,32))
    for y in (70,280):
        sheet.paste(icon,(x+12,y+50),icon)
        big=icon.resize((128,128),Image.Resampling.NEAREST)
        sheet.paste(big,(x+52,y),big)
        pen.text((x+52,y+140),key.split(".")[1].title(),fill=light if y==70 else ink,font=font)
sheet.save(out/"wayfinding-v0.1.0-contact-sheet.png")

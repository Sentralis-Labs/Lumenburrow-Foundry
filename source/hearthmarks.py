"""Draw eight craft glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/hearthmarks")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#261f31", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (256, 32))
records = {}
for i, name in enumerate(["baker","tailor","potter","herbalist","scribe","fisher","beekeeper","miller"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    if name == "baker":
        oval(3,10,26,16,ink)
        oval(5,12,22,12,wood)
        oval(5,12,22,9,gold)
        for x in (9,15,21):
            draw.line((x+1,13,x-2,17),light,2)
        for x in (11,18):
            rect(x-1,4,4,5,wood); rect(x,5,2,3,light)
            rect(x+1,8,2,2,gold)
    elif name == "tailor":
        rect(7,5,16,22,ink)
        rect(5,5,20,5,ink); rect(5,22,20,5,ink)
        rect(7,6,16,2,gold); rect(7,23,16,2,gold)
        rect(9,10,12,12,teal)
        for y in (11,15,19):
            draw.line((9,y+1,20,y-1),sky,2)
        draw.line((26,4,14,26),ink,4)
        draw.line((26,4,14,26),light,2)
        rect(24,6,1,2,shadow)
    elif name == "potter":
        oval(15,10,14,14,ink); oval(17,13,9,8,gold); oval(18,14,7,6,ink)
        oval(4,10,20,18,ink); rect(8,5,12,10,ink); rect(6,4,16,5,ink)
        oval(6,12,16,14,wood); rect(10,8,8,6,wood); rect(8,6,12,2,gold)
        rect(6,17,16,5,teal); rect(6,17,16,1,sky)
        for x in (8,13,18): rect(x,19,2,2,light)
        rect(9,13,2,3,gold)
    elif name == "herbalist":
        draw.line((16,25,15,10),ink,5)
        draw.line((16,24,15,11),teal,2)
        for x,y in [(10,6),(15,3),(19,7),(15,11),(10,10)]:
            oval(x,y,7,7,ink); oval(x+1,y+1,5,5,red)
        rect(14,8,5,5,gold); rect(15,8,2,2,light)
        for points in [[(16,22),(9,21),(4,15),(11,15)],[(16,23),(20,16),(27,15),(24,21)]]:
            poly(points,ink)
        poly([(14,21),(9,19),(7,16),(11,17)],sky)
        poly([(17,22),(21,17),(25,16),(23,20)],teal)
        rect(10,23,12,5,ink); rect(12,24,8,2,gold)
    elif name == "scribe":
        rect(5,19,15,9,ink); rect(8,15,9,5,ink)
        rect(7,21,11,5,teal); rect(7,21,4,2,sky); rect(9,16,7,2,gold)
        poly([(11,20),(13,11),(20,4),(28,3),(27,11),(24,14),(20,14),(21,16)],ink)
        poly([(14,16),(15,11),(21,6),(26,5),(25,10),(21,13)],light)
        draw.line((12,19,23,8),wood,2)
        rect(11,17,3,5,gold)
    elif name == "fisher":
        poly([(3,16),(9,9),(19,8),(23,13),(29,9),(28,23),(23,19),(17,24),(9,23)],ink)
        poly([(5,16),(10,11),(18,10),(23,15),(27,13),(26,19),(22,17),(17,22),(10,21)],teal)
        poly([(6,16),(10,11),(18,10),(20,13),(12,14)],sky)
        rect(9,13,4,4,ink); rect(9,13,2,2,light)
        poly([(14,15),(19,14),(17,19)],gold); rect(10,20,8,1,light)
        oval(4,5,5,5,sky); rect(5,6,2,2,light)
    elif name == "beekeeper":
        for y,w in [(5,10),(9,16),(13,20),(17,22),(21,24)]:
            rect(15-w//2,y,w+2,6,ink)
            rect(17-w//2,y+1,w-2,3,gold)
            rect(17-w//2,y+1,4,2,light)
        oval(12,17,8,9,ink); rect(12,21,8,5,ink)
        rect(14,20,4,5,wood)
    else:
        poly([(9,27),(12,10),(20,10),(23,27)],ink)
        poly([(11,25),(14,12),(18,12),(21,25)],wood)
        rect(15,21,3,5,ink)
        for a,b in [((6,4),(25,23)),((6,23),(25,4))]:
            draw.line((*a,*b),ink,6)
            draw.line((*a,*b),gold,3)
            draw.line((*a,*b),light,1)
        oval(12,10,8,8,ink); oval(14,12,4,4,gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["hearthmarks."+name] = dict(
        name=name.title(), description=f"Pixel-art {name} guild sign",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["village","trade","craft",name],
        theme=["medieval","travel"], file=f"portable/hearthmarks/{name}.png",
        preview=f"portable/hearthmarks/{name}.png", version="0.1.0", style="pixel-art",
        source="source/hearthmarks.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"hearthmarks.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,560),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Hearthmarks   /   Village trades     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
pen.rectangle((0,310,959,559),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if i<4 else ink,font=font)
sheet.save(out/"hearthmarks-v0.1.0-contact-sheet.png")

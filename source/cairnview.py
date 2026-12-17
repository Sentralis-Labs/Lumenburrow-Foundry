"""Draw sixteen cairnview glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/cairnview")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["drop","air","collapse","flood","tripod","shaft","pinch","ladder","steam","piton","cache","fork","spikes","bats","beacon","refuge"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    charcoal,iron,steel,amber,cream,lime,slime="#262640","#576079","#acbed4","#f58437","#f8dea6","#bddd6a","#42865d"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w,joint="curve")
    def ring(x,y,r,c):
        draw.ellipse((x-r,y-r,x+r,y+r),outline=c,width=2)
    def waves(y):
        for x in (4,12,20):
            line([(x,y),(x+4,y-2),(x+8,y)],sky)
    if name=="drop":
        poly([(3,5),(14,5),(14,12),(10,15),(9,24),(3,27)],iron)
        line([(3,5),(14,5),(13,10)],steel)
        line([(8,7),(21,7),(21,27)],gold,3)
        ring(8,7,4,amber);rect(18,23,7,3,cream)
    elif name=="air":
        for x,y in ((7,14),(15,9),(24,14)):
            oval(x-5,y-5,11,11,slime)
        rect(6,13,19,7,slime)
        for x in (10,17):
            rect(x,11,4,5,charcoal)
        for x in (7,14,21):
            line([(x,19),(x+3,23),(x,27)],lime)
    elif name=="collapse":
        poly([(3,4),(29,4),(29,10),(22,8),(19,13),(12,10),(8,15),(3,10)],iron)
        line([(13,4),(17,7),(13,11)],amber)
        for x,y in ((6,19),(14,15),(21,21)):
            poly([(x,y+4),(x+2,y),(x+6,y+1),(x+5,y+6)],steel)
    elif name=="flood":
        line([(5,20),(5,12),(11,5),(21,5),(27,12),(27,20)],iron,5)
        rect(3,18,26,9,teal);waves(20);waves(26)
        rect(14,8,3,7,amber)
    elif name=="tripod":
        for x in (5,16,27):
            line([(16,12),(x,27)],charcoal,3)
            line([(16,12),(x,24)],amber)
        rect(7,6,18,7,iron);rect(10,5,8,7,amber)
        rect(21,4,5,10,teal);rect(24,5,2,7,sky)
    elif name=="shaft":
        for x in (4,23):
            rect(x,5,5,22,iron)
            rect(x,5,5,4,steel)
        line([(16,4),(16,26)],amber,3)
        line([(10,18),(16,25),(22,18)],charcoal,3)
    elif name=="pinch":
        for s in (-1,1):
            poly([(16+s*13,5),(16+s*4,13),(16+s*4,19),(16+s*13,27)],iron)
            rect(15+s*5,13,3,7,amber)
        rect(15,9,2,15,charcoal)
        poly([(12,9),(16,4),(20,9)],charcoal)
    elif name=="ladder":
        for x in (7,21):
            line([(x,27),(x+3,4)],iron,4)
        for j in range(5):
            x=9-j//2
            rect(x,6+j*4,15,2,wood)
    elif name=="steam":
        for x in (7,15,23):
            line([(x+2,4),(x-2,9),(x+2,13),(x,18)],steel)
        poly([(3,27),(9,18),(23,18),(29,27)],iron)
        rect(10,19,12,3,amber)
    elif name=="piton":
        line([(6,26),(19,12)],steel,4)
        line([(7,27),(21,13)],iron,2)
        ring(22,9,6,amber)
        line([(13,10),(23,20)],gold,3)
        line([(23,9),(27,19),(23,27)],teal)
    elif name=="cache":
        rect(4,8,24,19,teal)
        rect(9,4,14,7,steel);rect(12,6,8,4,charcoal)
        rect(4,11,24,4,sky);rect(14,13,4,12,cream);rect(10,17,12,4,cream)
    elif name=="fork":
        line([(16,27),(16,17),(6,7)],steel,4)
        line([(16,17),(26,7)],gold,4)
        poly([(3,4),(13,4),(3,14)],steel)
        poly([(28,4),(28,14),(18,4)],gold)
    elif name=="spikes":
        for x,y in ((4,15),(11,5),(19,10)):
            poly([(x,26),(x+4,y),(x+9,26)],iron)
            poly([(x,24),(x+4,y),(x+4,23)],teal)
        rect(3,25,26,3,charcoal)
    elif name=="bats":
        poly([(3,6),(10,8),(16,15),(22,8),(29,6),(26,20),(20,18),(16,26),(12,18),(6,20)],charcoal)
        poly([(12,9),(16,13),(20,9),(19,18),(13,18)],iron)
        rect(13,14,2,2,gold);rect(17,14,2,2,gold)
    elif name=="beacon":
        rect(13,12,6,14,iron);rect(7,25,18,3,charcoal)
        oval(11,6,10,13,amber);rect(14,7,3,7,cream)
        for x in (4,24):
            rect(x,10,4,3,wood)
        line([(5,4),(9,7)],wood);line([(26,4),(22,7)],wood)
    elif name=="refuge":
        poly([(3,15),(16,3),(29,15),(26,15),(26,27),(6,27),(6,15)],slime)
        rect(11,16,10,11,charcoal);rect(3,26,26,2,iron)
        rect(14,9,4,5,lime)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["cairnview."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["survey","hazard","icon",name],
        theme=["cave","exploration"], file=f"portable/cairnview/{name}.png",
        preview=f"portable/cairnview/{name}.png", version="0.1.0", style="pixel-art",
        source="source/cairnview.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"cairnview.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Cairnview   /   Cave survey     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"cairnview-v0.1.0-contact-sheet.png")

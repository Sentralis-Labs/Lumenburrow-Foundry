"""Draw sixteen railholt sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/railholt")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["luggage","nameplate","punch","lever","bell","semaphore","clock","bench","lantern","oiler","tamp","milk","parcel","board","buffer","jack"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    coal,slate,iron,smoke,cream,ox,scarlet,brass,ash,fir,jade="#232742","#3d4566","#717fa1","#a7c7c5","#ffeac0","#8b3544","#ed4c39","#f8b545","#ac6244","#165457","#40947b"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def d(x,y,r,c):
        oval(x-r,y-r,2*r+1,2*r+1,c)
    def post():
        rect(13,6,6,22,slate);rect(14,6,2,19,smoke)
        rect(10,25,12,3,iron)
    if name=="luggage":
        for x in (8,23):
            d(x,25,2,iron);rect(x,25,1,1,coal)
        rect(3,21,26,3,fir);line([(5,23),(5,9),(9,9)],jade)
        rect(8,14,18,7,ash);rect(10,8,14,6,ox)
        for x in (11,20):
            rect(x,9,2,12,brass)
        line([(14,8),(14,6),(19,6),(19,8)],iron)
    elif name=="nameplate":
        for x in (6,23):
            rect(x,8,3,20,iron)
        rect(3,7,26,12,fir);rect(4,8,24,9,cream);rect(5,9,22,7,fir)
        for x in (7,10,15,18,22):
            rect(x,11,2,3,cream)
    elif name=="punch":
        post();rect(8,9,15,11,ox);rect(8,10,13,7,scarlet)
        rect(10,12,9,3,coal);rect(13,13,5,8,cream)
        rect(14,15,3,2,ash);line([(19,10),(24,5)],iron);d(25,5,2,brass)
    elif name=="lever":
        rect(5,22,22,6,slate);rect(6,22,20,2,iron)
        line([(12,22),(20,5)],iron,4);line([(19,9),(21,5)],scarlet,5)
        d(12,20,5,fir);d(12,20,2,brass)
        rect(23,15,3,9,jade)
    elif name=="bell":
        rect(7,4,4,24,ash);rect(5,24,8,4,ox)
        rect(6,7,21,3,ox);rect(18,10,3,4,slate)
        oval(14,12,11,10,brass);rect(12,19,15,3,ash)
        rect(16,14,2,4,cream);d(19,23,2,slate)
    elif name=="semaphore":
        post();rect(5,5,22,7,ox);rect(5,6,22,5,scarlet);rect(8,6,4,5,cream)
        d(16,8,3,coal);d(16,8,1,brass)
        rect(20,9,6,11,slate);d(23,13,2,jade);d(23,18,2,scarlet)
    elif name=="clock":
        post();d(16,12,10,fir);d(16,12,8,brass);d(16,12,7,cream)
        line([(12,9),(16,12),(20,8)],slate)
        rect(16,16,1,2,ox)
    elif name=="bench":
        for x in (6,23):
            rect(x,14,3,14,fir)
        for y in (12,16,21):
            rect(3,y,26,3,ash);rect(3,y,26,1,brass)
        for x in (4,25):
            rect(x,18,3,6,jade)
    elif name=="lantern":
        rect(10,18,12,10,slate);rect(8,25,16,3,iron)
        oval(9,4,14,18,iron);oval(11,6,10,14,cream)
        rect(10,12,12,10,scarlet);rect(12,13,8,7,brass)
        rect(13,14,4,5,cream);rect(9,10,14,3,ox)
    elif name=="oiler":
        poly([(8,23),(4,11),(7,10),(14,19),(22,19),(20,27),(9,27)],iron)
        oval(16,10,12,15,ash);oval(18,12,8,11,cream)
        oval(9,16,15,12,ox);rect(11,16,10,9,scarlet)
        rect(14,11,5,6,iron);rect(12,10,9,3,slate)
    elif name=="tamp":
        rect(8,23,16,5,coal);rect(9,23,14,3,iron)
        rect(14,6,4,18,ash);rect(14,6,1,18,brass)
        rect(9,4,14,5,ox);rect(10,5,12,2,scarlet)
        rect(12,18,8,6,slate)
    elif name=="milk":
        oval(8,9,16,18,slate);oval(10,11,12,13,cream)
        rect(9,15,14,13,iron);rect(11,16,9,10,smoke)
        rect(12,9,8,8,iron);rect(10,8,12,4,slate);rect(9,25,14,2,slate)
        rect(13,18,5,6,cream)
    elif name=="parcel":
        rect(4,17,23,11,ash);rect(5,18,20,7,brass)
        rect(10,17,3,11,ox);rect(20,17,3,11,ox)
        rect(10,9,15,8,fir);rect(11,10,13,5,jade)
        rect(17,9,2,8,cream);rect(10,12,15,1,cream)
    elif name=="board":
        post()
        rect(5,5,22,18,ash);rect(7,7,18,14,coal)
        for j in range(4):
            rect(9,8+3*j,8-j%3,1,cream)
            rect(19,8+3*j,4,1,brass)
    elif name=="buffer":
        for x in (7,21):
            rect(x,13,4,15,iron)
            line([(x,14),(x-4,26)],slate,3)
        rect(3,10,26,8,ox);rect(3,11,26,6,scarlet)
        for x in (5,21):
            d(x+1,14,3,coal);rect(x,13,2,2,smoke)
        rect(12,11,7,6,cream)
    elif name=="jack":
        rect(8,25,17,3,iron);rect(11,14,11,11,ox)
        rect(13,7,6,13,slate);rect(10,5,12,4,iron)
        for j in (10,13,16):
            rect(13,j,6,1,smoke)
        line([(18,21),(26,9)],ash,3)
        d(17,21,3,scarlet);rect(16,20,2,2,brass)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["railholt."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["railway","station","rural",name],
        theme=["rural","travel"], file=f"portable/railholt/{name}.png",
        preview=f"portable/railholt/{name}.png", version="0.1.0", style="pixel-art",
        source="source/railholt.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"railholt.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Railholt   /   Country halt     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"railholt-v0.1.0-contact-sheet.png")

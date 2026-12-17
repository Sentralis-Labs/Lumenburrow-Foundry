"""Draw sixteen darkchain sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/darkchain")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["portcullis","chute","lift","drum","spikes","cogs","sluice","lever","plate","pendulum","jets","crusher","mirror","bellows","turret","ladder"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    void,iron,rim,steel,bronze,brass,lava,pale,gem="#241c35","#423c5e","#9885a5","#665c84","#8c4541","#d78341","#ef5539","#ffc975","#5edfb2"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w)
    def foot(x,w):
        rect(x,24,w,4,void);rect(x+1,24,w-2,2,rim)
    def posts(a=4,b=24):
        for x in (a,b):
            rect(x,5,4,21,void);rect(x+1,6,2,19,steel)
            rect(x,8,4,2,brass);foot(x-1,6)
        rect(a-1,4,b-a+6,5,iron);rect(a,4,b-a+4,1,rim)
    def disk(x,y,r):
        oval(x-r,y-r,2*r+1,2*r+1,void);oval(x-r+2,y-r+2,2*r-3,2*r-3,bronze)
        rect(x-1,y-1,3,3,pale)
    if name=="portcullis":
        posts()
        for x in (9,13,17,21):
            rect(x,8,2,11,rim);poly([(x-1,18),(x+2,18),(x,23)],steel)
        rect(8,13,16,2,iron);rect(14,4,4,4,gem)
    elif name=="chute":
        posts(5,23)
        rect(9,8,14,11,void)
        poly([(10,12),(21,12),(28,27),(3,27)],iron)
        poly([(11,13),(20,13),(24,25),(7,25)],steel)
        for y in (15,19,23):
            line([(13,y),(15,y+1),(18,y)],pale,1)
    elif name=="lift":
        posts()
        for x in (10,21):
            rect(x,8,2,13,brass)
            for y in (10,14,18):
                rect(x-1,y,4,2,bronze)
        rect(7,20,18,4,steel);rect(7,20,18,2,gem)
        disk(15,7,4)
    elif name=="drum":
        foot(3,26)
        rect(5,10,22,15,bronze)
        for x in (6,23):
            rect(x,7,3,17,iron)
        for x in range(10,22,3):
            rect(x,13,2,8,brass)
        line([(16,17),(21,5)],rim,3);oval(18,3,7,6,lava)
    elif name=="spikes":
        foot(3,26)
        for x,y in ((6,12),(12,6),(19,8),(25,14)):
            poly([(x-3,23),(x,y),(x+3,23)],steel)
            line([(x,y+2),(x-2,22)],rim)
        rect(4,23,24,2,lava)
    elif name=="cogs":
        foot(5,22)
        rect(13,12,6,14,steel)
        for x,y in [(15,7),(15,23),(7,15),(23,15),(9,9),(21,21),(21,9),(9,21)]:
            rect(x-2,y-2,5,5,brass)
        disk(15,15,9);oval(11,11,9,9,brass);rect(14,14,3,3,void)
    elif name=="sluice":
        posts()
        for y in (10,14,18,22):
            rect(8,y,16,4,iron);rect(9,y,14,2,steel)
        rect(14,5,4,21,bronze);disk(16,15,6)
    elif name=="lever":
        foot(6,21)
        line([(16,21),(8,7)],void,6);line([(16,21),(8,7)],rim,2)
        oval(4,3,9,8,bronze);rect(6,4,5,3,lava)
        disk(16,20,6)
    elif name=="plate":
        foot(3,26)
        poly([(4,24),(9,15),(22,15),(27,24)],iron)
        poly([(7,22),(10,16),(21,16),(24,22)],steel)
        line([(12,19),(16,17),(20,19),(16,21),(12,19)],gem,1)
    elif name=="pendulum":
        posts();disk(16,7,4)
        line([(16,8),(11,18)],brass,3)
        poly([(5,15),(19,20),(14,24),(7,23)],rim);rect(9,19,4,2,lava)
    elif name=="jets":
        foot(6,20);rect(8,17,16,8,iron);rect(10,18,12,3,bronze)
        poly([(11,17),(8,8),(14,12),(17,3),(21,11),(24,8),(20,17)],lava)
        poly([(13,17),(16,10),(19,17)],pale)
    elif name=="crusher":
        posts()
        rect(13,4,6,9,bronze);rect(8,11,16,7,iron)
        rect(8,16,16,2,rim)
        for x in (8,14,20):
            line([(x,15),(x+3,12)],pale,2)
        foot(8,16)
    elif name=="mirror":
        foot(8,16)
        rect(13,18,6,7,brass)
        oval(6,3,20,20,bronze);oval(8,5,16,16,gem)
        line([(11,15),(17,8)],light);line([(14,17),(20,10)],light,1)
    elif name=="bellows":
        foot(4,23)
        poly([(6,24),(6,9),(25,15),(25,24)],bronze)
        for y in (11,15,19):
            line([(7,y),(23,y+3)],brass)
        line([(4,7),(27,14)],steel,4);disk(24,18,4)
    elif name=="turret":
        foot(7,18);rect(9,13,14,12,steel)
        oval(6,6,20,15,iron);rect(10,10,12,3,lava)
        rect(15,14,14,5,bronze);rect(26,13,3,7,brass)
    else:
        foot(5,22)
        for x in (9,20):
            rect(x,5,3,20,bronze)
        for y in range(6,24,5):
            rect(7,y,18,3,iron);rect(8,y,16,1,rim)
        rect(10,3,12,4,brass)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["darkchain."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["mechanism","dungeon","sprite",name],
        theme=["fantasy","dungeon"], file=f"portable/darkchain/{name}.png",
        preview=f"portable/darkchain/{name}.png", version="0.1.0", style="pixel-art",
        source="source/darkchain.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"darkchain.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Darkchain   /   Dungeon machines     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"darkchain-v0.1.0-contact-sheet.png")

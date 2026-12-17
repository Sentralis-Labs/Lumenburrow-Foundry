"""Draw sixteen kickline sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/kickline")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["quarter","bank","pyramid","stairs","ledge","rail","downrail","box","complete","truck","tool","helmet","wheel","push","ollie","grind"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    tar,iron,blue,grey,concrete,cream,orange,pink,jade,mint="#202438","#353955","#2466a8","#67718c","#9caab5","#e2e1d4","#f06836","#d64867","#23757d","#59cbab"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def deck(x,y,c):
        for u in [-6,6]:
            oval(x+u-2,y+1,5,5,tar)
            rect(x+u,y+3,2,2,gold)
        line([(x-11,y-2),(x-8,y),(x+8,y),(x+11,y-2)],c,3)
    def rail(p,q):
        for x,y in [p,q]:
            rect(x-1,y,3,27-y,iron)
            rect(x-3,26,7,2,grey)
        line([p,q],orange,3)
    if name=="quarter":
        poly([(4,5),(10,5),(11,12),(14,19),(20,23),(28,24),(28,27),(4,27)],grey)
        poly([(5,12),(11,18),(16,25),(5,25)],iron)
        line([(4,5),(10,5),(11,12),(14,19),(20,23),(28,24)],concrete,3)
        rect(4,4,7,3,orange)
    elif name=="bank":
        poly([(3,25),(21,9),(28,9),(28,27),(3,27)],grey)
        line([(4,25),(21,9),(28,9)],concrete,3)
        for x in (16,22):rect(x,21-(x-16),3,5+(x-16),iron)
        rect(22,8,7,2,mint)
    elif name=="pyramid":
        poly([(3,26),(11,11),(22,11),(29,26)],grey)
        poly([(4,26),(11,11),(21,11),(16,26)],concrete)
        rect(10,10,13,3,orange)
        line([(17,25),(21,15),(26,25)],iron)
    elif name=="stairs":
        for i in range(5):
            x,y=4+i*5,8+i*4
            rect(x,y,5,28-y,grey)
            rect(x,y,5,2,concrete)
        for x,y in [(6,5),(16,12),(26,19)]:rect(x,y,2,6,iron)
        line([(5,4),(27,20)],orange,2)
    elif name=="ledge":
        poly([(3,17),(10,11),(28,11),(22,17)],concrete)
        rect(3,17,20,10,iron)
        poly([(23,17),(28,11),(28,21),(23,26)],grey)
        rect(3,16,20,3,mint)
        rect(7,21,9,3,orange)
    elif name=="rail":
        rail((6,12),(25,12))
    elif name=="downrail":
        rail((6,6),(25,20))
        line([(5,19),(24,25)],grey,2)
    elif name=="box":
        rect(6,9,20,18,iron)
        rect(5,8,22,4,concrete)
        for x in (7,14,21):
            line([(x,23),(x+3,15)],gold,3)
        rect(5,25,22,3,grey)
    elif name=="complete":
        deck(16,21,orange)
        rect(9,19,15,2,mint)
    elif name=="truck":
        rect(10,9,12,9,iron)
        for x in (11,18):
            for y in (10,15):rect(x,y,2,2,concrete)
        poly([(6,22),(13,14),(19,14),(26,22)],grey)
        rect(4,20,24,4,concrete)
        for x in (4,24):rect(x,18,4,8,tar)
        oval(13,17,6,6,gold)
    elif name=="tool":
        line([(16,7),(16,25)],iron,5)
        rect(5,7,22,5,orange)
        for x in (4,23):rect(x,6,5,7,grey)
        rect(12,22,8,6,concrete)
        rect(15,13,2,8,blue)
    elif name=="helmet":
        oval(5,5,22,19,blue)
        rect(5,16,24,4,mint)
        line([(10,19),(14,27),(21,20)],iron)
        for x in (12,17,22):rect(x,10,2,4,tar)
        rect(7,16,4,5,jade)
    elif name=="wheel":
        oval(5,6,22,22,orange)
        oval(8,6,20,20,gold)
        oval(11,9,14,14,iron)
        oval(14,12,8,8,concrete)
        oval(16,14,4,4,tar)
    else:
        k=["push","ollie","grind"].index(name)
        x,y=[(17,6),(12,5),(14,5)][k]
        oval(x-3,y,8,7,"#cd774b")
        rect(x+2,y+2,2,2,ink)
        oval(x-4,y-2,9,5,blue)
        rect(x-3,y,10,2,mint)
        a,b=[(12,16),(16,13),(15,15)][k]
        line([(x,y+7),(a,b)],orange,7)
        line([[(7,14),(x,y+7),(24,15)],[(4,11),(x,y+6),(25,8)],[(5,7),(x,y+6),(26,10)]][k],pink,3)
        if k==0:
            line([(15,21),(17,16),(11,16),(6,23),(4,22)],iron,3)
            deck(17,22,jade)
        elif k==1:
            line([(10,19),(9,15),(17,14),(21,13),(22,17)],iron,3)
            line([(5,21),(11,23),(24,19),(26,16)],jade,3)
            oval(10,24,4,4,tar)
            oval(21,21,4,4,tar)
        else:
            rect(15,23,3,5,grey)
            rect(4,22,24,3,orange)
            line([(10,20),(15,15),(21,20)],iron,3)
            line([(5,18),(9,21),(23,21),(27,18)],jade,2)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["kickline."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["skateboard","skatepark","sport",name],
        theme=["modern","urban"], file=f"portable/kickline/{name}.png",
        preview=f"portable/kickline/{name}.png", version="0.1.0", style="pixel-art",
        source="source/kickline.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"kickline.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Kickline   /   Street skatepark     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"kickline-v0.1.0-contact-sheet.png")

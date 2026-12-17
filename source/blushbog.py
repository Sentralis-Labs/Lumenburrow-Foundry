"""Draw sixteen blushbog sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/blushbog")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["bloom","runners","flood","sluice","boom","rake","wader","bin","chute","drum","screens","weigh","sled","cart","press","preserve"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    peat,cedar,clay,reed,pool,wave,spray,moss,leaf,ripe,blush,petal="#583133","#8d463c","#ba703a","#d89946","#236270","#3c9489","#86cab1","#345833","#95ae4d","#a81b43","#e74746","#f3b19d"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def fruit(x,y):
        oval(x-2,y-2,5,5,ripe)
        rect(x-1,y-1,3,2,blush)
        rect(x-1,y-1,1,1,petal)
    def load(x,y):
        for i in [1,0]:
            for j in range(4-i):fruit(x+5*j+i*2,y-i*3)
    def boxwood(x,y):
        rect(x,y,22,10,cedar)
        rect(x,y,22,2,reed)
        rect(x+2,y+4,18,3,clay)
    def water():
        oval(3,13,26,15,pool)
        oval(4,12,24,13,wave)
        for x,y in [(5,18),(10,23),(20,16)]:rect(x,y,6,1,spray)
    if name=="bloom":
        line([(4,26),(12,24),(19,15),(26,11)],moss)
        for x,y in [(9,13),(14,22),(23,9)]:
            oval(x-3,y,7,6,leaf)
            rect(x-1,y-5,3,7,petal)
            rect(x-4,y-3,9,3,petal)
            rect(x-1,y-2,3,2,clay)
        line([(9,16),(10,24)],leaf)
    elif name=="runners":
        oval(3,16,26,12,moss)
        for x,y in [(8,18),(21,16),(14,20)]:
            oval(x-4,y-6,8,8,leaf)
            fruit(x+2,y)
            fruit(x-2,y+3)
    elif name=="flood":
        water()
        for x,y in [(7,15),(16,13),(24,18),(14,21)]:fruit(x,y)
        for x in [9,21]:
            rect(x,7,2,10,moss)
            rect(x+2,9,2,5,leaf)
    elif name=="sluice":
        water()
        for x in (5,24):rect(x,7,3,19,peat)
        rect(6,11,20,9,cedar)
        rect(4,6,24,3,clay)
        rect(15,4,2,12,pool)
        rect(11,3,10,3,reed)
        rect(9,16,14,2,peat)
    elif name=="boom":
        water()
        oval(3,10,26,15,reed)
        oval(6,12,20,10,pool)
        load(8,18)
        for x in (7,20):rect(x,22,3,2,peat)
    elif name=="rake":
        line([(23,4),(12,18)],peat,3)
        rect(4,17,17,5,clay)
        for x in range(4,21,3):rect(x,21,2,7,pool)
    elif name=="wader":
        for x in (9,17):rect(x,20,5,8,pool)
        rect(9,11,13,12,wave)
        rect(12,6,9,8,clay)
        rect(18,8,2,2,ink)
        rect(11,4,11,4,reed)
        rect(10,6,15,2,cedar)
        for x in (11,18):rect(x,13,2,8,pool)
        line([(22,14),(26,19),(20,21)],reed,3)
        rect(6,13,3,12,peat)
    elif name=="bin":
        load(8,16)
        boxwood(5,18)
    elif name=="chute":
        for x in (6,23):rect(x,12,3,16,peat)
        poly([(3,7),(14,7),(28,19),(16,19)],pool)
        line([(3,7),(16,20),(28,20)],clay,3)
        for i in range(3):fruit(9+i*5,8+4*i)
    elif name=="drum":
        rect(6,18,4,10,peat)
        rect(21,18,4,10,peat)
        rect(4,8,21,15,clay)
        for y in (8,12,17,21):rect(5,y,18,2,reed)
        oval(17,8,10,15,pool)
        rect(21,14,8,3,peat)
        rect(26,10,3,6,cedar)
    elif name=="screens":
        for x in (4,25):rect(x,5,3,23,pool)
        for y in (10,17,24):
            rect(6,y,20,3,clay)
            for x in range(8,25,4):rect(x,y-3,2,3,wave)
        fruit(14,7)
        fruit(20,15)
    elif name=="weigh":
        rect(5,21,22,7,pool)
        rect(3,18,26,4,peat)
        load(8,16)
        oval(9,3,14,12,pool)
        oval(11,5,10,8,light)
        line([(15,10),(18,6)],ripe)
    elif name=="sled":
        rect(5,11,3,15,peat)
        rect(3,9,9,3,pool)
        rect(7,14,19,10,clay)
        for x in [11,21]:rect(x,14,2,10,pool)
        line([(4,26),(25,26),(28,23)],cedar,3)
    elif name=="cart":
        for x in [8,22]:
            oval(x-4,19,9,9,peat)
            oval(x-2,21,5,5,reed)
        boxwood(4,11)
        load(8,10)
        rect(24,15,5,3,peat)
    elif name=="press":
        rect(5,7,3,21,peat)
        rect(24,7,3,21,peat)
        rect(4,7,24,3,cedar)
        rect(14,4,4,14,pool)
        rect(10,3,12,3,clay)
        rect(9,17,14,8,ripe)
        rect(8,15,16,3,reed)
        rect(5,24,21,3,cedar)
    else:
        oval(7,10,18,18,ripe)
        rect(9,7,14,7,blush)
        rect(8,5,16,4,reed)
        rect(8,14,16,9,petal)
        fruit(14,19)
        oval(16,15,5,3,moss)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["blushbog."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["farm","fruit","harvest",name],
        theme=["rural","autumn"], file=f"portable/blushbog/{name}.png",
        preview=f"portable/blushbog/{name}.png", version="0.1.0", style="pixel-art",
        source="source/blushbog.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"blushbog.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Blushbog   /   Cranberry harvest     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"blushbog-v0.1.0-contact-sheet.png")

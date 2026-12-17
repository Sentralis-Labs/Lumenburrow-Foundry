"""Draw sixteen bitgarden glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/bitgarden")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["wheat","maize","rice","flax","tomato","beans","squash","eggplant","mint","lavender","chives","sunflower","strawberry","blueberry","cabbage","beet"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    green, lime, dark, orange, violet = "#519352","#a7cf54","#1f6851","#f2813b","#9e699f"
    def stalk(a,b,c=dark,w=2):
        draw.line([a,b],c,width=w)
    def leaf(x,y,d,c=green,r=7):
        poly([(x,y),(x+d,y-4),(x+d*(r-2),y-6),(x+d*r,y-5),(x+d*(r-2),y-1)],c)
    def bean(x,y,c):
        oval(x-2,y-2,5,5,c);rect(x-1,y-1,2,1,light)
    def flower(x,y,c):
        for a,b in [(-3,0),(3,0),(0,3),(0,-3)]:oval(x+a-2,y+b-2,5,5,c)
        rect(x-1,y-1,3,3,gold)
    oval(5,23,22,6,wood);oval(9,23,13,4,"#693d40")
    if name=="wheat":
        for x,y in [(8,11),(16,6),(23,10)]:
            stalk((16,25),(x,y),orange)
            for j in range(3):
                for d in (-1,1):stalk((x,y+j*3),(x+3*d,y+j*3-3),gold,2)
        leaf(16,24,-1,lime);leaf(16,25,1)
    elif name=="maize":
        stalk((16,24),(16,6),dark,3)
        for j in range(3):
            leaf(16,13+j*6,-1,green,10);leaf(16,12+j*6,1,lime,9)
        oval(10,9,7,13,gold)
        for j in range(4):rect(11,11+j*2,5,1,orange)
        leaf(16,22,-1,dark)
    elif name=="rice":
        for j in range(4):
            x=8+j*5
            stalk((15,26),(x,7+j),green)
            for k in range(4):oval(x+k-1,5+j+k*2,3,4,gold)
        for x in (5,10,21,27):stalk((16,25),(x,15),lime)
        rect(6,26,19,2,teal)
    elif name=="flax":
        for x,y in [(9,13),(16,8),(23,14)]:
            stalk((16,26),(x,y))
            flower(x,y,"#6a87d4")
        leaf(16,25,1);leaf(16,25,-1,lime)
    elif name=="tomato":
        rect(15,4,3,21,wood)
        for j in range(3):
            x,y=(9,13) if j==0 else ((21,10) if j==1 else (19,20))
            stalk((16,y+1),(x,y-2));oval(x-4,y-3,9,9,red);rect(x-2,y-1,2,2,orange)
            leaf(x,y-2,1 if j!=1 else -1,lime,6)
        leaf(15,25,-1)
    elif name=="beans":
        for d in (-1,1):stalk((16+d*9,26),(16-d*2,4),wood)
        for j in range(3):
            y=10+j*5
            leaf(15,y,-1,lime);leaf(17,y+1,1)
            stalk((10+j*6,y),(9+j*6,y+6),dark,3)
        rect(5,19,4,4,violet);rect(22,11,4,4,violet)
    elif name=="squash":
        leaf(17,20,-1,green,12);leaf(17,19,1,lime,11);leaf(17,16,-1,dark)
        oval(3,18,15,10,orange);oval(7,17,7,11,gold)
        rect(9,15,3,5,dark);flower(22,19,gold);rect(20,17,4,4,orange)
    elif name=="eggplant":
        stalk((16,26),(16,7))
        for j in range(3):leaf(16,10+6*j,(-1)**j,green,9)
        for x,y in ((10,14),(21,9)):
            oval(x-4,y,8,12,violet);rect(x-2,y+4,2,4,"#d89ed0")
            rect(x-3,y,7,3,dark);stalk((x,y),(16,y-3))
    elif name=="mint":
        for x,y in ((10,14),(16,8),(21,11)):
            stalk((16,25),(x,y))
            for j in range(3):
                leaf(x,y+j*5,-1,teal,5);leaf(x,y+j*5,1,green,5)
        rect(15,4,3,5,lime)
    elif name=="lavender":
        for x,y in [(6,12),(11,7),(16,4),(21,6),(25,11)]:
            stalk((16,26),(x,y))
            oval(x-2,y,5,9,violet);rect(x-1,y+1,2,4,"#dd99d5")
        leaf(16,25,1,lime);leaf(16,25,-1,green)
    elif name=="chives":
        for x,y in [(4,14),(7,6),(12,13),(15,4),(22,9),(26,16)]:
            stalk((16,26),(x,y),lime if x%2 else green,2)
        for x,y in ((7,6),(15,4),(22,9)):bean(x,y,violet)
    elif name=="sunflower":
        rect(15,9,3,17,dark);leaf(16,25,1,green,10);leaf(16,21,-1,lime,9)
        for x,y in [(16,6),(16,15),(11,10),(21,10),(12,6),(20,6),(12,14),(20,14)]:oval(x-3,y-3,7,7,gold)
        oval(11,6,10,10,wood);rect(14,8,2,2,orange)
    elif name=="strawberry":
        for x,y in [(10,21),(21,21),(16,16)]:
            oval(x-5,y-5,11,9,red);poly([(x-4,y+1),(x+4,y+1),(x,y+7)],red)
            rect(x-2,y-2,1,2,gold);rect(x+1,y+1,1,2,gold)
            leaf(x,y-3,-1 if x>12 else 1,green,6)
        flower(10,10,"#f5afbd")
        for x in (10,21):
            leaf(x,18,1 if x==10 else -1,dark,5)
            rect(x-2,21,2,1,gold)
    elif name=="blueberry":
        for x,y in ((9,18),(15,13),(21,18)):
            stalk((15,25),(x,y));leaf(x,y-3,1,lime);leaf(x,y,-1,green)
            for a,b in ((-2,0),(2,0),(0,4)):bean(x+a,y+b,"#5264aa")
    elif name=="cabbage":
        oval(5,9,22,17,dark)
        oval(9,7,14,16,lime)
        leaf(15,25,-1,green,12);leaf(15,25,1,green,12)
        poly([(9,11),(19,15),(22,19),(17,21)],green)
        stalk((14,11),(19,10),light)
    elif name=="beet":
        for x,y in ((6,7),(16,4),(25,8)):
            stalk((16,19),(x,y),red)
            oval(x-3,y,7,8,dark);rect(x-1,y+3,2,5,red)
        rect(6,7,2,9,red);rect(25,10,2,6,red)
        oval(9,15,15,11,"#ae325f");rect(11,17,6,2,"#ef8798")
        rect(10,25,13,2,wood)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["bitgarden."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,29], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["farm","rooted","crop",name],
        theme=["rural","nature"], file=f"portable/bitgarden/{name}.png",
        preview=f"portable/bitgarden/{name}.png", version="0.1.0", style="pixel-art",
        source="source/bitgarden.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"bitgarden.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Bitgarden   /   Farm crops     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"bitgarden-v0.1.0-contact-sheet.png")

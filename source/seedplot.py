"""Draw sixteen seedplot sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/seedplot")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["seedbed","can","compost","scarecrow","fork","cloche","trellis","barrel","dibber","twigs","wheelbarrow","pots","sundrop","basket","sack","sprinkler"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    bark,soil,clay,oak,straw,leaf,green,lime,zinc,steel="#47303a","#733e37","#b55635","#d58947","#fbc66c","#255040","#54873c","#afd755","#537082","#bed5d1"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w,joint="curve")
    def post(x,y,h):
        rect(x,y,4,h,bark);rect(x,y,2,h,oak);rect(x,y,4,2,straw)
    def sprout(x,y):
        rect(x,y-3,2,5,leaf)
        poly([(x,y),(x-4,y-3),(x-4,y-5),(x,y-4)],green)
        poly([(x,y-1),(x+2,y-5),(x+5,y-5),(x+4,y-2)],lime)
    def tub(x,y,w,h):
        rect(x,y,w,h,clay);rect(x+1,y,3,h-1,oak)
        oval(x,y+h-4,w,6,clay)
        oval(x,y-3,w,7,straw);oval(x+2,y-2,w-4,5,soil)
    oval(6,24,20,5,bark)
    if name=="seedbed":
        rect(4,9,24,17,clay);rect(4,7,24,16,oak);rect(6,9,20,12,soil)
        for x in (10,20):
            for y in (12,19):
                sprout(x,y)
        rect(4,22,24,2,straw)
    elif name=="can":
        line([(11,16),(11,7),(25,7),(25,19),(21,19)],zinc,3)
        line([(13,23),(5,14)],teal,4)
        line([(3,16),(7,11)],steel,3)
        rect(11,14,13,12,teal);oval(11,10,13,8,sky)
        oval(13,11,8,5,leaf);rect(13,18,2,6,sky)
    elif name=="compost":
        rect(6,8,20,17,soil)
        for x,y in ((10,11),(19,8),(17,13),(9,15)):
            oval(x-3,y-3,9,7,leaf if x%2 else green)
        for j in range(3):
            rect(5,13+j*5,22,4,oak)
            rect(7,13+j*5,16,1,straw)
        for x in (4,24):
            post(x,9,18)
    elif name=="scarecrow":
        post(14,13,15)
        rect(4,13,24,4,straw)
        poly([(7,13),(24,13),(24,18),(20,17),(21,22),(10,22),(11,17),(7,18)],teal)
        oval(11,6,10,9,oak);rect(12,9,2,2,bark);rect(18,9,2,2,bark)
        rect(10,3,12,5,oak);rect(6,6,20,3,straw)
        rect(11,13,10,3,red);rect(18,15,3,4,red)
    elif name=="fork":
        post(14,7,12)
        rect(10,3,12,6,bark);rect(12,4,8,3,oak)
        rect(9,17,14,4,zinc)
        for x in (9,13,17,21):
            rect(x,19,2,8,zinc);rect(x,19,1,6,steel)
    elif name=="cloche":
        oval(4,17,24,11,soil)
        oval(5,6,22,20,teal);rect(5,15,22,6,teal)
        oval(5,16,22,9,leaf);sprout(15,21)
        line([(8,17),(9,12),(12,10)],sky)
        rect(13,4,6,4,zinc);rect(14,3,4,2,steel)
        rect(6,23,20,2,sky)
    elif name=="trellis":
        for j in (0,7,14):
            line([(6,6+j),(13,13+j)],oak)
            line([(13,13+j),(24,4+j)],clay)
        for x in (5,23):
            post(x,4,23)
        line([(12,26),(17,18),(11,12),(16,7)],leaf,3)
        for x,y in ((12,24),(17,18),(11,12),(16,7)):
            sprout(x,y);oval(x,y,4,4,red)
    elif name=="barrel":
        tub(6,10,20,16)
        for y in (14,22):
            rect(6,y,20,3,zinc);rect(8,y,5,1,steel)
        oval(8,8,16,5,teal);rect(12,9,7,1,sky)
        rect(14,18,5,7,gold);rect(12,18,9,2,straw)
    elif name=="dibber":
        poly([(10,16),(21,16),(16,27)],clay)
        poly([(10,16),(16,16),(16,25)],oak)
        rect(12,6,7,12,soil);rect(13,7,2,10,oak)
        rect(6,5,20,6,clay);rect(7,5,18,2,straw)
    elif name=="twigs":
        for j in range(5):
            line([(12+j*2,26),(10+j*3,10),(6+j*5,6+j%2*4)],soil,3)
            line([(12+j*2,24),(10+j*3,10)],oak,1)
        rect(9,16,15,5,straw);rect(11,18,10,1,clay)
    elif name=="wheelbarrow":
        for x in (9,21):
            post(x,6,21)
        rect(13,4,6,9,zinc)
        poly([(5,10),(27,10),(23,22),(9,22)],teal)
        rect(7,8,18,9,sky);rect(9,9,14,7,soil);sprout(16,14)
    elif name=="pots":
        tub(5,10,13,13);tub(15,14,12,11);tub(6,18,11,8)
    elif name=="sundrop":
        post(14,8,20);sprout(16,23)
        for x,y in ((10,10),(16,7),(21,10),(12,15),(19,15)):
            oval(x-4,y-4,9,9,gold)
        oval(11,6,10,10,soil);rect(13,8,3,2,oak)
    elif name=="basket":
        line([(7,20),(9,8),(16,5),(23,8),(25,20)],clay,3)
        tub(5,17,22,9)
        for x in (9,15,21):
            oval(x-2,12,7,7,red);rect(x,11,3,3,green)
            rect(x,22,3,4,oak)
    elif name=="sack":
        oval(7,9,18,18,oak);rect(12,5,8,10,clay)
        rect(10,4,12,5,straw);rect(10,9,12,2,teal)
        rect(11,15,10,9,straw);sprout(15,21)
    elif name=="sprinkler":
        line([(6,24),(25,24)],zinc,4)
        rect(14,11,5,14,teal);rect(10,9,13,5,zinc)
        rect(14,9,5,3,steel)
        line([(8,5),(13,10)],teal)
        line([(25,7),(20,10)],teal)
        for x in (3,23):
            line([(x,15),(x+2,7),(x+5,5)],teal)
            rect(x,18,2,3,sky)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["seedplot."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["garden","prop","sprite",name],
        theme=["rural","farm"], file=f"portable/seedplot/{name}.png",
        preview=f"portable/seedplot/{name}.png", version="0.1.0", style="pixel-art",
        source="source/seedplot.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"seedplot.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Seedplot   /   Garden props     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"seedplot-v0.1.0-contact-sheet.png")

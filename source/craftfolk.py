"""Draw sixteen craftfolk sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/craftfolk")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["mason","beekeeper","fisher","weaver","baker","smith","herbalist","miner","brewer","scribe","shepherd","miller","potter","courier","bard","forester"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    bark,soil,clay,oak,straw,leaf,green,lime,zinc,steel,purple,blue="#47303a","#733e37","#b55635","#d58947","#fbc66c","#255040","#54873c","#afd755","#537082","#bed5d1","#885477","#424484"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w,joint="curve")
    def worker(coat,skin,hair,style=0):
        oval(6,24,20,5,bark)
        rect(11,21,4,6,zinc);rect(17,21,4,6,zinc)
        rect(10,25,5,3,soil);rect(17,25,5,3,soil)
        if style==1:
            poly([(11,15),(21,15),(24,25),(8,25)],coat)
        elif style==2:
            rect(7,14,18,10,coat)
        rect(9,13,14,7,coat);rect(10,18,12,5,coat)
        rect(10,20,12,2,bark);rect(15,20,3,2,gold)
        rect(7,16,4,5,skin);rect(21,16,4,5,skin)
        oval(9,5,14,11,hair);rect(11,9,10,6,skin)
        rect(12,11,2,2,bark);rect(18,11,2,2,bark)
        rect(13,15,6,2,hair)
    if name=="mason":
        worker(zinc,oak,bark,2)
        rect(6,16,12,5,clay);rect(7,17,10,1,straw)
        line([(21,20),(26,11)],soil)
        poly([(22,11),(26,5),(29,14)],steel)
        rect(8,7,16,3,oak)
    elif name=="beekeeper":
        worker(straw,oak,bark,1)
        rect(9,7,14,10,light);rect(11,9,10,6,zinc)
        rect(12,11,8,2,bark);rect(7,6,18,3,oak)
        rect(19,14,10,9,soil);rect(21,16,6,5,gold)
        rect(5,15,4,9,steel)
    elif name=="fisher":
        worker(teal,straw,steel)
        rect(10,4,12,4,red);rect(9,7,14,2,wood)
        line([(22,21),(26,4),(28,14)],soil)
        rect(27,13,2,3,red)
        oval(4,17,7,7,sky);poly([(7,22),(4,27),(10,27)],teal)
        rect(5,18,2,2,bark)
    elif name=="weaver":
        worker(purple,wood,ink,1)
        oval(8,3,9,6,ink);rect(10,7,12,2,gold)
        rect(6,15,7,10,oak);rect(5,17,9,6,sky)
        line([(22,22),(25,7)],clay,3);oval(20,11,8,5,straw)
    elif name=="baker":
        worker(light,oak,soil)
        for x,y in ((7,5),(12,3),(17,5)):
            oval(x,y,8,6,light)
        rect(7,19,18,3,wood);oval(8,14,16,6,oak)
        for x in (11,15,19):
            rect(x,15,2,3,straw)
    elif name=="smith":
        worker(zinc,wood,steel,2)
        rect(12,15,8,9,soil)
        line([(8,21),(5,8)],oak,3);rect(3,7,8,6,zinc);rect(3,7,8,2,steel)
        line([(22,20),(27,13)],steel);rect(24,10,5,5,red)
        rect(11,8,10,2,steel)
    elif name=="herbalist":
        worker(leaf,straw,wood,1)
        oval(10,4,12,5,green)
        for x in (5,8,10):
            line([(8,22),(x,15)],green)
            oval(x-2,13,5,5,lime)
        rect(7,18,4,2,straw);oval(20,16,7,7,purple);rect(22,15,3,2,steel)
    elif name=="miner":
        worker(soil,oak,bark)
        oval(9,4,14,6,zinc);rect(7,8,18,2,steel);oval(14,5,5,5,gold)
        line([(21,21),(25,9)],oak,3)
        line([(20,6),(26,9),(28,13)],steel,3)
        rect(4,17,6,8,zinc);rect(5,18,4,5,gold)
    elif name=="brewer":
        worker(green,oak,straw,2)
        rect(10,6,12,3,clay)
        rect(4,16,12,9,oak)
        for y in (16,21):
            rect(4,y,12,2,zinc)
        oval(4,14,12,4,soil)
        rect(22,13,4,10,straw);rect(21,12,6,3,light)
    elif name=="scribe":
        worker(blue,straw,steel,1)
        rect(10,3,12,6,purple)
        rect(10,11,12,2,bark);rect(12,11,2,1,sky);rect(18,11,2,1,sky)
        rect(4,15,11,8,oak);rect(5,15,9,6,light);rect(7,17,5,1,soil)
        line([(21,22),(27,9)],steel,2);oval(24,6,5,9,light)
    elif name=="shepherd":
        worker(wood,oak,light,1)
        line([(6,27),(6,7),(9,5),(11,8)],oak,3)
        oval(17,17,11,8,light);oval(22,15,6,6,zinc)
        rect(25,17,1,1,bark)
    elif name=="miller":
        worker(steel,wood,soil)
        poly([(8,8),(16,3),(24,8)],straw)
        oval(4,13,14,13,oak);rect(9,11,5,5,clay)
        rect(22,14,4,10,soil);oval(20,10,8,6,light)
    elif name=="potter":
        worker(clay,oak,bark)
        oval(16,3,7,7,bark);rect(9,7,13,2,teal)
        oval(9,16,14,10,oak);rect(12,14,8,6,clay)
        oval(10,13,12,5,straw);oval(12,14,8,3,soil)
        rect(10,21,12,2,teal)
    elif name=="courier":
        worker(red,straw,soil)
        poly([(8,8),(13,4),(23,4),(21,9)],blue)
        line([(7,9),(12,4)],light,2)
        line([(11,14),(20,22)],oak,3);rect(16,19,10,7,soil)
        rect(4,14,10,7,light);rect(8,16,3,3,red)
    elif name=="bard":
        worker(purple,oak,bark,2)
        oval(7,5,17,5,purple);line([(19,7),(26,3)],lime)
        line([(12,21),(27,12)],oak,3)
        oval(6,15,14,11,straw);oval(11,17,5,5,soil)
        rect(24,10,5,5,wood)
    elif name=="forester":
        worker(green,wood,ink)
        poly([(7,8),(20,3),(23,8)],leaf)
        line([(21,24),(25,9)],oak,3)
        poly([(21,8),(29,6),(28,16),(22,12)],steel)
        rect(5,13,5,12,soil);rect(6,14,3,3,oak)
    # Outline pale fabric and paper on bright terrain.
    original = cell.copy()
    for y in range(2,30):
        for x in range(2,30):
            if not original.getpixel((x,y))[3] and any(original.getpixel((x+u,y+v))[3] for u,v in ((1,0),(-1,0),(0,1),(0,-1))):
                draw.point((x,y),fill="#432e47")
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["craftfolk."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["character","worker","sprite",name],
        theme=["medieval","village"], file=f"portable/craftfolk/{name}.png",
        preview=f"portable/craftfolk/{name}.png", version="0.1.0", style="pixel-art",
        source="source/craftfolk.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"craftfolk.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Craftfolk   /   Village trades     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"craftfolk-v0.1.0-contact-sheet.png")

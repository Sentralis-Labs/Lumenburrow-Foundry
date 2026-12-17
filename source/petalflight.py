"""Draw sixteen petalflight sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/petalflight")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["primrose","foxglove","thistle","clover","admiral","swallowtail","luna","bumblebee","larva","chrysalis","eggs","hotel","puddle","watering","gardener","basket"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    leaf,lime,rose,pink,iris,mauve,sea="#306854","#a6cb57","#ba3463","#ff9788","#65418b","#cb94ed","#245065"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def flower(x,y,c):
        for u,v in [(-4,0),(0,-4),(4,0),(0,4)]:
            oval(x+u-3,y+v-3,7,7,c)
        oval(x-3,y-3,7,7,wood)
        oval(x-2,y-3,5,5,gold)
        rect(x-1,y-2,2,2,light)
    def stalk():
        rect(15,9,3,19,leaf)
        poly([(16,26),(7,23),(4,17),(11,18)],lime)
        poly([(16,24),(22,17),(28,16),(24,22)],leaf)
    if name=="primrose":
        stalk()
        flower(16,10,pink)
    elif name=="foxglove":
        stalk()
        for i in range(4):
            x,y=15+(-6 if i%2 else 3),4+i*4
            rect(15,y,3,7,leaf)
            poly([(x+2,y),(x+6,y),(x+8,y+6),(x,y+6)],iris)
            oval(x,y+4,9,4,mauve)
            rect(x+3,y+5,3,2,light)
    elif name=="thistle":
        stalk()
        for x in range(8,23,3):
            line([(x,5+abs(x-15)//3),(16,14)],mauve if x%2 else iris,3)
        poly([(7,11),(16,14),(24,11),(19,19),(13,19)],leaf)
        rect(12,14,3,2,lime)
    elif name=="clover":
        for x,y in [(9,15),(21,11),(19,21)]:
            line([(14,27),(x,y)],leaf)
            for u,v in [(0,-4),(-4,0),(4,0)]:
                oval(x+u-3,y+v-3,7,7,lime)
            rect(x-1,y-3,3,4,leaf)
    elif name in ("admiral","swallowtail","luna"):
        for s in [-1,1]:
            def wing(p,c):poly([(16+s*u,v) for u,v in p],c)
            if name=="admiral":
                wing([(1,15),(8,5),(13,4),(12,15),(8,18),(12,21),(8,26),(2,24)],ink)
                wing([(3,13),(6,9),(12,14),(8,16)],red)
                oval(14+s*6,19,4,4,gold)
                rect(15+s*10,7,2,2,light)
            elif name=="swallowtail":
                wing([(0,18),(4,6),(13,3),(11,13),(8,16),(11,27),(3,21)],sea)
                wing([(1,16),(5,8),(11,6),(8,13)],gold)
                oval(13+s*6,15,6,6,sky)
                rect(15+s*6,17,2,2,rose)
            else:
                wing([(1,12),(9,7),(13,10),(11,17),(8,17),(5,27),(2,25)],teal)
                wing([(1,12),(9,8),(12,11),(10,15),(3,15)],lime)
                oval(14+s*7,11,4,4,iris)
                rect(16+s*5,18,2,5,sky)
            line([(16,12),(16+s*4,6)],ink,1)
        oval(14,10,5,13,ink)
        rect(15,12,2,4,light)
    elif name=="bumblebee":
        oval(8,4,8,13,sky)
        oval(14,6,10,10,teal)
        oval(16,8,6,6,sky)
        oval(4,13,20,13,ink)
        for x in (9,16):rect(x,14,4,11,gold)
        oval(19,12,9,10,shadow)
        rect(24,14,2,3,sky)
        oval(16,22,6,6,wood)
    elif name=="larva":
        for i,y in enumerate([23,20,17,19,19,13]):
            x=6+i*4
            oval(x-4,y-4,8,9,leaf)
            oval(x-3,y-4,6,6,lime)
            rect(x-1,y-3,2,2,gold)
        rect(26,11,2,2,ink)
        line([(24,10),(21,6)],ink)
    elif name=="chrysalis":
        line([(4,9),(26,5)],wood,3)
        line([(17,7),(18,14)],ink)
        poly([(17,10),(23,15),(20,24),(16,27),(11,20),(12,14)],leaf)
        poly([(17,11),(19,17),(16,24),(13,17)],lime)
        rect(12,15,10,2,gold)
    elif name=="eggs":
        poly([(3,7),(16,7),(27,16),(28,24),(13,23),(7,18)],leaf)
        line([(5,9),(28,26)],lime)
        for x,y in [(11,11),(16,11),(20,15),(15,16),(11,16)]:
            oval(x-2,y-2,5,5,gold)
            rect(x-1,y-2,3,3,light)
    elif name=="hotel":
        rect(14,18,4,10,wood)
        rect(6,10,20,13,wood)
        for x in (8,14,20):
            for y in (11,17):
                oval(x,y,5,5,gold)
                rect(x+1,y+1,3,3,ink)
        line([(4,12),(16,4),(28,12)],rose,3)
    elif name=="puddle":
        oval(3,14,26,14,sea)
        oval(5,15,22,10,sky)
        for x,y in [(7,12),(16,16),(22,21),(10,22)]:oval(x-3,y,7,5,shadow)
        rect(9,18,6,2,light)
        rect(20,16,5,1,light)
    elif name=="watering":
        oval(10,6,16,18,sea)
        oval(13,9,10,12,(0,0,0,0))
        poly([(12,21),(4,12),(3,15),(11,26)],teal)
        rect(10,15,17,13,teal)
        rect(10,16,17,2,sky)
        rect(13,20,3,6,sea)
        line([(3,15),(7,10)],gold,3)
    elif name=="gardener":
        for x in (10,18):rect(x,21,5,7,wood)
        oval(11,5,12,11,pink)
        rect(19,10,2,3,ink)
        rect(10,14,12,10,teal)
        rect(13,16,7,7,leaf)
        oval(9,3,14,7,gold)
        rect(5,7,22,3,wood)
        line([(11,16),(15,20),(24,18)],pink,3)
        line([(25,11),(25,26)],wood)
        rect(22,23,7,5,sea)
    else:
        oval(5,6,22,19,wood)
        oval(8,9,16,13,(0,0,0,0))
        rect(5,17,22,10,wood)
        for x in range(7,25,4):rect(x,18,2,9,gold)
        flower(12,14,rose)
        flower(21,13,mauve)
        rect(5,20,22,2,light)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["petalflight."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["pollinator","garden","nature",name],
        theme=["woodland","medieval"], file=f"portable/petalflight/{name}.png",
        preview=f"portable/petalflight/{name}.png", version="0.1.0", style="pixel-art",
        source="source/petalflight.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"petalflight.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Petalflight   /   Pollinator garden     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"petalflight-v0.1.0-contact-sheet.png")

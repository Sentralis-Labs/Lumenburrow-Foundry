"""Draw sixteen mawfen sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/mawfen")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["sundew","fork","pitcher","butter","spray","flytrap","maw","arch","pod","lamp","bridge","thorns","bait","resin","vine","traveler"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink2,plum,wine,ruby,rose,peach,mango,cream,pine,fern,olive,leaf,lime,violet,pink="#292136","#693242","#932f4b","#b54358","#d5575b","#f59676","#ffc150","#ffe9a1","#1b403b","#315645","#528040","#8eb040","#c5da5b","#9961a5","#e3a2cb"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def pad(x,y):
        for i in (-1,1):
            poly([(x,y),(x+8*i,y-6),(x+10*i,y-2),(x+6*i,y+1)],olive)
        rect(x-3,y-2,7,5,leaf)
    def drop(x,y):
        oval(x-3,y-3,7,7,rose)
        rect(x-2,y-2,3,3,peach)
    def bud(x,y):
        oval(x-4,y-4,9,10,mango)
        rect(x-2,y-3,4,5,cream)
    if name=="sundew":
        pad(16,25)
        for x,y in [(6,17),(15,8),(25,14),(15,21)]:
            line([(16,25),(x,y)],leaf)
            oval(x-4,y-4,9,8,wine)
            rect(x-3,y-5,2,3,peach)
            rect(x+2,y-4,2,3,peach)
    elif name=="fork":
        rect(15,15,3,13,olive)
        for s in (-1,1):
            line([(16,22),(16+s*7,13)],leaf,3)
            for t in (-1,1):
                x=16+s*7+t*3
                line([(16+s*7,14),(x,7)],rose,2)
                drop(x,6)
    elif name=="pitcher":
        pad(16,25)
        for x,y in [(10,15),(21,10)]:
            poly([(x-4,y),(x+4,y),(x+2,26),(x-2,26)],leaf)
            rect(x,y-7,4,7,olive)
            oval(x-6,y-4,12,7,ruby)
            oval(x-4,y-3,8,4,plum)
    elif name=="butter":
        pad(16,25)
        for x,y in [(10,10),(22,16)]:
            line([(16,25),(x,y)],olive)
            for u,v in [(-5,0),(0,-5),(5,0),(0,5)]:oval(x+u-2,y+v-2,5,5,violet)
            oval(x-3,y-3,7,7,pink)
            rect(x-1,y-1,3,3,mango)
    elif name=="spray":
        line([(15,27),(17,5)],olive)
        for i in range(4):
            x,y=16+(-1)**i*6,7+i*5
            line([(16,y+3),(x,y)],fern)
            oval(x-3,y-3,7,8,mango)
            rect(x-2,y+1,5,3,ruby)
    elif name=="flytrap":
        pad(16,25)
        for x,y in [(9,13),(21,8)]:
            line([(16,24),(x,y+4)],olive,3)
            for s in [-1,1]:
                line([(x,y+5),(x+s*5,y)],ruby,5)
                rect(x+4*s-1,y-3,2,3,lime)
    elif name=="maw":
        rect(14,16,5,12,fern)
        for s in (-1,1):
            poly([(16,22),(16+s*12,14),(16+s*11,7),(16,15)],wine)
            line([(16,22),(16+s*12,14)],olive,3)
            for i in range(3):
                x,y=16+s*(4+3*i),12-2*i
                poly([(x-2,y+2),(x+1,y+2),(x-s,y-5)],plum)
                line([(x,y+1),(x-s,y-3)],mango,1)
    elif name=="arch":
        line([(5,27),(6,10),(12,5),(21,5),(26,12),(26,27)],fern,5)
        for x,y in [(10,16),(16,12),(22,17)]:
            rect(x-1,6,2,y-6,olive)
            drop(x,y)
    elif name=="pod":
        oval(8,5,16,22,mango)
        for s in (-1,1):
            line([(16,26),(16+s*9,20),(16+s*7,10)],olive,4)
        rect(14,8,3,8,cream)
    elif name=="lamp":
        line([(15,27),(16,15),(21,6),(25,9)],leaf,3)
        line([(16,22),(8,12),(6,15)],olive,3)
        bud(25,13)
        bud(6,19)
    elif name=="bridge":
        for j in range(6):
            x=9-j
            y=8+j*3
            rect(x,y,32-2*x,4,wine if j%2 else rose)
            for u in [x,31-x]:
                rect(u-1,y-2,3,6,fern)
                rect(u-1,y-4,2,3,lime)
    elif name=="thorns":
        for j in range(3):
            x=6+j*7
            line([(x-1,24),(x+3,12),(x+7,24)],olive,3)
            poly([(x,14),(x+2,6),(x+5,14)],rose)
        rect(3,24,26,4,pine)
    elif name=="bait":
        oval(6,10,20,17,plum)
        for x,y in [(10,16),(16,21),(21,15)]:drop(x,y)
        rect(14,6,4,7,leaf)
    elif name=="resin":
        poly([(6,19),(15,4),(25,19)],mango)
        oval(6,11,20,17,mango)
        oval(10,13,10,11,peach)
        rect(16,14,4,4,cream)
    elif name=="vine":
        line([(6,27),(13,18),(24,21),(26,12),(16,6),(9,9)],fern,4)
        for x,y in [(8,23),(23,19),(9,10)]:drop(x,y)
    else:
        for x in (8,15):rect(x,22,5,6,plum)
        rect(8,12,12,12,violet)
        oval(9,5,12,11,peach)
        oval(5,3,17,8,olive)
        rect(10,8,14,3,leaf)
        rect(17,11,2,2,ink2)
        line([(11,16),(14,21),(23,17)],pink,3)
        bud(24,15)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["mawfen."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["carnivorous","wetland","traps",name],
        theme=["fantasy","nature"], file=f"portable/mawfen/{name}.png",
        preview=f"portable/mawfen/{name}.png", version="0.1.0", style="pixel-art",
        source="source/mawfen.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"mawfen.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Mawfen   /   Amber bog     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"mawfen-v0.1.0-contact-sheet.png")

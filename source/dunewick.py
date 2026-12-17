"""Draw sixteen dunewick sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/dunewick")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["awning","shade","jugs","dates","carpet","bales","spices","brazier","skins","lantern","baskets","fan","tagine","dyes","palm","banner"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    bark,oak,sand,cream,blue,aqua,red,clay,gold,purple,plum,green="#4d2938","#ab5836","#ffa950","#ffe79a","#15506c","#2cb5ac","#bc3040","#e5623c","#ffbd4f","#563266","#9a3973","#709443"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w)
    def posts(x,y):
        for a in (x,30-x):
            rect(a,y,3,28-y,bark);rect(a,y,1,27-y,oak)
    def tray():
        rect(5,21,22,7,bark);rect(4,20,24,4,oak);rect(4,20,24,1,sand)
    def jar(x,y,c):
        oval(x-5,y-10,11,11,c);rect(x-2,y-14,5,7,c)
        rect(x-3,y-15,7,3,bark);rect(x-4,y-6,9,2,cream)
    if name=="awning":
        posts(5,6)
        for j in range(6):
            x=4+j*4
            poly([(7+j*3,5),(10+j*3,5),(x+3,12),(x+3,15),(x,15),(x,12)],clay if j%2 else cream)
        rect(7,4,18,2,bark)
    elif name=="shade":
        line([(15,27),(17,4)],bark,3);rect(15,3,4,5,gold)
        poly([(3,12),(16,6),(28,12),(26,15),(6,15)],blue)
        poly([(8,13),(16,6),(21,13)],aqua)
        for x in (5,11,19,25):
            rect(x,15,2,4,gold)
    elif name=="jugs":
        jar(10,27,blue);jar(22,24,clay);jar(19,27,aqua)
    elif name=="dates":
        tray()
        for j in range(4):
            for k in range(4-j):
                x,y=6+5*k+2*j,17-3*j
                oval(x,y,6,5,plum);rect(x+1,y+1,2,1,sand)
        line([(13,8),(20,5),(22,7)],green)
    elif name=="carpet":
        posts(5,4)
        rect(5,6,23,3,oak);rect(9,6,14,18,red);rect(11,9,10,12,purple)
        poly([(16,10),(19,15),(16,19),(12,15)],gold)
        for x in range(9,23,3):
            rect(x,23,2,4,cream)
    elif name=="bales":
        for x,y,c in ((4,21,plum),(14,21,red),(8,14,aqua),(13,7,gold)):
            rect(x,y,13,7,c);oval(x-1,y,7,7,bark);oval(x+1,y+2,3,3,cream);rect(x+8,y,2,7,sand)
    elif name=="spices":
        tray()
        for x,y,c in ((5,12,red),(12,6,gold),(19,10,clay)):
            poly([(x,20),(x+4,y),(x+8,20)],c)
    elif name=="brazier":
        for x in (8,21):
            rect(x,17,3,11,bark)
        poly([(5,13),(27,13),(22,21),(9,21)],blue)
        poly([(9,13),(7,8),(13,10),(17,3),(19,10),(24,7),(22,13)],clay)
        rect(5,13,23,3,gold)
    elif name=="skins":
        posts(6,8);rect(6,9,21,2,bark)
        for x in (11,19):
            rect(x,8,3,10,sand);oval(x-2,14,8,12,oak);rect(x-1,17,5,2,cream)
    elif name=="lantern":
        rect(13,6,5,6,bark);oval(8,8,16,16,gold)
        rect(11,13,10,7,cream)
        for x in (8,15,22):
            rect(x,10,2,12,oak)
        rect(9,22,14,3,bark);rect(7,25,18,3,clay)
        rect(10,7,12,4,clay)
    elif name=="baskets":
        for x,y in ((5,19),(15,19),(10,11)):
            draw.arc((x+1,y-6,x+10,y+6),180,360,fill=sand,width=2)
            rect(x,y,12,9,bark)
            for j in range(3):
                rect(x+1,y+j*3,10,2,sand if j%2 else oak)
    elif name=="fan":
        rect(14,16,4,12,oak)
        poly([(15,22),(3,10),(8,5),(22,5),(28,10)],green)
        for x in (5,10,16,22,26):
            line([(16,19),(x,9)],cream,1)
        rect(13,19,6,4,clay)
    elif name=="tagine":
        oval(4,18,24,10,oak)
        poly([(6,20),(14,8),(18,8),(26,20)],clay)
        rect(13,6,6,4,bark);rect(5,19,22,3,aqua);rect(11,14,10,2,gold)
    elif name=="dyes":
        tray()
        for x,c in ((5,blue),(13,plum),(21,green)):
            rect(x,12,6,8,c);rect(x+1,9,4,4,c);rect(x,7,6,3,sand)
            rect(x+1,14,2,3,cream)
    elif name=="palm":
        rect(15,11,4,15,oak)
        for x,y in ((3,11),(8,5),(16,3),(23,6),(28,12)):
            line([(16,14),((x+16)//2,y),(x,y+4)],green,3)
        rect(11,20,13,8,clay);rect(10,20,15,2,sand)
    else:
        posts(6,6)
        rect(4,7,24,4,oak);rect(9,10,14,13,blue)
        poly([(9,22),(16,27),(22,22)],blue)
        oval(12,12,8,8,gold);oval(15,11,6,7,blue)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["dunewick."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["market","desert","caravan",name],
        theme=["desert","town"], file=f"portable/dunewick/{name}.png",
        preview=f"portable/dunewick/{name}.png", version="0.1.0", style="pixel-art",
        source="source/dunewick.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"dunewick.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Dunewick   /   Caravan market     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"dunewick-v0.1.0-contact-sheet.png")

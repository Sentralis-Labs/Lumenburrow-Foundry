"""Draw sixteen saltspur sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/saltspur")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["maw","crawler","ray","digger","hornback","beetle","spoor","sink","ridge","road","shaker","refuge","explorer","canteen","fang","warning"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,plum,clay,rust,sand,wheat,ivory,teal,jade,mint,gold="#251931","#572536","#9b473c","#d07243","#efae60","#ffd492","#fff4d0","#184451","#258281","#82cfaf","#ffb332"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def eyes(x,y):
        for a in (x-4,x+2):
            rect(a,y,3,3,ink)
            rect(a,y,1,1,ivory)
    if name=="maw":
        rect(8,14,16,14,clay)
        for y in (21,25):rect(8,y,16,2,rust)
        oval(4,4,24,18,rust)
        oval(6,6,20,14,ink)
        for x in (8,13,18,23):
            poly([(x-2,7),(x+2,7),(x,12)],ivory)
            poly([(x-2,18),(x+2,18),(x,14)],wheat)
    elif name=="crawler":
        for x in range(6,26,5):
            line([(x,16),(x-2,23),(x,27)],clay,3)
        oval(5,10,23,11,teal)
        for x in (10,14,18,22):
            rect(x,9,3,10,jade)
            rect(x,7,3,3,mint)
        oval(3,14,12,9,sand)
        eyes(9,17)
    elif name=="ray":
        for x in (10,16,22):line([(16,13),(x,4)],gold,3)
        poly([(3,11),(16,18),(28,11),(22,21),(16,25),(8,21)],jade)
        line([(5,13),(16,20),(26,13)],mint)
        oval(10,14,12,14,teal)
        eyes(16,21)
    elif name=="digger":
        oval(7,8,18,17,sand)
        oval(9,11,14,12,wheat)
        eyes(16,14)
        rect(14,18,4,2,plum)
        for x in (4,19):
            oval(x,19,9,7,clay)
            for j in (1,4,7):rect(x+j,23,1,5,rust)
    elif name=="hornback":
        line([(18,21),(27,17),(26,11)],rust,4)
        oval(8,15,17,9,clay)
        for x in (9,19):rect(x,21,4,7,rust)
        for x in (6,14):poly([(x,13),(x-2,5),(x+3,13)],rust)
        oval(4,11,14,10,sand)
        eyes(11,14)
    elif name=="beetle":
        for y in (12,17,22):line([(4,y+3),(9,y),(22,y),(27,y+3)],plum)
        oval(7,9,18,19,teal)
        oval(8,13,7,13,jade)
        oval(17,13,7,13,jade)
        line([(16,14),(16,7),(20,4)],clay,3)
        eyes(16,10)
    elif name=="spoor":
        for x,y in [(12,23),(19,15),(13,7)]:
            oval(x-7,y-3,14,8,sand)
            oval(x-5,y-2,10,5,clay)
            rect(x-2,y,5,2,plum)
    elif name=="sink":
        oval(3,11,26,17,rust)
        oval(6,12,20,12,plum)
        oval(10,14,12,8,ink)
        for x,y in [(4,12),(9,9),(16,8),(22,11),(18,22),(7,20)]:oval(x,y,6,5,sand)
    elif name=="ridge":
        for y in (6,12,18):
            poly([(3,y+9),(19,y),(28,y+8)],rust)
            poly([(3,y+9),(19,y),(14,y+8)],wheat)
    elif name=="road":
        for i in range(4):
            for j in (-1,0,1):
                x=16+j*(5+i)
                rect(x-2-i,8+i*5,4+i,4,clay if (i+j)%2 else rust)
        for x,y in [(5,20),(19,13),(13,24)]:oval(x,y,8,4,sand)
    elif name=="shaker":
        rect(14,5,4,23,clay)
        rect(4,8,24,3,plum)
        for x in (7,12,20,25):
            y=14+x%4
            rect(x,11,1,y-9,rust)
            oval(x-2,y,5,6,jade)
            rect(x-2,y+2,5,2,gold)
    elif name=="refuge":
        for x,y in [(12,4),(5,13),(19,18)]:
            rect(x,y,9,28-y,clay)
            for h in range(y,26,6):rect(x-1,h,11,3,rust)
            rect(x,y,9,2,sand)
    elif name=="explorer":
        for x in (10,18):rect(x,18,4,10,plum)
        rect(8,13,16,10,jade)
        oval(7,4,18,14,sand)
        rect(9,9,14,6,plum)
        for x in (12,18):rect(x,11,2,2,ivory)
        rect(6,6,17,3,wheat)
        line([(10,16),(23,17),(27,13)],rust,3)
    elif name=="canteen":
        line([(6,21),(5,8),(10,5),(21,5),(26,10),(25,21)],rust)
        oval(7,11,18,17,jade)
        rect(13,8,6,6,teal)
        rect(12,7,8,3,clay)
        rect(9,19,14,3,mint)
    elif name=="fang":
        poly([(7,5),(24,8),(22,18),(11,27),(14,16)],sand)
        poly([(8,8),(19,11),(18,19),(11,27),(14,16)],ivory)
        line([(8,7),(23,10)],rust,3)
        line([(8,8),(14,16),(11,27),(21,19)],clay,2)
    else:
        rect(13,13,4,15,plum)
        poly([(5,11),(15,3),(25,11),(15,20)],clay)
        poly([(9,11),(15,6),(21,11),(15,16)],gold)
        rect(14,8,2,5,ink)
        rect(14,14,2,1,ink)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["saltspur."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["desert","burrow","crossing",name],
        theme=["desert","fantasy"], file=f"portable/saltspur/{name}.png",
        preview=f"portable/saltspur/{name}.png", version="0.1.0", style="pixel-art",
        source="source/saltspur.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"saltspur.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Saltspur   /   Salt road     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"saltspur-v0.1.0-contact-sheet.png")

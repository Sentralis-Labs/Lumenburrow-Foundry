"""Draw sixteen blinkbook sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/blinkbook")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["book","desk","seat","board","locker","bin","shelf","reader","artist","drummer","swimmer","sprinter","scholar","bag","pencil","apple"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,soil,wood,cream,sun,pink,red,berry,sage,moss,teal,plum="#452130","#6e3741","#b66845","#ffe8b8","#ffb834","#ff9696","#e84455","#941c4b","#95b545","#438660","#2a5856","#894168"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    grape,iris,mint,lemon,navy="#593884","#9662e8","#2ecfb6","#ffe35a","#241437"
    def blink(f):
        rect(5,4,22,24,grape)
        rect(8,5,18,21,cream)
        rect(6,3,21,21,red)
        rect(6,3,4,21,berry)
        for x in (12,20):
            h=[8,7,5,3,1,2,4,6][f]
            y=12-h//2
            if h>1:
                oval(x,y,6,h,cream)
                rect(x+2,y+h//4,2,max(1,h//2),navy)
            else: rect(x,y,6,1,navy)
        rect(15,19,8,2,navy)
        rect(16,20,2,3,cream)
        rect(20,20,2,3,cream)
        rect(11,25,4,5,lemon)
    if name=="book": blink(0)
    elif name=="desk":
        for x in (6,22):
            rect(x,15,4,11,grape)
            rect(x-2,25,7,3,navy)
        rect(4,11,24,8,mint)
        rect(3,8,26,4,iris)
        rect(6,4,10,4,red)
        for x in (9,19):
            oval(x,12,5,6,cream)
            rect(x+1,14,2,3,navy)
    elif name=="seat":
        for x in (7,21):
            poly([(x,9),(x+1,3),(x+4,9)],sun)
            rect(x,19,4,10,teal)
        rect(7,8,18,10,moss)
        rect(5,17,22,5,sage)
        for x in (10,18): oval(x,10,4,5,navy)
    elif name=="board":
        for x in (5,24): rect(x,8,3,20,grape)
        rect(3,5,26,18,iris)
        rect(6,8,20,12,teal)
        for x in (9,13): rect(x,10,2,8,cream)
        line([(18,11),(23,17)],cream)
        line([(18,17),(23,11)],cream)
        for x in (10,18): oval(x,3,5,5,navy)
    elif name=="locker":
        rect(7,3,18,26,grape)
        rect(9,5,14,22,iris)
        for y in (20,23): rect(12,y,8,1,navy)
        for x in (10,17):
            oval(x,6,5,7,cream)
            rect(x+1,8,2,4,navy)
        rect(13,14,7,2,navy)
        rect(14,15,2,3,cream)
    elif name=="bin":
        line([(3,14),(9,18),(23,18),(28,14)],berry,3)
        poly([(6,9),(26,9),(22,28),(10,28)],red)
        oval(5,5,22,8,berry)
        oval(7,6,18,5,navy)
        for x in (11,18): oval(x,14,4,5,cream)
        rect(13,21,7,2,navy)
    elif name=="shelf":
        rect(4,6,24,22,wood)
        rect(6,11,20,14,soil)
        for i,c in enumerate((red,lemon,mint,iris,pink)):
            rect(7+4*i,14+i%3,3,10-i%3,c)
        for x in (8,18):
            oval(x,3,6,7,cream)
            rect(x+2,5,3,4,navy)
    elif name=="reader":
        for x in (8,21): poly([(x,9),(x+1,3),(x+4,9)],lemon)
        rect(6,8,20,17,iris)
        for x in (8,18):
            oval(x,10,6,7,cream)
            rect(x+2,13,2,3,navy)
        poly([(4,17),(16,20),(28,17),(28,26),(16,29),(4,26)],mint)
        rect(15,20,2,9,teal)
    elif name=="artist":
        oval(4,8,19,20,mint)
        oval(3,5,20,7,red)
        rect(11,3,4,3,berry)
        for x in (8,15): oval(x,14,3,5,navy)
        rect(22,12,3,16,sun)
        oval(21,5,7,10,pink)
        rect(22,12,5,4,grape)
    elif name=="drummer":
        oval(6,4,20,20,sage)
        oval(10,6,12,12,cream)
        oval(14,8,6,8,navy)
        rect(7,20,18,9,red)
        rect(6,19,20,3,lemon)
        for x in (4,27): line([(x,11),(16,23)],wood)
    elif name=="swimmer":
        poly([(3,8),(16,13),(29,8),(26,21),(6,21)],mint)
        oval(6,5,20,22,grape)
        oval(4,19,24,9,sun)
        for x in (8,16):
            oval(x,10,8,8,sky)
            rect(x+3,12,3,4,navy)
        rect(24,4,3,12,red)
    elif name=="sprinter":
        for x in (5,25):
            line([(x,5),(16,15)],navy)
            oval(x-2,3,5,5,pink)
        oval(6,8,20,16,red)
        rect(6,10,20,3,lemon)
        for x in (10,19): rect(x,14,3,4,navy)
        rect(10,20,12,9,cream)
        rect(15,21,2,6,navy)
    elif name=="scholar":
        for x in (5,18): oval(x,3,8,11,grape)
        oval(5,8,20,20,pink)
        for x in (8,16):
            oval(x,12,8,8,navy)
            oval(x+1,13,6,6,cream)
            rect(x+3,14,2,4,navy)
        rect(24,15,4,14,sun)
        poly([(24,15),(26,10),(28,15)],navy)
    elif name=="bag":
        oval(10,3,12,10,navy)
        oval(12,5,8,6,cream)
        rect(5,9,22,19,red)
        rect(8,18,16,8,berry)
        rect(8,17,16,2,sun)
        for x in (9,19): rect(x,11,4,4,cream)
    elif name=="pencil":
        poly([(4,22),(22,4),(28,10),(10,28),(3,29)],sun)
        line([(9,23),(24,8)],lemon,2)
        poly([(3,29),(4,22),(10,28)],navy)
        line([(21,5),(27,11)],pink,5)
    else:
        oval(4,7,24,22,red)
        rect(14,4,3,8,wood)
        oval(17,3,9,5,sage)
        for x in (9,19): oval(x,13,4,6,navy)
        rect(12,21,8,2,navy)
        rect(13,22,2,3,cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["blinkbook."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["monster","school","classroom",name],
        theme=["monster","school"], file=f"portable/blinkbook/{name}.png",
        preview=f"portable/blinkbook/{name}.png", version="0.1.0", style="pixel-art",
        source="source/blinkbook.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




blinking=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    blink(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'book.png').tobytes()
    unique.add(cell.tobytes())
    blinking.paste(cell,(32*frame,0))
assert len(unique)==8
blinking.save(out/"blinking.png")
records["blinkbook.book"]["animations"]={"blink":dict(file="portable/blinkbook/blinking.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"blinkbook.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Monster School Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"blinkbook-v0.1.0-contact-sheet.png")

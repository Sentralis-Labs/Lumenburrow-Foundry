"""Draw sixteen ridespur sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/ridespur")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["rider","cargo","helmet","signal","shelter","locker","counter","pannier","post","sign","island","railing","steps","map","pump","stand"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    steel,ink,tire,mat,lightmint,orange,clay,cream,green,gray="#818ca4","#192239","#41465d","#146666","#7ed7af","#f9a62c","#c85a3d","#f9d591","#597d36","#a2b3b9"
    def dot(x,y,r,c):oval(x-r,y-r,2*r+1,2*r+1,c)
    def line(p,c,w=2):draw.line(p,c,width=w)
    def cycle():
        for x in (8,23):
            dot(x,22,5,steel)
            dot(x,22,3,tire)
        line([(8,22),(12,14),(22,14),(16,22),(8,22)],lightmint,2)
        line([(23,22),(21,11),(24,11)],orange,2)
    if name=="rider":
        cycle()
        line([(12,12),(17,17),(14,22)],clay,3)
        line([(11,13),(16,9),(21,13)],teal,3)
        dot(17,6,3,cream)
        rect(13,3,8,3,orange)
        rect(18,6,1,1,ink)
    elif name=="cargo":
        cycle()
        rect(3,7,13,10,orange)
        rect(4,9,11,3,clay)
        rect(5,5,8,4,cream)
    elif name=="helmet":
        oval(5,8,21,15,teal)
        rect(5,17,23,4,lightmint)
        for x in (11,16,21):rect(x,11,2,4,ink)
        line([(10,21),(16,27),(21,21)],steel)
    elif name=="signal":
        rect(14,13,4,15,steel)
        rect(10,4,12,17,tire)
        dot(16,9,3,red)
        dot(16,17,3,mat)
        rect(12,23,8,3,orange)
    elif name=="shelter":
        for x in (5,24):rect(x,8,3,20,ink)
        rect(3,5,26,5,mat)
        for y in (15,24):
            rect(7,y,18,2,steel)
            for x in (9,15,21):rect(x,y-3,3,4,orange)
    elif name=="locker":
        rect(6,4,20,24,tire)
        for j in range(3):
            for i in range(2):
                rect(7+i*9,5+j*7,8,6,mat)
                rect(12+i*9,7+j*7,2,2,orange)
    elif name=="counter":
        rect(10,4,12,24,mat)
        rect(11,7,10,15,ink)
        for j in range(3):rect(12+j*3,18-j*3,2,3+j*3,lightmint)
        rect(7,25,18,3,steel)
    elif name=="pannier":
        line([(11,12),(11,7),(21,7),(21,12)],ink)
        rect(5,11,22,17,mat)
        rect(5,11,22,5,tire)
        rect(13,14,6,6,orange)
        rect(9,23,14,2,lightmint)
    elif name=="post":
        rect(10,23,12,5,steel)
        rect(13,6,6,18,orange)
        for y in (8,15):rect(13,y,6,3,cream)
    elif name=="sign":
        rect(15,12,3,16,steel)
        poly([(4,5),(21,5),(28,11),(21,17),(4,17)],teal)
        line([(14,8),(18,11),(14,14)],lightmint)
        rect(8,10,9,2,lightmint)
    elif name=="island":
        for x,y in [(7,14),(16,10),(24,14)]:dot(x,y,5,green)
        rect(4,17,24,11,steel)
        rect(4,17,24,3,gray)
    elif name=="railing":
        for x in range(5,27,5):rect(x,10,3,18,teal)
        rect(4,8,25,4,orange)
        rect(4,20,25,3,steel)
    elif name=="steps":
        for j in range(5):
            rect(4+j*4,24-j*4,23-j*4,4,steel)
            rect(4+j*4,24-j*4,23-j*4,2,tire)
        line([(5,21),(23,3)],mat,2)
    elif name=="map":
        for x in (6,23):rect(x,11,3,17,ink)
        rect(4,5,24,17,mat)
        rect(6,7,20,12,lightmint)
        line([(9,16),(13,12),(19,13),(22,9)],clay)
        dot(9,16,2,ink)
    elif name=="pump":
        rect(13,7,6,20,orange)
        line([(15,22),(24,22),(24,12),(21,10)],ink)
        rect(7,5,18,4,mat)
        rect(8,25,16,3,steel)
    else:
        rect(5,22,22,6,steel)
        line([(9,23),(9,8),(22,8),(22,23)],mat,4)
        rect(14,6,5,5,orange)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["ridespur."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["cycle","infrastructure","travel",name],
        theme=["modern","urban"], file=f"portable/ridespur/{name}.png",
        preview=f"portable/ridespur/{name}.png", version="0.1.0", style="pixel-art",
        source="source/ridespur.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"ridespur.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Ridespur   /   Commuter route     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"ridespur-v0.1.0-contact-sheet.png")

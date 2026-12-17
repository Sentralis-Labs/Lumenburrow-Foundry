"""Draw sixteen metrojet sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/metrojet")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["cab","middle","motor","pod","rescue","joint","span","bend","pier","offset","stop","platform","ticket","passenger","reader","attendant"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    night,glass,steel,gray,silver,white,warm,teal,cyan,mint,orange,rust,amber,coal="#15263b","#21425f","#446184","#8096ac","#adbfc8","#dee5df","#fef4df","#007e8d","#33bbc2","#87e3d4","#eb5237","#a93739","#f6b340","#595666"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def skirts(c):
        rect(3,20,26,6,c)
        rect(3,22,26,2,night)
        for x in [7,22]:rect(x,22,3,2,gray)
    if name=="cab":
        skirts(teal)
        poly([(3,9),(21,9),(29,19),(29,21),(3,21)],white)
        poly([(20,10),(23,10),(28,17),(20,17)],steel)
        rect(5,11,5,6,glass)
        rect(12,11,6,6,glass)
        rect(3,18,17,2,cyan)
        rect(25,19,3,2,amber)
    elif name=="middle":
        skirts(teal)
        rect(3,8,26,13,white)
        for x in (4,21):
            rect(x,10,7,11,teal)
            rect(x+1,11,5,5,night)
        rect(12,11,8,6,glass)
        rect(10,6,12,2,gray)
    elif name=="motor":
        skirts(amber)
        rect(3,14,12,7,orange)
        rect(15,8,14,13,amber)
        rect(15,9,11,7,glass)
        rect(14,7,15,3,steel)
        rect(19,4,4,3,orange)
    elif name=="pod":
        skirts(cyan)
        oval(5,8,22,15,silver)
        rect(5,12,22,6,night)
        for x in [9,15,21]:rect(x,12,2,6,gray)
        rect(15,5,2,6,steel)
        oval(10,3,12,4,teal)
    elif name=="rescue":
        skirts(orange)
        rect(4,8,24,13,orange)
        rect(4,11,24,5,glass)
        rect(11,10,10,11,white)
        for x in (12,17):rect(x,12,3,5,night)
        rect(3,7,26,3,silver)
        for x in (6,22):rect(x,5,4,2,rust)
    elif name=="joint":
        for i in range(6):
            rect(7+i*3,8,3,18,night if i%2 else steel)
        rect(5,24,22,4,amber)
    elif name=="span":
        rect(3,13,26,10,gray)
        rect(3,11,26,4,white)
        rect(3,16,26,2,glass)
        for x in range(4,28,6):rect(x,20,4,1,silver)
    elif name=="bend":
        poly([(3,5),(11,5),(13,12),(19,17),(27,19),(27,27),(14,24),(5,16)],gray)
        poly([(6,5),(9,5),(10,13),(18,20),(27,22),(27,25),(16,23),(7,15)],glass)
    elif name=="pier":
        poly([(5,9),(27,9),(20,16),(20,27),(12,27),(12,16)],silver)
        rect(9,25,14,3,steel)
        rect(14,14,4,10,teal)
        rect(4,6,24,5,gray)
        rect(12,4,8,2,glass)
    elif name=="offset":
        rect(6,8,7,20,silver)
        line([(10,21),(23,10)],gray,5)
        rect(4,7,24,5,silver)
        rect(18,5,8,2,glass)
        rect(8,13,3,13,teal)
    elif name=="stop":
        line([(5,23),(21,12)],rust,5)
        rect(19,10,6,14,orange)
        rect(16,9,12,6,orange)
        for x in (18,24):rect(x,9,2,6,warm)
        rect(21,6,2,4,glass)
        oval(19,3,6,5,rust)
        rect(3,23,25,5,steel)
    elif name=="platform":
        rect(19,10,5,16,gray)
        rect(5,7,22,4,teal)
        rect(7,10,9,7,glass)
        rect(8,13,5,2,amber)
        rect(3,21,26,7,steel)
        rect(3,21,26,2,amber)
    elif name=="ticket":
        rect(4,10,24,15,silver)
        rect(4,12,24,3,teal)
        rect(20,17,5,5,glass)
        for x in (7,10,13):rect(x,17,2,6,night)
    elif name=="passenger":
        line([(8,27),(13,19),(19,27)],steel,4)
        rect(9,12,10,10,teal)
        oval(10,4,10,10,"#c88455")
        rect(10,4,11,4,coal)
        rect(18,9,2,2,night)
        line([(14,14),(17,18),(23,18)],cyan,3)
        rect(21,18,7,9,orange)
    elif name=="reader":
        rect(10,14,12,14,steel)
        rect(7,6,18,14,gray)
        rect(10,8,12,7,night)
        rect(13,10,6,3,mint)
        rect(12,17,8,2,teal)
    else:
        for x in (9,16):rect(x,20,5,8,glass)
        rect(8,12,14,11,teal)
        rect(8,18,14,2,amber)
        oval(10,4,12,10,"#a26748")
        rect(9,4,16,5,glass)
        rect(11,6,15,2,cyan)
        rect(18,10,2,2,night)
        line([(18,15),(25,18),(26,12)],teal,3)
        rect(22,9,7,5,orange)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["metrojet."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["monorail","platform","transit",name],
        theme=["modern","urban"], file=f"portable/metrojet/{name}.png",
        preview=f"portable/metrojet/{name}.png", version="0.1.0", style="pixel-art",
        source="source/metrojet.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"metrojet.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Metrojet   /   Metro loop     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"metrojet-v0.1.0-contact-sheet.png")

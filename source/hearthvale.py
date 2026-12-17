"""Draw sixteen hearthvale sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/hearthvale")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["window","cupboard","loom","alcove","hearth","wash","herbs","rug","desk","clock","cradle","dresser","chair","broom","lamp","books"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    oak,night,maple,honey,cream,brick,clay,lichen,moss,pine,glaze,sage="#683431","#332337","#a9563b","#e69b4a","#ffda89","#993037","#e55c3a","#9eb546","#65773a","#19403c","#277371","#58b895"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def dot(x,y,r,c):oval(x-r,y-r,r*2+1,2*r+1,c)
    def arch(c):
        oval(5,4,22,20,oak)
        rect(5,14,22,14,oak)
        oval(8,7,16,16,c)
        rect(8,15,16,11,c)
    if name=="window":
        arch(pine)
        dot(16,15,7,sage);dot(14,13,4,light)
        rect(15,8,2,15,oak);rect(9,14,15,2,oak)
        rect(3,24,26,4,maple);rect(9,23,14,3,lichen)
    elif name=="cupboard":
        arch(maple)
        rect(15,7,2,18,oak)
        for x in (9,18):
            rect(x,12,5,11,glaze);rect(x,13,5,2,sage)
        for x in (13,18):dot(x,19,1,cream)
    elif name=="loom":
        for x in [6,23]:rect(x,5,3,23,maple)
        rect(4,6,24,3,oak)
        for x in range(9,23,3):rect(x,8,1,16,cream)
        rect(8,15,16,10,glaze)
        line([(9,18),(13,21),(17,18),(21,21)],sage)
        line([(8,12),(22,14)],honey)
        rect(5,25,21,2,oak)
    elif name=="alcove":
        arch(night)
        rect(4,23,24,5,maple)
        rect(5,19,21,6,brick)
        oval(7,16,10,5,cream)
        rect(15,18,11,6,clay);rect(17,18,2,6,honey)
        rect(13,8,5,5,honey);rect(15,9,2,3,light)
    elif name=="hearth":
        rect(12,4,8,11,maple)
        poly([(4,15),(10,9),(22,9),(28,15)],brick)
        rect(5,15,22,13,oak);rect(8,16,16,10,night)
        poly([(11,25),(10,20),(14,22),(16,16),(21,25)],clay)
        dot(16,23,2,light);rect(4,14,24,3,maple)
    elif name=="wash":
        rect(7,21,18,7,oak)
        for x in [5,12,20]:rect(x,20,5,6,maple)
        oval(4,13,24,11,glaze);oval(6,14,20,6,sage)
        line([(9,15),(9,9),(13,6),(18,6),(18,10)],honey,3)
        rect(17,13,2,4,sky)
    elif name=="herbs":
        arch(night)
        rect(5,11,22,3,maple)
        for x in [9,15,21]:
            rect(x,11,2,8,honey);oval(x-2,15,6,9,moss)
            rect(x,18,2,6,lichen)
    elif name=="rug":
        oval(3,12,26,16,brick);oval(5,14,22,12,honey)
        oval(7,15,18,10,glaze)
        poly([(9,20),(16,16),(23,20),(16,23)],cream)
        dot(16,20,2,clay)
    elif name=="desk":
        for x in (5,23):rect(x,17,3,11,oak)
        rect(4,15,24,5,maple)
        rect(9,12,10,4,cream)
        rect(20,10,6,6,glaze)
        line([(23,11),(27,4)],sage,3)
        rect(7,20,9,4,oak);rect(11,21,3,2,honey)
    elif name=="clock":
        rect(10,10,12,18,oak);rect(12,14,8,11,maple)
        rect(15,14,2,8,honey);dot(16,22,2,cream)
        dot(16,11,8,brick);dot(16,11,6,cream)
        line([(16,7),(16,11),(20,13)],oak)
        rect(8,26,16,2,maple)
    elif name=="cradle":
        line([(4,21),(9,26),(22,26),(27,21)],oak,3)
        oval(5,10,22,14,maple);oval(6,9,18,9,cream)
        rect(12,13,14,7,sage)
        rect(6,16,20,5,oak)
        for x in [8,13,18,23]:rect(x,15,2,7,honey)
    elif name=="dresser":
        arch(brick)
        for x in (10,16,22):dot(x,13,3,light);dot(x,13,1,glaze)
        rect(4,16,24,12,maple)
        for y in [17,22]:
            rect(6,y,20,4,oak);rect(13,y+1,6,2,honey)
    elif name=="chair":
        for x in [7,22]:rect(x,13,3,15,oak)
        oval(7,5,18,15,glaze);oval(10,7,12,10,sage)
        rect(6,18,20,6,oak);rect(6,16,20,5,clay)
        rect(9,17,14,1,cream)
    elif name=="broom":
        line([(10,21),(22,5)],oak,3)
        poly([(6,18),(16,19),(18,27),(3,27)],honey)
        rect(7,19,9,3,brick)
        for x in (6,10,14):rect(x,24,2,4,maple)
    elif name=="lamp":
        rect(14,12,4,15,oak)
        rect(9,25,14,3,glaze)
        poly([(4,16),(10,6),(22,6),(27,16)],brick)
        rect(6,15,20,3,clay)
        rect(10,16,12,3,honey)
        rect(15,4,3,3,oak)
    else:
        arch(pine)
        for i in range(4):
            x=8+4*i
            rect(x,12+i%2,4,12,[glaze,clay,lichen,honey][i])
            rect(x,15,4,2,cream)
        rect(5,24,22,4,maple)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["hearthvale."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["interior","furniture","house",name],
        theme=["medieval","fantasy"], file=f"portable/hearthvale/{name}.png",
        preview=f"portable/hearthvale/{name}.png", version="0.1.0", style="pixel-art",
        source="source/hearthvale.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"hearthvale.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Hearthvale   /   Burrow rooms     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"hearthvale-v0.1.0-contact-sheet.png")

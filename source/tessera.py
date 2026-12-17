"""Draw sixteen tessera sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/tessera")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["sun","knot","bird","wave","shards","tray","nippers","mortar","trowel","mallet","desk","seat","basin","urn","artisan","plan"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    coal,lake,mint,ivory,copper,brick,lemon,denim,blue,plum="#21213b","#127980","#61c8aa","#fff3d1","#c28151","#ae4a3f","#ffc556","#374673","#729ec5","#703a51"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def gem(x,y,r,c):poly([(x-r,y),(x,y-r),(x+r,y),(x,y+r)],c)
    def disk(c):
        oval(3,3,26,26,coal)
        oval(5,5,22,22,c)
        for x,y in [(5,16),(8,8),(16,5),(23,8),(26,16),(23,23),(16,26),(8,23)]:rect(x-1,y-1,3,3,lemon)
    if name=="sun":
        disk(lake)
        for x,y in [(9,9),(14,6),(19,9),(19,19),(14,22),(9,19),(6,14),(22,14)]:
            rect(x,y,4,4,ivory)
        gem(16,16,7,brick)
        gem(16,16,4,lemon)
    elif name=="knot":
        rect(3,3,26,26,denim)
        for x,y,c in [(12,12,mint),(19,19,ivory)]:
            gem(x,y,9,c)
            gem(x,y,5,denim)
        line([(13,20),(19,14)],mint,3)
    elif name=="bird":
        disk(brick)
        oval(8,13,13,10,ivory)
        rect(17,9,5,9,ivory)
        rect(20,10,2,2,coal)
        rect(22,12,4,2,lemon)
        poly([(6,11),(17,17),(14,20),(10,19)],lake)
    elif name=="wave":
        rect(3,8,26,20,lake)
        for x,y in [(4,14),(16,14),(4,22),(16,22)]:
            line([(x,y),(x+3,y-3),(x+8,y+2),(x+11,y-1)],ivory,3)
        rect(3,7,26,2,lemon)
        rect(3,26,26,2,lemon)
    elif name=="shards":
        for x,y,c in [(8,22,mint),(17,24,lemon),(24,19,brick),(14,15,lake),(22,10,blue)]:
            poly([(x-4,y+3),(x-3,y-3),(x+3,y-1),(x+4,y+4)],plum)
            poly([(x-4,y+2),(x-3,y-4),(x+3,y-2),(x+4,y+3)],c)
    elif name=="tray":
        rect(3,9,26,19,copper)
        for j,c in enumerate([lemon,brick,mint,lake,ivory,blue]):
            x,y=4+j%3*8,10+j//3*9
            rect(x,y,7,8,plum)
            for u in [x,x+4]:
                for v in [y+1,y+5]:rect(u,v,3,3,c)
    elif name=="nippers":
        for s in [-1,1]:
            line([(16+6*s,27),(16,14),(16-4*s,10),(16-3*s,6)],denim,4)
            line([(16+6*s,27),(16+3*s,20)],brick,4)
        oval(13,11,6,6,blue)
    elif name=="mortar":
        line([(7,16),(14,5),(19,5),(25,16)],denim)
        poly([(5,14),(27,14),(23,28),(9,28)],copper)
        oval(4,10,24,9,plum)
        oval(6,9,19,8,blue)
        rect(9,20,14,2,lemon)
    elif name=="trowel":
        line([(7,26),(18,15)],denim,3)
        line([(6,27),(12,21)],brick,5)
        poly([(11,12),(27,4),(21,21)],blue)
        line([(16,16),(23,9)],ivory)
    elif name=="mallet":
        line([(17,12),(8,27)],copper,4)
        poly([(6,10),(10,3),(28,13),(24,20)],denim)
        line([(9,10),(12,5)],blue,4)
    elif name=="desk":
        for x in (5,23):rect(x,15,4,13,plum)
        rect(3,10,26,10,copper)
        rect(6,6,20,11,ivory)
        for x in [10,16,22]:gem(x,11,3,lake)
    elif name=="seat":
        for x in (6,21):rect(x,18,5,10,blue)
        rect(3,10,26,11,denim)
        for x in (7,15,23):gem(x,15,4,mint)
        rect(3,10,26,2,ivory)
    elif name=="basin":
        rect(12,14,8,14,denim)
        rect(8,25,16,3,blue)
        oval(4,9,24,12,copper)
        oval(3,7,26,10,lemon)
        oval(6,8,20,7,lake)
        rect(9,10,10,2,mint)
    elif name=="urn":
        oval(7,10,18,18,brick)
        rect(12,6,8,6,copper)
        rect(10,5,12,3,lemon)
        for x in (10,16,22):gem(x,18,3,ivory)
    elif name=="artisan":
        for x in (9,16):rect(x,21,5,7,plum)
        rect(9,13,12,11,lake)
        oval(10,4,12,12,copper)
        rect(18,10,2,2,coal)
        oval(7,3,14,7,brick)
        line([(10,16),(15,20),(24,18)],mint,3)
        gem(24,16,4,lemon)
    else:
        rect(6,4,20,24,copper)
        rect(8,5,16,21,ivory)
        for x in (12,19):
            for y in (10,17):gem(x,y,4,brick)
        rect(9,22,14,2,lake)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["tessera."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["mosaic","ceramic","courtyard",name],
        theme=["medieval","craft"], file=f"portable/tessera/{name}.png",
        preview=f"portable/tessera/{name}.png", version="0.1.0", style="pixel-art",
        source="source/tessera.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"tessera.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Tessera   /   Mosaic court     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"tessera-v0.1.0-contact-sheet.png")

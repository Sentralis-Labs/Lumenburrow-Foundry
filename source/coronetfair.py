"""Draw sixteen coronetfair sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/coronetfair")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["steed","swan","fox","carousel","booth","ticket","rope","prize","juggler","drummer","horn","trumpet","candy","wheel","banner","balloons"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    plum,ruby,coral,sun,straw,oak,teal,lagoon,sage="#593040","#b33b46","#dc6042","#f8ca69","#f5e2aa","#854732","#1c636f","#48a39a","#8dc8a4"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def pole():
        rect(15,4,3,23,sun)
        rect(12,25,9,3,oak)
        rect(14,3,5,3,coral)
    def ride():
        pole()
        oval(8,13,16,8,straw)
        rect(13,12,6,6,ruby)
        rect(15,14,2,2,sun)
    if name=="steed":
        ride()
        line([(20,16),(22,9),(27,11)],straw,5)
        rect(18,8,3,6,coral)
        rect(23,9,2,2,ink)
        line([(9,15),(5,14),(4,20)],ruby,4)
        for x in [10,20]:line([(x,18),(x+3,20),(x,23)],straw)
    elif name=="swan":
        ride()
        line([(20,17),(24,13),(21,9),(26,8)],straw,4)
        rect(24,8,2,2,ink)
        rect(26,10,4,2,coral)
        for i in range(3):line([(12,18),(5+i,16-i*4)],sun,3)
    elif name=="fox":
        pole()
        oval(8,13,16,8,coral)
        poly([(19,8),(23,12),(28,14),(21,17)],coral)
        poly([(20,13),(27,14),(21,17)],straw)
        rect(22,12,2,2,ink)
        rect(27,13,2,2,ink)
        rect(13,13,5,5,teal)
        line([(10,17),(4,12),(7,7)],coral,4)
        rect(5,6,5,4,straw)
        for s in [-1,1]:line([(16+s*4,18),(16+s*10,22)],coral,3)
    elif name=="carousel":
        rect(14,9,4,17,teal)
        for x in [6,23]:rect(x,12,2,14,sun)
        rect(3,24,26,4,ruby)
        poly([(3,13),(16,4),(28,13)],ruby)
        poly([(11,13),(16,4),(21,13)],straw)
        rect(4,13,24,2,sun)
        rect(15,3,7,3,coral)
        for x in [5,19]:rect(x,18,8,4,oak)
    elif name=="booth":
        rect(6,6,20,22,teal)
        rect(9,9,14,10,plum)
        for j in range(6):rect(4+j*4,5,4,5,coral if j%2 else straw)
        rect(4,18,24,3,oak)
        for x in (9,15,21):rect(x,23,2,3,sun)
    elif name=="ticket":
        poly([(3,9),(28,9),(28,13),(25,16),(28,19),(28,23),(3,23),(3,19),(6,16),(3,13)],coral)
        for y in [10,15,20]:rect(20,y,1,3,plum)
        poly([(13,10),(17,16),(13,21),(9,16)],straw)
    elif name=="rope":
        line([(6,13),(11,19),(20,19),(25,13)],ruby,3)
        for x in [6,25]:
            rect(x-1,11,3,17,teal)
            oval(x-3,7,7,7,oak)
            rect(x-1,8,3,3,sun)
            rect(x-3,25,7,3,plum)
    elif name=="prize":
        oval(7,10,18,18,oak)
        for x in [6,19]:oval(x,6,7,8,oak)
        oval(10,15,12,9,straw)
        for x in [11,19]:rect(x,14,2,3,ink)
        rect(14,18,4,3,plum)
        rect(8,24,16,3,ruby)
    elif name=="juggler":
        rect(11,23,4,5,ruby)
        rect(17,23,4,5,teal)
        rect(11,16,10,8,lagoon)
        oval(11,8,10,10,straw)
        rect(13,12,2,2,plum)
        rect(17,12,2,2,plum)
        line([(12,19),(6,16),(5,13)],ruby,3)
        line([(20,19),(25,15),(26,12)],sun,3)
        for x,y,c in [(6,6,coral),(14,2,sun),(22,5,sage)]:oval(x,y,5,5,c)
    elif name=="drummer":
        rect(10,22,4,6,teal)
        rect(17,22,4,6,teal)
        rect(9,12,12,12,ruby)
        oval(10,6,11,9,straw)
        rect(17,10,2,2,ink)
        rect(9,3,13,6,coral)
        rect(8,7,16,2,sun)
        rect(15,16,12,8,teal)
        rect(14,15,14,2,sun)
        line([(9,19),(21,12)],oak,2)
    elif name=="horn":
        oval(7,11,19,15,sun)
        oval(10,14,13,9,(0,0,0,0))
        line([(4,19),(19,11)],oak,3)
        poly([(14,12),(18,4),(27,14)],sun)
        line([(18,4),(27,14)],coral,2)
    elif name=="trumpet":
        rect(3,14,19,3,oak)
        poly([(17,15),(28,7),(28,24)],sun)
        rect(26,8,2,16,coral)
        line([(8,16),(8,22),(18,22),(18,16)],sun)
        for x in (10,14,18):rect(x,11,2,9,coral)
    elif name=="candy":
        line([(16,12),(16,27)],oak,3)
        oval(6,3,20,19,ruby)
        oval(8,5,16,15,straw)
        line([(10,13),(11,9),(18,8),(21,14),(16,17),(14,13),(16,12)],coral)
    elif name=="wheel":
        line([(6,27),(16,11),(26,27)],teal,3)
        oval(6,3,20,20,oak)
        oval(8,5,16,16,sun)
        for i in (0,1):
            line([(10,7+12*i),(22,19-12*i)],ruby,3)
        oval(13,10,7,7,teal)
    elif name=="banner":
        rect(6,3,3,25,oak)
        poly([(9,6),(28,6),(23,12),(28,19),(9,19)],teal)
        poly([(16,7),(21,12),(16,17),(11,12)],sun)
        rect(5,3,5,4,ruby)
    else:
        for x,y,c in [(9,10,coral),(23,8,teal),(16,5,ruby)]:
            line([(x,y+7),(15,24),(17,27)],oak,1)
            oval(x-5,y-3,11,13,c)
            rect(x-2,y,2,4,straw)
        rect(13,23,6,3,sun)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["coronetfair."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["festival","fair","carousel",name],
        theme=["fantasy","woodland"], file=f"portable/coronetfair/{name}.png",
        preview=f"portable/coronetfair/{name}.png", version="0.1.0", style="pixel-art",
        source="source/coronetfair.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"coronetfair.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Coronetfair   /   Woodland carnival     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"coronetfair-v0.1.0-contact-sheet.png")

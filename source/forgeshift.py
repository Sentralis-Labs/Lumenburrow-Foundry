"""Draw sixteen forgeshift sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/forgeshift")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["smith","tender","ladle","mould","tongs","rollers","tank","ingots","ore","bellows","kiln","stamp","chain","vise","blade","check"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,steel,iron,fire,hot="#251d36","#86a4be","#4d5973","#fa5a2d","#ffdc68"
    def line(points,c,width=2):
        draw.line(points,c,width=width)
    def block(x,y):
        poly([(x,y+4),(x+3,y),(x+10,y),(x+13,y+4),(x+10,y+7),(x,y+7)],iron)
        rect(x+3,y,7,3,steel)
        rect(x+2,y+4,8,2,sky)
    if name in ("smith","tender"):
        smith=name=="smith"
        for x in (8,15):
            rect(x,21,5,7,iron)
            rect(x,26,6,2,wood)
        rect(7,12,13,11,teal if smith else red)
        rect(10,14,9,9,wood if smith else iron)
        rect(8,5,12,9,wood)
        rect(13,7,8,6,light)
        rect(18,8,2,2,ink)
        if smith:
            rect(10,11,10,5,wood)
            rect(7,6,14,2,hot)
            line([(21,19),(25,6)],gold)
            rect(20,4,9,6,steel)
            rect(20,8,9,2,iron)
        else:
            rect(8,4,11,5,fire)
            line([(8,6),(4,10),(5,16)],gold,3)
            line([(23,8),(23,24)],steel,3)
            rect(20,6,7,4,fire)
            rect(21,6,5,2,hot)
        line([(11,17),(16,20),(22,16)],gold,3)
        rect(21,14,4,4,light)
    elif name=="ladle":
        line([(10,22),(26,4)],iron,4)
        line([(11,22),(27,4)],steel)
        oval(3,15,17,13,iron)
        oval(3,14,17,8,fire)
        oval(6,15,11,4,hot)
        rect(4,19,2,7,fire)
    elif name=="mould":
        poly([(3,15),(20,6),(28,12),(28,19),(11,27),(3,22)],iron)
        poly([(3,15),(20,6),(28,12),(11,21)],steel)
        line([(9,16),(20,10),(23,12),(12,18),(9,16)],ink,3)
        line([(11,16),(20,11)],fire)
    elif name=="tongs":
        line([(4,26),(22,9),(21,4)],iron,4)
        line([(10,28),(20,7),(26,8)],steel,3)
        oval(12,15,6,6,ink)
        oval(13,16,4,4,gold)
        rect(23,3,5,4,fire)
    elif name=="rollers":
        rect(3,11,26,12,ink)
        for x in range(4,28,5):
            rect(x,9,4,11,steel)
            rect(x,9,2,10,iron)
            rect(x,21,3,3,wood)
        rect(3,18,26,3,teal)
        block(9,4)
    elif name=="tank":
        rect(4,15,24,12,wood)
        for x in (6,12,18,24):
            rect(x,16,2,10,ink)
        rect(3,22,26,2,iron)
        rect(3,14,26,3,teal)
        rect(5,14,22,2,sky)
        for x in (9,16,21):
            rect(x,10-abs(16-x)//2,2,4,teal)
        rect(12,4,2,2,sky)
    elif name=="ingots":
        block(3,18)
        block(16,18)
        block(9,10)
        line([(14,11),(16,15),(16,17)],hot)
    elif name=="ore":
        poly([(4,19),(6,11),(13,5),(23,8),(28,19),(21,26),(7,25)],iron)
        poly([(4,19),(6,11),(13,5),(23,8),(18,15)],steel)
        line([(7,20),(15,16),(18,9)],gold,3)
        line([(12,23),(17,19),(24,20)],fire)
    elif name=="bellows":
        poly([(3,17),(17,5),(26,9),(27,19),(18,25)],wood)
        line([(5,16),(18,10),(24,13)],gold,3)
        line([(5,18),(18,21),(25,18)],red,3)
        rect(3,15,7,4,steel)
        rect(24,6,4,17,iron)
    elif name=="kiln":
        rect(9,4,14,10,iron)
        rect(6,10,20,17,steel)
        rect(4,25,24,3,iron)
        rect(10,15,12,11,ink)
        rect(12,14,8,4,ink)
        poly([(11,24),(12,18),(15,21),(18,16),(20,25)],fire)
        rect(14,22,4,3,hot)
        rect(8,6,16,2,gold)
    elif name=="stamp":
        rect(7,23,20,5,iron)
        rect(6,5,5,21,steel)
        rect(4,4,22,6,teal)
        rect(17,9,5,7,iron)
        rect(14,14,11,4,steel)
        rect(13,20,12,3,fire)
        rect(6,11,5,5,gold)
    elif name=="chain":
        for x,y in [(3,17),(9,11),(15,5)]:
            draw.ellipse((x,y,x+12,y+10),outline=iron,width=3)
            line([(x+2,y+4),(x+5,y+1)],steel)
        line([(9,21),(14,16)],gold)
        line([(15,15),(20,10)],gold)
    elif name=="vise":
        rect(6,23,15,4,iron)
        rect(10,15,8,11,teal)
        rect(4,9,20,10,steel)
        rect(5,6,5,5,iron)
        rect(18,6,6,5,iron)
        rect(11,6,6,6,fire)
        rect(18,15,10,3,ink)
        rect(25,11,2,12,wood)
    elif name=="blade":
        poly([(9,20),(22,5),(28,3),(26,10),(13,23)],steel)
        line([(11,21),(25,7)],iron)
        line([(5,27),(13,19)],wood,4)
        line([(6,15),(17,26)],gold,4)
        oval(3,24,5,5,teal)
    elif name=="check":
        rect(4,8,21,19,iron)
        rect(6,10,17,15,light)
        rect(10,5,10,6,wood)
        line([(9,18),(13,21),(21,13)],teal,3)
        oval(20,19,9,9,red)
        rect(23,21,3,5,gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["forgeshift."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["forge","smith","iron",name],
        theme=["medieval","workshop"], file=f"portable/forgeshift/{name}.png",
        preview=f"portable/forgeshift/{name}.png", version="0.1.0", style="pixel-art",
        source="source/forgeshift.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




splash=Image.new("RGBA",(256,32))
for frame in range(8):
    cell=Image.open(out/"tank.png").convert("RGBA")
    draw=ImageDraw.Draw(cell)
    draw.rectangle((0,0,31,13),fill=(0,0,0,0))
    z=[4,9,12,13,13,13,10,6][frame]
    rect(13,z,6,3,fire if frame<4 else steel)
    rect(14,z,4,1,hot if frame<4 else iron)
    if 1<frame<7:
        for s in (-1,1):
            x=15+s*(frame+1)
            y=[0,0,12,8,4,7,11,0][frame]
            rect(x,y,2,3,teal)
            rect(x,y,2,1,sky)
            rect(15+s*(frame+4),y+1,2,2,teal)
    assert cell.crop((0,16,32,32)).tobytes()==Image.open(out/"tank.png").convert("RGBA").crop((0,16,32,32)).tobytes()
    splash.paste(cell,(32*frame,0))
splash.save(out/"splash.png")
records["forgeshift.tank"]["animations"]={"quench":dict(file="portable/forgeshift/splash.png",region=[0,0,256,32],frames=8,fps=10,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"forgeshift.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Forge Shift Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"forgeshift-v0.1.0-contact-sheet.png")

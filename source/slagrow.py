"""Draw sixteen slagrow sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/slagrow")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["furnace","stack","gallery","channel","door","tracks","pot","ingots","mould","ladle","tongs","slag","wheel","bellows","keeper","fire"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    deep,soot,iron,steel,coal,copper,ember,blaze,bone,cool="#251e32","#413348","#5b5160","#94858a","#343043","#ab5433","#e03d21","#ff8128","#ffda80","#48827e"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def fire(x,y):
        poly([(x-6,y),(x-5,y-9),(x-2,y-6),(x+2,y-13),(x+6,y-4),(x+5,y)],ember)
        poly([(x-4,y),(x,y-8),(x+4,y)],gold)
        rect(x-1,y-3,3,3,light)
    def wall():
        rect(5,5,22,23,iron)
        for j in range(4):
            rect(5,8+j*5,22,1,coal)
            for i in range(2):rect(10+10*i+4*(j%2),5+j*5,1,4,coal)
    def bar(x,y,c):
        poly([(x,y+5),(x+2,y),(x+9,y),(x+12,y+5)],c)
        rect(x+2,y,8,2,bone)
        rect(x,y+5,13,2,copper)
    if name=="furnace":
        wall()
        oval(8,8,16,17,deep)
        rect(8,16,16,10,deep)
        fire(16,24)
        for y in (18,22):rect(8,y,16,1,copper)
        rect(4,4,24,4,copper)
    elif name=="stack":
        poly([(7,27),(12,15),(12,5),(20,5),(20,15),(25,27)],iron)
        rect(10,5,12,4,copper)
        rect(9,16,14,3,steel)
        for x in (11,15,19):rect(x,21,2,6,deep)
        rect(12,4,8,2,blaze)
    elif name=="gallery":
        for x in [5,23]:
            rect(x,6,4,22,iron)
            rect(x-2,22,8,6,copper)
            rect(x-1,10,6,3,steel)
        line([(7,17),(16,5),(25,17)],steel,3)
        rect(4,5,24,4,iron)
        rect(14,4,5,7,gold)
    elif name=="channel":
        poly([(3,27),(11,7),(21,7),(29,27)],iron)
        poly([(7,27),(13,8),(19,8),(25,27)],ember)
        poly([(11,27),(14,8),(17,8),(20,27)],gold)
        for x,y in [(16,23),(13,19),(16,12)]:rect(x,y,3,2,light)
    elif name=="door":
        wall()
        rect(8,7,16,21,coal)
        for x in [9,17]:rect(x,9,6,19,copper)
        for y in [12,21]:rect(7,y,18,3,iron)
        oval(12,14,9,9,gold)
        rect(15,16,3,5,deep)
    elif name=="tracks":
        for y in range(8,28,5):rect(4,y,24,3,copper)
        for x,z in [(11,6),(21,26)]:
            line([(x,5),(z,27)],iron,4)
            line([(x,5),(z,27)],steel,1)
    elif name=="pot":
        oval(4,10,24,16,iron)
        rect(4,10,24,5,steel)
        oval(5,6,22,9,copper)
        oval(8,8,16,6,blaze)
        rect(12,10,7,2,bone)
        rect(13,23,6,5,coal)
    elif name=="ingots":
        for x,y in [(3,21),(16,21),(10,14),(11,7)]:bar(x,y,gold if y<20 else blaze)
    elif name=="mould":
        rect(4,6,24,21,copper)
        rect(6,8,20,17,deep)
        rect(14,8,4,17,ember)
        for y in [10,16,22]:
            rect(8,y,16,2,blaze)
            for x in (8,21):rect(x,y-1,3,4,gold)
    elif name=="ladle":
        line([(11,19),(26,6)],steel,4)
        line([(22,9),(27,5)],copper,5)
        oval(4,14,16,13,iron)
        oval(4,13,16,9,steel)
        oval(6,15,12,5,ember)
        rect(8,16,7,2,bone)
    elif name=="tongs":
        for x,z in [(7,23),(25,9)]:
            line([(x,26),(z,10),(z,6),(16+(z-16)//2,5)],steel,3)
        oval(13,15,7,7,copper)
        rect(15,17,3,3,gold)
    elif name=="slag":
        for x,y in [(6,24),(13,22),(25,25),(19,19),(13,13)]:
            poly([(x-4,y),(x-1,y-5),(x+4,y-3),(x+3,y+3),(x-3,y+3)],iron)
            line([(x-2,y-2),(x+2,y),(x,y+2)],blaze)
    elif name=="wheel":
        oval(4,4,24,24,copper)
        oval(7,7,18,18,deep)
        for p,q in [((7,7),(24,24)),((7,24),(24,7)),((16,5),(16,26))]:line([p,q],steel)
        oval(12,12,9,9,gold)
        rect(15,15,3,3,iron)
    elif name=="bellows":
        poly([(8,14),(16,6),(24,15),(20,23),(10,23)],copper)
        for y in (14,18,22):rect(8,y,16,2,deep)
        rect(3,23,25,4,iron)
        line([(5,14),(27,6)],steel,4)
        rect(21,5,7,4,gold)
    elif name=="keeper":
        for x in [9,18]:rect(x,21,6,7,coal)
        rect(8,14,16,10,copper)
        oval(9,5,14,15,"#e48a54")
        rect(18,10,3,3,deep)
        poly([(10,12),(18,15),(24,13),(20,23),(14,20)],iron)
        oval(7,3,16,7,steel)
        rect(7,8,18,3,gold)
        rect(14,4,3,5,copper)
        line([(11,17),(15,20),(26,17)],cool,3)
        rect(24,12,3,15,iron)
        rect(21,10,8,6,steel)
    else:
        fire(16,21)
        for x in (7,14,21):oval(x-2,19,10,8,coal)
        for x,y in [(9,10),(14,5),(23,8)]:rect(x,y,2,3,blaze)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["slagrow."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["dwarven","casting","forge",name],
        theme=["fantasy","dungeon"], file=f"portable/slagrow/{name}.png",
        preview=f"portable/slagrow/{name}.png", version="0.1.0", style="pixel-art",
        source="source/slagrow.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"slagrow.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Slagrow   /   Furnace gallery     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"slagrow-v0.1.0-contact-sheet.png")

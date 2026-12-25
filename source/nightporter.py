"""Draw sixteen nightporter sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/nightporter")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["porter","valise","ticket","punch","whistle","handcart","cap","pillow","sleeper","cloche","teapot","menu","lantern","platform","timepiece","carriage"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,navy,brass,plank,sun,foam,lake,apple,cream,signal="#201c35","#36466c","#c97649","#823640","#ffc157","#aee7d5","#277970","#96bf61","#ffedb5","#d94442"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def wheel(x,y):
        oval(x-3,y-3,7,7,ink)
        oval(x-1,y-1,3,3,brass)
    def wave(f):
        for x in (7,14):
            rect(x,20,5,8,ink)
            rect(x,26,7,2,navy)
        rect(7,12,12,11,navy)
        rect(10,7,9,6,brass)
        rect(16,8,2,2,ink)
        rect(8,4,12,4,plank)
        rect(8,6,14,1,sun)
        rect(4,13,4,9,navy)
        rect(4,21,4,3,cream)
        for y in (14,17,20):
            rect(13,y,2,1,sun)
        x,y=[(24,22),(26,18),(26,13),(25,8),(22,5),(24,9),(27,14),(26,19)][f]
        line([(17,14),(x,y)],navy,4)
        oval(x-2,y-2,5,5,cream)
    if name=="porter":
        wave(0)
    elif name=="valise":
        rect(11,7,10,6,ink)
        rect(13,9,6,4,plank)
        rect(3,12,26,15,plank)
        rect(4,13,24,4,brass)
        for x in (8,21):
            rect(x,12,3,15,ink)
            rect(x,16,3,3,sun)
        rect(14,17,4,2,cream)
    elif name=="ticket":
        rect(3,8,26,15,sun)
        rect(5,10,22,11,cream)
        for y in range(8,23,3):
            rect(21,y,1,2,plank)
        oval(7,12,6,6,navy)
        rect(14,13,5,2,brass)
        rect(14,16,4,1,plank)
        oval(23,14,3,3,ink)
    elif name=="punch":
        line([(5,26),(16,14),(25,15)],ink,5)
        line([(19,26),(13,10),(24,7)],navy,5)
        oval(12,12,6,6,sun)
        rect(22,8,3,4,foam)
    elif name=="whistle":
        oval(4,12,15,15,brass)
        oval(6,13,11,10,sun)
        poly([(7,14),(25,5),(28,10),(17,21)],sun)
        line([(19,9),(21,12)],plank,3)
        oval(8,15,6,6,ink)
    elif name=="handcart":
        line([(4,6),(9,6),(9,22),(27,22)],navy,3)
        rect(11,13,15,8,brass)
        rect(12,7,10,6,plank)
        rect(16,7,2,14,sun)
        wheel(10,25)
        wheel(24,25)
    elif name=="cap":
        poly([(3,12),(10,7),(23,7),(29,12),(25,19),(7,19)],plank)
        rect(6,16,20,4,navy)
        rect(7,18,18,2,sun)
        poly([(8,20),(26,20),(24,23),(11,24)],ink)
        oval(13,11,6,5,sun)
    elif name=="pillow":
        poly([(3,8),(9,10),(23,10),(28,8),(26,16),(28,24),(22,22),(9,22),(3,24),(5,17)],lake)
        rect(6,11,20,10,foam)
        rect(8,11,16,8,cream)
        rect(6,14,3,3,cream)
    elif name=="sleeper":
        for y in (6,17):
            rect(4,y,24,7,navy)
            rect(6,y,7,4,cream)
            rect(13,y,13,5,lake)
            rect(4,y+5,24,2,brass)
        for x in (4,25):
            rect(x,4,3,24,plank)
        for y in range(13,27,4):
            rect(18,y,6,2,sun)
    elif name=="cloche":
        oval(13,6,6,6,sun)
        oval(5,10,22,22,navy)
        draw.rectangle((0,21,31,31),fill=(0,0,0,0))
        rect(3,21,26,3,sun)
        line([(9,18),(11,14),(15,13)],foam)
    elif name=="teapot":
        oval(16,11,13,11,sun)
        oval(19,13,8,7,ink)
        poly([(12,22),(4,11),(8,11),(15,17)],foam)
        oval(9,10,15,16,cream)
        rect(10,11,13,3,lake)
        rect(14,8,5,3,sun)
    elif name=="menu":
        poly([(5,6),(14,9),(16,10),(18,9),(27,6),(27,24),(16,27),(5,24)],plank)
        for x in (7,17):
            rect(x,9,8,14,cream)
            rect(x+1,11,5,2,brass)
            for y in range(15,22,3):
                rect(x+1,y,6,1,navy)
    elif name=="lantern":
        line([(11,10),(11,5),(21,5),(21,10)],ink)
        rect(8,9,16,18,navy)
        oval(10,12,12,12,signal)
        oval(12,13,6,6,sun)
        rect(7,25,18,3,ink)
    elif name=="platform":
        rect(14,8,4,20,plank)
        rect(5,5,22,15,brass)
        rect(6,6,20,13,lake)
        line([(12,10),(16,8),(16,17)],cream,2)
        rect(12,16,9,2,cream)
    elif name=="timepiece":
        oval(12,3,8,7,brass)
        oval(5,7,22,22,plank)
        oval(7,9,18,18,cream)
        line([(16,11),(16,18),(21,21)],ink)
    elif name=="carriage":
        rect(3,9,26,13,lake)
        rect(4,7,24,3,navy)
        for x in (5,11,17,23):
            rect(x,12,4,5,cream)
        rect(3,19,26,2,sun)
        wheel(8,24)
        wheel(23,24)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["nightporter."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["train","porter","travel",name],
        theme=["railway","travel"], file=f"portable/nightporter/{name}.png",
        preview=f"portable/nightporter/{name}.png", version="0.1.0", style="pixel-art",
        source="source/nightporter.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




salute=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    wave(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    assert cell.crop((7,5,14,25)).tobytes()==Image.open(out/"porter.png").crop((7,5,14,25)).tobytes()
    unique.add(cell.tobytes())
    salute.paste(cell,(32*frame,0))
assert len(unique)==8
salute.save(out/"salute.png")
records["nightporter.porter"]["animations"]={"wave":dict(file="portable/nightporter/salute.png",region=[0,0,256,32],frames=8,fps=4,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"nightporter.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Night Train Porter Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"nightporter-v0.1.0-contact-sheet.png")

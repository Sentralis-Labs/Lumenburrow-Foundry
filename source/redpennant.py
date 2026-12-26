"""Draw sixteen redpennant sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/redpennant")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["flag","mast","hut","linebuoy","marker","jewel","chart","berth","globe","locker","scope","sextant","chair","coin","hook","anchor"]):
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
    deep,iron,spray="#24203a","#727187","#5ce2d5"
    def wave(f):
        rect(5,5,3,23,wood)
        oval(4,3,5,5,sun)
        for i in range(10):
            y=7+[0,1,2,1,0,-1,-2,-1][(i-f)%8]
            rect(8+i*2,y,2,12-i,red if i%4 else berry)
            if 1<=i<=4: rect(8+i*2,y+3,2,3,sun)
    if name=="flag": wave(0)
    elif name=="mast":
        rect(14,4,4,24,wood)
        rect(7,12,18,7,soil)
        for x in (8,13,18,23): rect(x,8,2,6,wood)
        rect(6,7,20,2,sun)
        rect(18,4,9,4,red)
    elif name=="hut":
        rect(6,12,20,15,wood)
        rect(12,16,9,11,deep)
        for i in range(3): rect(4+i*3,12-i*3,24-i*6,3,soil if i%2 else berry)
    elif name=="linebuoy":
        line([(6,11),(16,21),(26,11)],sun,3)
        for x in (4,23): rect(x,6,5,20,wood)
        oval(11,15,10,11,red)
        rect(11,19,10,3,cream)
    elif name=="marker":
        for s in (-1,1): line([(6,21+5*s),(26,21-5*s)],red,4)
        oval(8,4,16,14,iron)
        rect(11,14,10,6,iron)
        for x in (10,18): rect(x,9,4,5,deep)
    elif name=="jewel":
        poly([(4,13),(10,6),(22,6),(28,13),(16,26)],teal)
        poly([(11,12),(16,6),(21,12),(16,24)],spray)
        rect(7,12,18,2,cream)
    elif name=="chart":
        rect(4,6,24,20,wood)
        rect(6,7,20,18,cream)
        oval(8,9,9,7,moss)
        for s in (-1,1): line([(15,18+4*s),(24,18-4*s)],berry,3)
    elif name=="berth":
        rect(4,8,24,18,wood)
        rect(6,6,6,13,iron)
        rect(12,8,14,11,teal)
        rect(21,8,2,11,sun)
        for x in (9,20): rect(x,21,4,2,soil)
    elif name=="globe":
        rect(14,17,4,10,wood)
        rect(9,25,14,3,sun)
        oval(6,4,20,19,teal)
        oval(9,6,9,7,sun)
        rect(17,13,6,6,sage)
        line([(6,6),(26,22)],cream)
    elif name=="locker":
        rect(6,5,20,22,wood)
        for y in (8,21): rect(5,y,22,3,deep)
        rect(15,5,2,21,soil)
        rect(12,13,8,6,sun)
    elif name=="scope":
        line([(5,25),(25,7)],wood,7)
        line([(10,24),(4,17)],sun,3)
        oval(17,4,11,11,sun)
        oval(19,6,7,7,spray)
    elif name=="sextant":
        line([(5,23),(16,6),(26,23),(16,27),(5,23)],wood,3)
        line([(6,12),(26,12)],deep,4)
        line([(16,7),(18,25)],sun,2)
    elif name=="chair":
        rect(9,4,14,16,red)
        for x in (6,22): rect(x,14,4,13,wood)
        rect(7,18,18,5,berry)
        oval(13,7,6,6,sun)
    elif name=="coin":
        oval(4,4,24,24,wood)
        oval(6,6,20,20,sun)
        poly([(16,8),(22,16),(16,24),(10,16)],berry)
    elif name=="hook":
        line([(9,8),(12,5),(18,5),(24,11),(24,18),(16,23),(9,19)],iron,4)
        rect(6,14,8,8,wood)
        rect(4,21,12,5,deep)
    else:
        rect(14,7,4,18,iron)
        rect(8,11,16,3,deep)
        oval(12,4,8,7,iron)
        line([(5,17),(8,23),(16,27),(24,23),(27,17)],deep,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["redpennant."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["pirate","island","coast",name],
        theme=["pirate","island"], file=f"portable/redpennant/{name}.png",
        preview=f"portable/redpennant/{name}.png", version="0.1.0", style="pixel-art",
        source="source/redpennant.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flutter=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    wave(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'flag.png').tobytes()
    unique.add(cell.tobytes())
    flutter.paste(cell,(32*frame,0))
assert len(unique)==8
flutter.save(out/"flutter.png")
records["redpennant.flag"]["animations"]={"wave":dict(file="portable/redpennant/flutter.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"redpennant.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Pirate Island Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"redpennant-v0.1.0-contact-sheet.png")

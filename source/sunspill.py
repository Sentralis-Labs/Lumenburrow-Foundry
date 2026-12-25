"""Draw sixteen sunspill sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/sunspill")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["spout","span","bend","fork","pier","steps","tank","screen","winch","cascade","leak","clay","trowel","silt","keeper","jug"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,navy,brass,plank,sun,foam,lake,water,cream,signal="#251e30","#304358","#bc6c38","#853e29","#e8ac53","#93e3d0","#196782","#348eb2","#ffdd96","#ad4534"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def flow(f):
        rect(10,6,12,20,plank)
        rect(12,7,8,17,brass)
        rect(8,4,16,4,sun)
        rect(8,4,16,1,cream)
        rect(10,10,12,6,navy)
        rect(12,11,8,4,lake)
        rect(5,23,22,5,brass)
        rect(6,23,20,3,water)
        rect(13,13,6,12,water)
        for i in range(3):
            y=14+(2*f+i*5)%10
            rect(13+i*2,y,2,2,foam)
        rect(9-f%3,21-f%2,2,2,foam)
        rect(21+f%2,22-(f+1)%3,2,2,foam)
        rect(11+f%2,24,9,1,foam)
    if name=="spout":
        flow(0)
    elif name=="span":
        for x in (4,22):
            rect(x,10,6,18,brass)
            rect(x,22,6,3,plank)
        for i in range(3):
            rect(4,9+i*2,24,2,sun)
            if i>0: rect(12-i,9+i*2,8+i*2,2,brass)
        draw.rectangle((12,11,19,14),fill=(0,0,0,0))
        rect(3,6,26,4,cream)
        rect(4,5,24,2,water)
        rect(14,7,4,4,plank)
    elif name=="bend":
        rect(5,6,21,12,brass)
        rect(14,6,12,21,brass)
        rect(5,8,19,8,water)
        rect(16,9,8,18,water)
        rect(5,9,17,2,foam)
        rect(21,10,2,17,foam)
    elif name=="fork":
        rect(3,7,26,12,sun)
        rect(10,15,12,12,sun)
        rect(3,9,26,8,lake)
        rect(12,14,8,13,lake)
        rect(3,10,26,2,foam)
        rect(13,15,2,11,water)
    elif name=="pier":
        rect(10,6,12,20,brass)
        for y in (4,23):
            rect(7,y,18,5,plank)
            rect(6,y,20,2,sun)
        rect(12,11,8,9,plank)
        poly([(16,12),(19,16),(16,19),(13,16)],lake)
    elif name=="steps":
        for j in range(5):
            x=3+j*5
            rect(x,23-j*4,5,5+j*4,brass)
            rect(x,22-j*4,5,3,plank)
    elif name=="tank":
        rect(3,7,26,18,plank)
        for i,c in enumerate((navy,lake,water)):
            rect(5+i*8,9,6,11,c)
            rect(6+i*8,10,4,2,foam)
            rect(6+i*8,21,4,2,brass)
    elif name=="screen":
        for x in range(6,27,4):
            rect(x,8,2,16,lake)
        for x in (4,24):
            rect(x,5,4,23,plank)
        for y in (7,20):
            rect(4,y,24,3,brass)
    elif name=="winch":
        for x in (5,21):
            rect(x,8,3,20,brass)
            rect(x-2,26,7,2,plank)
        rect(3,11,26,3,navy)
        rect(9,7,11,11,sun)
        for x in (10,14,18):
            rect(x,7,2,11,cream)
        rect(27,12,2,8,brass)
        rect(14,17,2,7,cream)
        rect(13,23,4,3,water)
    elif name=="cascade":
        for j in range(4):
            rect(4+3*j,22-5*j,24-6*j,5,plank)
            rect(4+3*j,21-5*j,24-6*j,2,brass)
        rect(14,5,4,20,water)
        for y in (7,12,17,22):
            rect(13,y,6,2,foam)
    elif name=="leak":
        rect(4,5,24,9,brass)
        line([(15,5),(13,9),(18,11),(16,14)],ink,2)
        poly([(16,16),(11,23),(13,27),(19,27),(21,23)],lake)
        rect(14,21,2,3,foam)
    elif name=="clay":
        for x,y in ((3,17),(16,17),(9,8)):
            rect(x,y,12,9,plank)
            rect(x,y,12,6,brass)
            rect(x,y,12,2,sun)
    elif name=="trowel":
        line([(7,26),(18,14)],plank,5)
        poly([(10,12),(27,4),(23,21),(16,19)],navy)
        line([(14,14),(24,7)],water)
    elif name=="silt":
        for x,y in ((4,18),(9,12),(15,8),(16,16),(22,19)):
            rect(x,y,7,7,plank)
            rect(x,y,6,3,brass)
        rect(6,25,20,2,navy)
    elif name=="keeper":
        rect(9,19,5,9,navy)
        rect(17,19,5,9,navy)
        rect(8,12,15,10,lake)
        rect(11,6,11,8,brass)
        rect(19,8,2,2,ink)
        rect(7,5,18,3,plank)
        rect(10,3,11,3,brass)
        rect(22,16,6,4,brass)
        rect(26,6,2,22,plank)
        rect(4,14,5,7,brass)
    elif name=="jug":
        oval(16,10,12,11,plank)
        draw.rectangle((20,13,24,17),fill=(0,0,0,0))
        oval(6,11,16,17,brass)
        rect(10,6,8,8,brass)
        rect(8,5,12,3,plank)
        rect(6,17,16,4,lake)
        rect(11,17,6,2,foam)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["sunspill."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["aqueduct","water","sandstone",name],
        theme=["desert","water"], file=f"portable/sunspill/{name}.png",
        preview=f"portable/sunspill/{name}.png", version="0.1.0", style="pixel-art",
        source="source/sunspill.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




spill=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    flow(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    assert cell.crop((7,4,25,14)).tobytes()==Image.open(out/"spout.png").crop((7,4,25,14)).tobytes()
    unique.add(cell.tobytes())
    spill.paste(cell,(32*frame,0))
assert len(unique)==8
spill.save(out/"spill.png")
records["sunspill.spout"]["animations"]={"flow":dict(file="portable/sunspill/spill.png",region=[0,0,256,32],frames=8,fps=4,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"sunspill.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Aqueduct Service Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"sunspill-v0.1.0-contact-sheet.png")

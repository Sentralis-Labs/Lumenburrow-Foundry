"""Draw sixteen hillwind sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/hillwind")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["windsock","diamond","manta","boxkite","swallow","sunwheel","crest","spool","bamboo","paste","tassel","ribbon","runner","pavilion","bunting","rosette"]):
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
    def breeze(f):
        rect(6,4,2,24,plank)
        rect(4,26,6,2,ink)
        rect(5,3,4,3,sun)
        y=[11,9,7,6,8,12,14,13][f]
        line([(7,9),(12,6),(12,14),(7,9)],navy,1)
        for i in range(5):
            a=10+round((y-10)*i/5)
            b=10+round((y-10)*(i+1)/5)
            h=5-i//2
            poly([(12+3*i,a-h),(15+3*i,b-h),(15+3*i,b+h),(12+3*i,a+h)],signal if i%2==0 else cream)
        rect(11,5,2,11,plank)
    if name=="windsock":
        breeze(0)
    elif name=="diamond":
        line([(16,18),(13,23),(18,28)],sun)
        for x,c,d in ((4,lake,signal),(28,navy,sun)):
            poly([(16,3),(x,11),(16,11)],d)
            poly([(16,11),(x,11),(16,22)],c)
        rect(15,4,2,18,cream)
    elif name=="manta":
        for x,s in ((3,-1),(28,1)):
            poly([(16,6),(x,24),(16,19)],lake)
            line([(16,7),(x,24)],sun)
            poly([(16,19),(16+s*6,20),(16+s*9,25)],foam)
        rect(15,7,2,14,navy)
    elif name=="boxkite":
        for x in (7,22):
            rect(x,4,2,24,brass)
        for y in (5,19):
            rect(7,y,17,8,plank)
            rect(8,y,10,8,signal)
            rect(7,y+2,17,2,sun)
        line([(14,8),(10,16),(14,24)],cream,1)
    elif name=="swallow":
        for s in (-1,1):
            poly([(16,11),(16+13*s,6),(16,18),(16+7*s,26)],plank)
            line([(16,14),(16+12*s,6)],signal)
            line([(16,14),(16+7*s,26)],navy)
        rect(15,8,3,12,brass)
    elif name=="sunwheel":
        rim=[(16,4),(25,7),(28,16),(25,25),(16,28),(7,25),(4,16),(7,7)]
        for i,p in enumerate(rim):
            poly([p,(16,16),rim[i-1]],signal if i%2 else brass)
        oval(12,12,9,9,sun)
    elif name=="crest":
        poly([(16,3),(25,9),(25,22),(16,28),(6,22),(6,9)],lake)
        for y in (9,21):
            rect(6,y,20,2,navy)
        poly([(16,11),(24,16),(16,20),(8,16)],sun)
    elif name=="spool":
        rect(9,9,14,14,plank)
        for j in range(5):
            rect(10,10+j*2,12,1,brass)
        for y in (6,22):
            rect(6,y,20,4,navy)
        line([(20,18),(27,18),(27,23)],plank,1)
    elif name=="bamboo":
        for x in (6,13,19):
            line([(x,27),(x+5,5)],apple,5)
            for y in (9,17,25):
                rect(x+4-y//6,y,6,2,sun)
        rect(5,19,20,3,signal)
    elif name=="paste":
        line([(17,18),(26,5)],brass,3)
        line([(23,9),(27,4)],cream,4)
        rect(5,15,17,12,lake)
        rect(4,14,19,4,foam)
        rect(9,21,9,3,sun)
    elif name=="tassel":
        line([(16,3),(16,12)],plank)
        oval(12,8,9,9,signal)
        poly([(16,12),(8,27),(24,27)],plank)
        for x in (10,16,22):
            line([(16,15),(x,26)],signal)
        rect(12,15,9,3,brass)
    elif name=="ribbon":
        line([(7,5),(23,11),(8,20),(23,27)],navy)
        for x,y in ((8,6),(22,11),(9,20),(23,26)):
            poly([(x-4,y-3),(x+4,y+3),(x+4,y-3),(x-4,y+3)],signal)
            rect(x-1,y-1,3,3,brass)
    elif name=="runner":
        line([(15,18),(9,25),(4,24)],ink,4)
        line([(14,17),(20,21),(20,27)],navy,4)
        line([(13,19),(18,11)],lake,7)
        line([(14,14),(6,11),(4,7)],sun,3)
        line([(17,14),(23,16),(27,13)],sun,3)
        rect(17,4,8,8,brass)
        rect(15,4,10,3,signal)
        rect(23,8,2,2,ink)
    elif name=="pavilion":
        for x in (6,24):
            rect(x,14,3,14,plank)
        poly([(3,15),(16,4),(29,15)],signal)
        poly([(10,15),(16,4),(22,15)],sun)
        rect(3,15,27,3,plank)
        rect(5,23,23,4,brass)
    elif name=="bunting":
        line([(3,8),(16,11),(28,7)],navy)
        for i,x in enumerate((4,12,20)):
            y=(9,12,10)[i]
            poly([(x,y),(x+7,y),(x+3,y+11)],(plank,lake,signal)[i])
    elif name=="rosette":
        for x in (10,17):
            rect(x,15,5,13,plank)
        oval(6,4,20,18,signal)
        oval(9,7,14,12,brass)
        oval(12,9,8,8,sun)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["hillwind."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["kite","festival","hillside",name],
        theme=["festival","wind"], file=f"portable/hillwind/{name}.png",
        preview=f"portable/hillwind/{name}.png", version="0.1.0", style="pixel-art",
        source="source/hillwind.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flutter=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    breeze(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    assert cell.crop((4,4,10,28)).tobytes()==Image.open(out/"windsock.png").crop((4,4,10,28)).tobytes()
    unique.add(cell.tobytes())
    flutter.paste(cell,(32*frame,0))
assert len(unique)==8
flutter.save(out/"flutter.png")
records["hillwind.windsock"]["animations"]={"breeze":dict(file="portable/hillwind/flutter.png",region=[0,0,256,32],frames=8,fps=4,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"hillwind.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Kite Festival Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"hillwind-v0.1.0-contact-sheet.png")

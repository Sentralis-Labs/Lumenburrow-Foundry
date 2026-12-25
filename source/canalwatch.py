"""Draw sixteen canalwatch sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/canalwatch")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["gauge","keeper","windlass","bollard","sluice","pennant","oilskin","ring","ledger","chain","skiff","fender","beacon","boots","rake","mooring"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,navy,brass,plank,sun,foam,lake,apple,cream,signal="#211f35","#314b60","#bb6646","#81434a","#ffb941","#94eee5","#228692","#86ae54","#fff0ba","#d34542"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def beam(x,y,w,h):
        rect(x,y,w,h,plank)
        rect(x,y,w,1,brass)
    def level(f):
        h=[5,8,12,16,19,15,11,7][f]
        rect(4,27-h,24,h,lake)
        rect(4,27-h,24,2,foam)
        rect(12,3,8,25,plank)
        rect(13,4,6,22,cream)
        for i in range(7):
            rect(13,5+i*3,3+i%2*2,1,navy)
        rect(19,26-h,6,3,signal)
        rect(22,25-h,3,1,sun)
        rect(9,3,14,2,brass)
    if name=="gauge":
        level(0)
    elif name=="keeper":
        for x in (9,17):
            rect(x,19,5,9,navy)
            rect(x,25,7,3,ink)
        rect(9,11,13,11,sun)
        rect(13,5,9,8,brass)
        rect(11,4,10,3,navy)
        rect(10,6,15,2,ink)
        rect(19,8,2,2,ink)
        rect(10,12,12,2,signal)
        rect(15,14,2,8,plank)
        line([(10,16),(7,22)],sun,4)
        line([(21,16),(25,14)],sun,4)
        line([(25,9),(25,27)],plank)
        rect(23,8,5,3,navy)
    elif name=="windlass":
        line([(6,25),(6,18),(24,18),(24,6)],navy,4)
        rect(4,21,6,6,brass)
        rect(5,22,4,3,ink)
        rect(21,4,6,10,sun)
    elif name=="bollard":
        oval(5,20,22,8,ink)
        rect(10,9,12,15,navy)
        oval(6,6,20,9,navy)
        oval(6,4,20,9,brass)
        rect(8,15,16,4,cream)
        rect(10,16,11,1,sun)
    elif name=="sluice":
        for x in (5,24): beam(x,8,4,20)
        for y in (10,15,20): beam(7,y,18,5)
        rect(15,3,3,19,navy)
        rect(10,4,13,2,ink)
        for x in (9,20): rect(x,21,4,6,foam)
    elif name=="pennant":
        beam(7,5,3,23)
        poly([(10,6),(26,7),(20,13),(26,17),(10,16)],signal)
        rect(13,6,4,10,cream)
        rect(6,4,5,3,sun)
    elif name=="oilskin":
        oval(9,3,13,12,brass)
        oval(12,6,8,8,navy)
        poly([(9,10),(22,10),(28,23),(24,25),(21,19),(22,27),(9,27),(10,19),(7,25),(3,22)],sun)
        rect(14,11,3,15,brass)
        rect(18,18,4,4,plank)
    elif name=="ring":
        oval(4,4,24,24,signal)
        for x,y,w,h in [(13,4,6,24),(4,13,24,6)]: rect(x,y,w,h,cream)
        draw.ellipse((10,10,21,21),fill=(0,0,0,0))
    elif name=="ledger":
        beam(6,4,20,23)
        rect(9,6,15,19,cream)
        rect(9,6,2,19,sun)
        for i in range(4): rect(13,9+i*4,8-i,1,navy)
        rect(18,19,3,9,signal)
    elif name=="chain":
        for i in range(3):
            x,y=4+6*i,15-6*i
            draw.ellipse((x,y,x+10,y+12),outline=navy,width=3)
            rect(x+4,y,5,2,foam)
    elif name=="skiff":
        poly([(3,15),(26,15),(23,23),(9,23)],plank)
        rect(3,14,24,3,brass)
        line([(8,6),(23,24)],sun,2)
        line([(20,22),(26,26)],brass,4)
        rect(5,24,12,2,lake)
    elif name=="fender":
        line([(15,9),(17,3),(22,4)],plank,3)
        oval(8,7,15,21,brass)
        for i in range(3):
            y=10+i*5
            line([(9,y),(15,y+4),(22,y)],sun)
    elif name=="beacon":
        rect(14,10,4,16,navy)
        rect(10,23,12,5,ink)
        rect(9,6,14,12,plank)
        rect(11,7,10,10,signal)
        rect(13,8,4,4,cream)
        rect(7,4,18,3,navy)
    elif name=="boots":
        for x,y in [(5,5),(16,9)]:
            rect(x,y,8,27-y,navy)
            rect(x,y,8,4,lake)
            rect(x,21,11,6,navy)
            rect(x,25,11,2,brass)
    elif name=="rake":
        line([(6,25),(22,9)],brass,3)
        line([(16,5),(26,15)],navy,3)
        for i in range(4):
            x,y=16+i*3,5+i*3
            line([(x,y),(x-4,y+4)],lake)
    elif name=="mooring":
        beam(5,19,22,6)
        for x in (7,22): beam(x,10,4,18)
        line([(9,13),(16,17),(24,13)],sun)
        rect(4,25,24,2,lake)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["canalwatch."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["canal","watch","water",name],
        theme=["rural","waterway"], file=f"portable/canalwatch/{name}.png",
        preview=f"portable/canalwatch/{name}.png", version="0.1.0", style="pixel-art",
        source="source/canalwatch.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




tide=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    level(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    assert cell.crop((12,4,19,26)).tobytes()==Image.open(out/"gauge.png").crop((12,4,19,26)).tobytes()
    unique.add(cell.tobytes())
    tide.paste(cell,(32*frame,0))
assert len(unique)==8
tide.save(out/"tide.png")
records["canalwatch.gauge"]["animations"]={"rise":dict(file="portable/canalwatch/tide.png",region=[0,0,256,32],frames=8,fps=4,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"canalwatch.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Canal Watch Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"canalwatch-v0.1.0-contact-sheet.png")

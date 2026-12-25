"""Draw sixteen budcare sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/budcare")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["graft","shears","knife","raffia","seal","wax","tape","scions","labels","stool","budding","roots","dibber","apron","guard","crate"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    leaf,moss,lime,cream,rose,brown,dirt="#235247","#469657","#b5d655","#fff2bd","#df5966","#673838","#ae5937"
    def line(points,c,w=2):
        draw.line(points,c,width=w)
    def blade(x,y,s):
        poly([(x,y),(x+s*2,y-5),(x+s*8,y-7),(x+s*7,y-2),(x+s*4,y)],moss)
        line([(x,y),(x+s*5,y-4)],lime,1)
    def graft(f):
        oval(5,23,22,5,brown)
        rect(9,23,14,2,dirt)
        poly([(11,24),(13,19),(13,14),(16,16),(19,14),(19,21),(22,24)],brown)
        rect(14,17,2,7,wood)
        line([(13,14),(16,16),(19,14)],gold)
        y=[10,12,14,14,14,14,14,14][f]
        poly([(14,y-6),(18,y-6),(18,y),(16,y+2),(14,y)],leaf)
        rect(15,y-6,2,6,moss)
        blade(16,y-1,1)
        if f in (5,6,7):
            blade(15,y-2,-1)
        else:
            rect(12,y-4,3,3,lime)
        if f in (3,4,5,6,7):
            for j in range([0,0,0,1,2,3,3,3][f]):
                line([(11,17-j*2),(20,15-j*2)],cream if j%2==0 else gold)
            if f>=6:
                rect(20,13,4,3,rose)
                rect(22,16,2,4,red)
        if f==7:
            oval(9,5,5,5,rose)
            rect(10,6,2,2,cream)
        if f<=1:
            line([(4,19-f*2),(9,15-f*2)],brown,4)
            poly([(8,15-f*2),(12,11-f*2),(14,11-f*2),(10,16-f*2)],sky)
    if name=="graft":
        graft(2)
    elif name=="shears":
        for s in (-1,1):
            x=16+s*7
            line([(x,24),(16,15),(x,6)],brown,3)
            oval(x-4,19,8,9,rose)
            draw.ellipse((x-2,21,x+1,25),fill=(0,0,0,0))
            poly([(15,15),(x,5),(x,10),(17,16)],sky)
        rect(14,14,4,4,gold)
    elif name=="knife":
        line([(6,25),(15,16)],brown,6)
        line([(6,24),(15,15)],wood,2)
        poly([(13,15),(24,4),(27,4),(25,12),(18,19)],teal)
        line([(18,18),(25,11),(27,5)],sky)
        line([(11,13),(19,21)],gold,3)
        rect(7,21,2,2,cream)
    elif name=="raffia":
        for i in range(5):
            oval(5,17-i*3,19,10,brown)
            oval(5,16-i*3,18,9,gold)
        oval(10,6,8,5,brown)
        line([(19,19),(23,22),(26,19),(28,23)],wood)
        rect(9,12,2,10,cream)
    elif name=="seal":
        oval(4,21,24,7,red)
        oval(8,20,15,5,rose)
        oval(11,4,10,10,brown)
        rect(13,10,6,8,dirt)
        rect(8,16,16,5,gold)
        rect(10,17,4,2,cream)
        rect(13,6,3,3,wood)
    elif name=="wax":
        for i in range(3):
            x,y=4+i*5,18-i*6
            poly([(x,y),(x+4,y-3),(x+14,y-3),(x+14,y+4),(x+10,y+8),(x,y+8)],wood)
            rect(x,y,11,7,gold)
            rect(x,y,10,2,cream)
            rect(x+4,y+3,3,3,dirt)
    elif name=="tape":
        oval(5,5,20,20,teal)
        oval(5,5,17,19,sky)
        oval(9,10,9,10,brown)
        draw.ellipse((10,12,15,18),fill=(0,0,0,0))
        rect(12,22,16,4,teal)
        rect(21,22,7,2,sky)
    elif name=="scions":
        for i in range(4):
            x=6+i*4
            line([(x,26),(x+4,6+i%3)],brown,3)
            rect(x+3,5+i%3,3,2,cream)
            line([(x+2,14),(x+6,10)],moss)
        for y in (15,21): rect(6,y,16,3,rose)
    elif name=="labels":
        for x,y,c in [(6,6,teal),(15,13,rose)]:
            rect(x+3,y,3,28-y,brown)
            rect(x-2,y,13,9,c)
            rect(x,y+2,8,2,cream)
            rect(x,y+5,4,1,cream)
    elif name=="stool":
        for x in (8,20):
            rect(x,15,4,13,brown)
        rect(8,20,15,3,wood)
        oval(4,8,24,10,brown)
        oval(4,6,24,10,dirt)
        rect(7,8,16,3,gold)
    elif name=="budding":
        line([(8,26),(14,19),(16,7)],brown,5)
        line([(16,18),(24,10)],wood,3)
        line([(14,20),(9,16)],brown,3)
        for x,y in [(15,6),(24,10),(9,16)]:
            oval(x-3,y-3,6,7,rose)
            rect(x-2,y-2,3,3,cream)
            rect(x-3,y+2,5,2,leaf)
    elif name=="roots":
        for i in range(5):
            x=5+i*5
            line([(16,16),(x,21),(x-1,26)],wood)
            rect(x,23,3,1,gold)
        line([(16,18),(16,8)],brown,4)
        blade(16,11,-1)
        blade(16,14,1)
    elif name=="dibber":
        poly([(13,8),(19,8),(19,20),(16,28),(13,20)],wood)
        rect(14,11,2,10,gold)
        rect(7,5,18,6,brown)
        rect(8,5,16,2,dirt)
        rect(13,17,6,3,teal)
    elif name=="apron":
        line([(11,11),(13,4),(19,4),(21,11)],brown)
        poly([(10,9),(22,9),(24,16),(28,26),(4,26),(8,16)],teal)
        rect(6,16,20,3,sky)
        rect(11,18,10,6,leaf)
        rect(13,19,3,2,gold)
    elif name=="guard":
        for i in range(5):
            x=7+4*i
            rect(x,8,2,19,moss)
        for y in (7,13,19,25): rect(6,y,20,2,leaf)
        oval(6,4,20,6,lime)
        oval(9,5,14,4,leaf)
    elif name=="crate":
        for x in (9,15,21):
            blade(x,13,1)
            rect(x,11,2,7,brown)
        rect(4,15,24,12,dirt)
        for y in (16,21): rect(4,y,24,3,gold)
        for x in (5,24): rect(x,14,3,14,brown)
        rect(12,17,8,6,cream)
        rect(14,19,4,2,moss)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["budcare."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["orchard","tree","grafting",name],
        theme=["rural","spring"], file=f"portable/budcare/{name}.png",
        preview=f"portable/budcare/{name}.png", version="0.1.0", style="pixel-art",
        source="source/budcare.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




splice=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    graft(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    assert cell.crop((0,25,20,32)).tobytes()==Image.open(out/"graft.png").crop((0,25,20,32)).tobytes()
    if 2<=frame<=7:
        for y in range(10,22):
            assert cell.getpixel((16,y))[3]==255,(frame,y)
    unique.add(cell.tobytes())
    splice.paste(cell,(32*frame,0))
assert len(unique)==8
splice.save(out/"splice.png")
records["budcare.graft"]["animations"]={"join":dict(file="portable/budcare/splice.png",region=[0,0,256,32],frames=8,fps=10,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"budcare.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Orchard Grafting Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"budcare-v0.1.0-contact-sheet.png")

"""Draw sixteen runespark sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/runespark")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["eye","arrow","trident","key","dial","press","lexicon","shelf","drawer","lantern","tray","gate","seal","scroll","chisel","chest"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,night,stone,cloud,jade,teal,cream,gold,red,rose="#191932","#302848","#584876","#9987ab","#8de7c1","#32747b","#fff0b3","#e9b45c","#b84c42","#f28867"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def glyph(i,x,y,w,c):
        signs=["01110 10001 10101 10001 01110","00100 01110 10101 00100 00100","10101 10101 11111 00100 00100"]
        for j,row in enumerate(signs[i].split()):
            for k,bit in enumerate(row):
                if bit=="1": rect(x+k*w,y+j*w,w,w,c)
    def awaken(f):
        rect(4,4,24,24,ink)
        rect(6,6,20,20,teal)
        rect(7,7,18,18,night)
        glyph(0,8,8,3,[jade,cream,gold,cream][f%4])
        x,y=[(5,5),(14,5),(25,5),(25,14),(25,25),(14,25),(5,25),(5,14)][f]
        rect(x-1,y-1,4,4,gold)
        rect(x,y,2,2,cream)
    if name=="eye":
        awaken(0)
    elif name=="arrow":
        draw.polygon([(16,2),(28,12),(28,24),(16,29),(3,24),(3,12)],fill=ink)
        rect(7,8,18,17,stone)
        glyph(1,8,9,3,gold)
    elif name=="trident":
        rect(5,4,22,18,ink)
        draw.polygon([(5,21),(27,21),(16,29)],fill=ink)
        rect(6,5,20,3,red)
        glyph(2,8,9,3,rose)
    elif name=="key":
        rect(14,15,4,13,gold)
        rect(18,24,6,4,gold)
        rect(18,19,4,3,gold)
        rect(8,3,16,14,ink)
        glyph(1,11,5,2,cream)
    elif name=="dial":
        rect(4,7,19,18,stone)
        rect(6,9,15,14,ink)
        glyph(2,9,11,2,rose)
        rect(22,14,6,3,gold)
        rect(26,8,3,7,gold)
        rect(12,4,4,3,red)
    elif name=="press":
        for x in (5,23): rect(x,9,4,18,stone)
        rect(4,24,24,4,ink)
        rect(3,8,26,4,teal)
        rect(14,4,4,14,gold)
        rect(9,16,14,4,rose)
        rect(8,4,16,3,jade)
    elif name=="lexicon":
        rect(3,6,26,20,ink)
        for x in (4,17):
            rect(x,7,11,16,cream)
            for j in range(3): rect(x+2,10+4*j,7-j,2,stone)
        rect(14,7,3,21,red)
    elif name=="shelf":
        rect(3,4,26,24,night)
        for i in range(2):
            for j in range(4):
                x,y=5+6*j,6+i*11
                rect(x,y,4,8,[stone,teal,red,cloud][(i+j)%4])
                rect(x,y+5,4,1,gold)
    elif name=="drawer":
        rect(5,5,22,22,ink)
        for i in range(3):
            rect(7,7+i*6,18,5,teal)
            rect(13,8+i*6,6,2,gold)
    elif name=="lantern":
        rect(14,3,4,25,cloud)
        rect(10,24,12,4,stone)
        rect(8,6,16,14,ink)
        rect(10,7,12,10,jade)
        rect(13,8,5,7,cream)
        rect(7,5,18,3,gold)
    elif name=="tray":
        rect(3,21,26,6,stone)
        for j,c in enumerate((jade,gold,rose)):
            x=8+j*8
            draw.polygon([(x,10-3*j),(x+3,16),(x,22),(x-3,16)],fill=c,outline=ink)
            rect(x,23,2,2,c)
    elif name=="gate":
        rect(3,5,26,6,stone)
        for x in (4,22):
            rect(x,9,6,19,night)
            rect(x+2,12,2,12,jade)
            rect(x-1,9,8,3,gold)
        rect(10,3,12,12,ink)
        glyph(0,11,4,2,jade)
    elif name=="seal":
        for j,c in enumerate([stone,ink,teal,ink]):
            rect(3+j*2,3+j*2,26-j*4,26-j*4,c)
        glyph(2,11,11,2,rose)
    elif name=="scroll":
        rect(7,7,18,17,stone)
        rect(9,7,14,17,cream)
        for y in (4,23):
            rect(5,y,22,5,stone)
            rect(7,y,18,2,gold)
        glyph(0,11,11,2,teal)
    elif name=="chisel":
        line([(6,26),(21,11)],cloud,5)
        line([(14,17),(25,6)],red,6)
        line([(11,14),(18,21)],gold,3)
        rect(4,25,4,3,cream)
    else:
        rect(4,10,24,17,night)
        rect(7,5,18,6,stone)
        rect(5,16,22,3,teal)
        rect(13,14,6,9,gold)
        rect(15,16,2,5,ink)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["runespark."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["rune","archive","puzzle",name],
        theme=["fantasy","dungeon"], file=f"portable/runespark/{name}.png",
        preview=f"portable/runespark/{name}.png", version="0.1.0", style="pixel-art",
        source="source/runespark.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




shine=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    awaken(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'eye.png').tobytes()
    unique.add(cell.tobytes())
    shine.paste(cell,(32*frame,0))
assert len(unique)==8
shine.save(out/"shine.png")
records["runespark.eye"]["animations"]={"awaken":dict(file="portable/runespark/shine.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"runespark.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Rune Archive Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"runespark-v0.1.0-contact-sheet.png")

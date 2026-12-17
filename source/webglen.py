"""Draw sixteen webglen sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/webglen")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["weaver","burrow","nursery","eggs","trap","moult","seal","arch","bridge","column","cargo","cart","scout","torch","shears","spool"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    soot,rock,stone,fog,silk,plum,red,peach,jade,mint,iris="#1a192d","#454059","#766681","#afa7c9","#dedfe5","#763451","#df4961","#ffb262","#207275","#89efbf","#a874bf"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def spider(c):
        for s in (-1,1):
            for j in range(4):
                a=16+s*(7+j)
                line([(16,13+j*2),(a,7+j*5),(a+s*2,4+j*7)],stone,2)
        oval(9,6,15,13,c)
        oval(10,15,13,10,soot)
        for x in [11,14,17,20]:rect(x,18,2,2,mint)
        for x in [13,18]:rect(x,23,2,4,peach)
    def web(x,y):
        for a,b in [(9,0),(0,9),(7,7),(7,-7)]:line([(x-a,y-b),(x+a,y+b)],fog,1)
        for d in [4,7]:
            line([(x-d,y),(x,y-d),(x+d,y),(x,y+d),(x-d,y)],silk,1)
        oval(x-2,y-2,5,5,jade)
        rect(x-1,y-1,2,2,mint)
    if name=="weaver":
        spider(plum)
        oval(10,4,13,11,red)
        for x in [12,18]:rect(x,10,3,3,plum)
        rect(15,5,3,3,peach)
    elif name=="burrow":
        spider(jade)
        for j in range(3):
            y=4+4*j
            poly([(7,y+4),(16,y),(25,y+4),(18,y+6),(14,y+6)],jade)
            rect(15,y,3,3,peach)
    elif name=="nursery":
        oval(4,16,24,12,stone)
        for x,y in [(10,19),(21,20),(16,11)]:
            for v in (-2,2):
                line([(x-5,y+v),(x,y),(x+5,y+v)],rock)
            oval(x-3,y-4,7,8,plum)
            rect(x-2,y-2,5,3,red)
            rect(x-1,y+1,3,2,mint)
    elif name=="eggs":
        poly([(6,27),(15,4),(20,6),(26,27)],rock)
        for x,y in [(10,20),(21,21),(15,14),(10,10),(19,7)]:
            oval(x-4,y-5,9,12,silk)
            rect(x-4,y,9,3,fog)
            rect(x-1,y+3,3,2,stone)
    elif name=="trap":
        oval(5,4,22,19,jade)
        oval(7,6,18,14,rock)
        oval(3,15,26,13,stone)
        oval(6,16,20,9,soot)
        for x in [12,18]:rect(x,19,3,2,mint)
    elif name=="moult":
        for s in [-1,1]:
            for j in range(4):
                line([(16+s*2,12+j*2),(16+s*11,6+j*6),(16+s*8,10+j*5)],stone)
            oval(13+s*5,8,7,13,fog)
        oval(11,18,11,8,rock)
        line([(11,21),(21,21)],stone)
    elif name=="seal":
        oval(4,4,24,24,soot)
        web(16,16)
    elif name=="arch":
        for x in [4,23]:
            rect(x,10,5,18,rock)
            rect(x,17,5,4,stone)
        line([(5,11),(16,5),(27,11)],stone,5)
        web(16,13)
    elif name=="bridge":
        poly([(4,27),(10,5),(22,5),(28,27)],stone)
        for x in range(6,27,4):
            line([(x,26),(8+x//2,5)],fog)
        for y in range(9,27,5):line([(10-y//5,y),(22+y//5,y-2)],silk,1)
    elif name=="column":
        rect(10,6,12,19,rock)
        for y in [4,23]:rect(7,y,18,5,stone)
        for y in range(11,22,3):line([(9,y),(22,y-3)],fog)
        oval(9,14,7,8,jade)
        rect(11,15,3,4,mint)
    elif name=="cargo":
        rect(15,3,2,10,fog)
        poly([(16,7),(26,17),(16,28),(7,19)],stone)
        rect(10,14,13,9,plum)
        rect(14,17,4,3,peach)
        for y in [16,20,24]:line([(8,y),(24,y-3)],silk)
    elif name=="cart":
        for x in (6,21):oval(x,21,7,7,soot)
        rect(5,12,23,11,plum)
        for x in [7,13,19]:oval(x,7,8,11,stone)
        for x in [6,12,18]:line([(x,11),(x+8,22)],fog)
        rect(4,19,24,3,rock)
    elif name=="scout":
        for x in (9,18):rect(x,21,5,7,rock)
        rect(10,13,12,10,jade)
        oval(10,6,13,10,peach)
        rect(18,10,2,3,ink)
        poly([(7,10),(13,3),(21,4),(25,10)],plum)
        for y in (16,20,24):line([(8,y),(23,y-2)],fog)
    elif name=="torch":
        line([(10,26),(20,11)],plum,5)
        poly([(14,13),(17,4),(21,8),(24,4),(26,16),(18,17)],jade)
        oval(18,8,6,9,mint)
        line([(13,12),(23,19)],rock,4)
    elif name=="shears":
        for x,u in [(6,24),(25,8)]:
            line([(x,23),(u,4)],stone,3)
            oval(x-4,19,9,9,plum)
            rect(x-1,22,3,3,peach)
        rect(14,13,5,4,jade)
    else:
        oval(6,7,20,20,rock)
        for x in range(9,24,4):
            line([(x,10),(x+3,23)],fog)
        line([(5,14),(25,18),(28,25)],silk)
        rect(9,24,14,4,plum)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["webglen."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["spider","cave","silk",name],
        theme=["fantasy","dungeon"], file=f"portable/webglen/{name}.png",
        preview=f"portable/webglen/{name}.png", version="0.1.0", style="pixel-art",
        source="source/webglen.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"webglen.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Webglen   /   The webbed hollows     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"webglen-v0.1.0-contact-sheet.png")

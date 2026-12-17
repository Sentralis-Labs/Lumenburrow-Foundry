"""Draw sixteen glintbug sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/glintbug")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["lanternwing","stag","moonmoth","shield","velvetant","mantis","leafhopper","honeybee","ladybird","stick","cicada","swallowtail","weevil","cricket","firefly","earwig"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    dark,plum,purple,lime,leaf,mint,ice,peach,white,flame="#251d36","#98507c","#9e61cb","#c5e960","#4cb176","#85f4bc","#8de6ff","#ffa175","#fff8cf","#ff5640"
    def l(p,c,w=2): draw.line(p,c,width=w)
    def eye(x,y):
        rect(x,y,3,3,dark);rect(x,y,1,1,white)
    def feet(x=9):
        for j in range(3):
            a=x+5*j
            l([(a,18),(a-2,22),(a+1,26)],plum)
    def feel(x,y,c):
        l([(x,y),(x-3,y-4),(x-6,y-5)],c,1)
        l([(x+2,y),(x+1,y-6),(x+4,y-8)],c,1)
    if name=="lanternwing":
        l([(13,16),(7,23),(7,26)],plum)
        l([(14,17),(12,22),(15,26)],plum)
        poly([(10,12),(18,5),(27,4),(22,14),(11,20)],teal)
        poly([(13,12),(25,6),(20,12),(13,17)],mint)
        oval(9,14,17,8,plum);oval(19,15,7,6,gold)
        poly([(4,8),(13,14),(10,20),(4,17)],lime)
        rect(3,7,4,4,gold);eye(7,13)
    elif name=="stag":
        feet(10)
        oval(10,12,18,12,plum);oval(14,12,13,8,purple)
        oval(6,14,9,9,dark)
        l([(8,17),(4,14),(4,6),(8,8)],purple,3)
        l([(10,16),(13,12),(12,5),(9,7)],plum,3)
        rect(7,16,2,2,peach);rect(17,13,6,1,white)
    elif name=="moonmoth":
        for s in (-1,1):
            def wing(p,c):poly([(16+s*x,y) for x,y in p],c)
            wing([(1,13),(12,6),(11,16),(6,18),(10,27),(4,24),(1,18)],leaf)
            wing([(1,14),(11,8),(8,16),(4,19),(2,17)],mint)
            oval(14+6*s,12,4,4,plum);rect(15+6*s,13,2,2,gold)
            l([(16,11),(16+4*s,6)],white)
        oval(14,10,5,12,plum);rect(15,12,3,6,white)
    elif name=="shield":
        feet(10);feel(9,14,plum)
        poly([(7,14),(14,8),(26,12),(26,19),(21,24),(8,20)],teal)
        poly([(12,13),(22,12),(18,20)],lime)
        oval(5,15,7,7,leaf);eye(6,16)
        for i in range(3):rect(24-i,13+i*4,2,2,white)
    elif name=="velvetant":
        feet();feel(9,16,dark)
        oval(5,14,8,8,flame);oval(11,15,7,6,plum)
        oval(17,11,11,10,dark);rect(20,12,4,8,flame)
        eye(6,15);l([(6,21),(4,23),(7,22)],dark,1)
    elif name=="mantis":
        l([(17,17),(24,15),(27,26)],leaf)
        l([(18,18),(14,21),(16,26)],teal)
        poly([(14,17),(27,9),(26,15),(17,20)],lime)
        l([(17,19),(11,10)],leaf,4)
        l([(14,16),(6,23),(4,16),(7,19)],teal)
        poly([(4,8),(14,7),(12,14),(7,14)],leaf)
        l([(7,9),(4,3)],lime,1);l([(11,9),(14,3)],lime,1)
        eye(5,9);eye(11,8)
    elif name=="leafhopper":
        l([(10,20),(8,26)],dark)
        poly([(6,12),(18,10),(28,22),(9,21)],leaf)
        poly([(10,12),(16,13),(25,20)],lime)
        l([(13,20),(18,16),(23,26),(27,26)],teal)
        oval(4,12,8,9,lime);eye(6,14)
    elif name=="honeybee":
        feet();feel(9,15,dark)
        oval(10,6,8,11,ice);oval(16,5,10,12,white)
        oval(10,14,17,9,gold)
        for x in (15,21):rect(x,14,3,9,dark)
        oval(5,13,9,9,peach);eye(6,15)
        rect(26,18,3,1,dark)
    elif name=="ladybird":
        feet()
        oval(7,9,20,15,dark);oval(8,8,19,13,flame)
        l([(13,10),(21,13),(26,19)],dark,1)
        for x,y in [(12,12),(17,16),(20,10),(23,16)]:rect(x,y,3,3,dark)
        oval(4,15,9,8,dark);rect(5,17,2,2,white)
    elif name=="stick":
        l([(7,18),(25,7)],leaf,3)
        l([(8,18),(6,10),(3,9)],lime,1)
        l([(13,15),(10,23),(14,26)],leaf)
        l([(19,12),(24,16),(25,25)],teal)
        l([(15,14),(17,21),(18,26)],leaf,1)
        oval(4,15,6,6,lime);eye(5,16)
    elif name=="cicada":
        feet(10)
        oval(5,12,19,9,teal);oval(5,11,9,9,leaf)
        eye(5,11);eye(10,12)
        poly([(13,11),(19,10),(28,18),(27,22),(19,19)],ice)
        l([(13,11),(19,16),(27,20)],teal,1)
        l([(19,16),(20,12)],teal,1)
        rect(14,17,3,3,lime)
    elif name=="swallowtail":
        for s in (-1,1):
            def wing(p,c):poly([(16+s*x,y) for x,y in p],c)
            wing([(1,13),(12,4),(13,13),(9,16),(10,21),(8,27),(6,23),(2,20)],dark)
            wing([(2,14),(11,7),(10,13),(5,15)],gold)
            wing([(3,16),(8,16),(7,21),(4,19)],peach)
            l([(16,12),(16+3*s,5)],plum,1)
            oval(15+7*s,18,3,3,ice)
        rect(15,10,3,12,plum)
    elif name=="weevil":
        feet(12)
        oval(12,10,16,13,teal)
        oval(13,10,13,8,leaf)
        for x in (16,20,24):rect(x,12,1,5,lime)
        oval(7,13,9,8,teal);eye(8,14)
        l([(9,18),(4,22),(4,25)],dark,3)
        l([(6,19),(5,15),(3,14)],dark,1)
    elif name=="cricket":
        feel(9,13,plum)
        l([(10,18),(8,22),(10,26)],plum)
        oval(6,12,9,10,plum);eye(7,14)
        poly([(12,13),(23,15),(28,21),(12,20)],purple)
        l([(14,20),(21,8),(25,26),(28,26)],plum,3)
        l([(14,19),(20,9)],peach)
    elif name=="firefly":
        feel(9,15,plum)
        oval(9,14,19,13,gold);oval(12,16,14,9,white)
        l([(8,14),(19,20)],dark,5)
        oval(10,5,6,12,mint);oval(13,10,13,6,ice)
        oval(5,12,8,7,plum);eye(6,13)
        rect(24,5,2,4,gold);rect(23,6,4,2,gold)
    else:
        feet(9);feel(8,16,dark)
        oval(5,15,9,6,flame);eye(6,15)
        for j in range(6):rect(11+2*j,16-j,3,6,plum if j%2 else peach)
        l([(21,12),(24,6),(28,5),(27,8)],dark)
        l([(22,15),(28,13),(28,10)],dark)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["glintbug."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["forest","insect","creature",name],
        theme=["fantasy","forest"], file=f"portable/glintbug/{name}.png",
        preview=f"portable/glintbug/{name}.png", version="0.1.0", style="pixel-art",
        source="source/glintbug.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"glintbug.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Glintbug   /   Forest insects     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"glintbug-v0.1.0-contact-sheet.png")

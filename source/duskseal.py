"""Draw sixteen duskseal sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/duskseal")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["sunstone","crown","jaws","glider","lantern","shield","drill","portal","wings","pillar","pool","altar","spire","key","eye","tablet"]):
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
    violet,night,jade,mint,bronze,ruby,sand="#5650b2","#1f193c","#158b84","#74edc0","#b66624","#d63255","#f0bf7e"
    def gleam(f):
        oval(4,4,24,24,bronze)
        oval(6,6,20,20,sun)
        oval(8,8,16,16,night)
        poly([(16,8),(22,16),(16,24),(10,16)],jade)
        poly([(16,8),(16,21),(10,16)],mint)
        x,y=[(5,15),(8,8),(16,5),(23,8),(26,15),(23,23),(16,26),(8,23)][f]
        rect(x-3,y,7,1,cream)
        rect(x,y-3,1,7,cream)
        rect(x-1,y-1,3,3,"#ffffff")
    def scarab(c):
        for y in (12,17,22):
            line([(4,y+2),(6,y-1),(25,y-1),(27,y+2)],bronze,2)
        oval(8,9,16,19,night)
        oval(9,12,14,14,c)
        rect(15,12,2,14,night)
        oval(10,6,12,8,night)
        for x in (12,18):rect(x,8,2,2,sun)
    if name=="sunstone":gleam(0)
    elif name=="crown":
        scarab(jade)
        line([(11,3),(15,6),(20,3)],sun,3)
        rect(14,5,3,6,bronze)
        for x in (11,18):rect(x,15,2,4,mint)
    elif name=="jaws":
        scarab(violet)
        for x in (7,19):
            rect(x,3,5,2,sun)
            rect(x,5,3,5,bronze)
            rect(x,7,6,2,sun)
        oval(11,17,3,4,mint)
        oval(18,17,3,4,mint)
    elif name=="glider":
        scarab(jade)
        for s in (-1,1):
            poly([(16+s*5,12),(16+12*s,6),(16+13*s,20),(16+6*s,22)],mint)
            line([(16+s*5,14),(16+12*s,8)],sun)
    elif name=="lantern":
        scarab(bronze)
        for x in (5,21):
            line([(x+2,5),(16,10)],night)
            oval(x,2,6,6,sun)
            rect(x+2,4,2,2,cream)
        oval(11,16,10,11,sun)
        oval(13,18,6,6,cream)
    elif name=="shield":
        scarab(night)
        oval(6,10,20,18,sun)
        oval(8,12,16,14,ruby)
        poly([(16,12),(21,19),(16,24),(11,19)],mint)
    elif name=="drill":
        scarab(jade)
        poly([(12,12),(16,2),(20,12)],bronze)
        for y in (6,9):rect(14,y,5,2,sun)
        for y in (15,19,23):rect(13,y,6,2,cream)
    elif name=="portal":
        for x in (4,22):
            rect(x,6,6,22,bronze)
            rect(x+1,9,4,16,sand)
            for y in (13,18,23):rect(x+2,y,2,2,jade)
        rect(3,4,26,7,night)
        rect(3,4,26,2,sun)
        oval(12,5,8,8,ruby)
    elif name=="wings":
        for j in range(5):
            for x in (3+j*2,27-j*2):
                rect(x,6+j,2,8+j,jade if j%2 else mint)
                rect(x,14+j*2,2,3,sun)
        oval(10,10,12,12,sun)
        oval(12,12,8,8,ruby)
    elif name=="pillar":
        rect(10,5,12,22,sand)
        for x in (12,17):rect(x,10,2,14,bronze)
        poly([(5,4),(26,4),(21,11),(10,11)],jade)
        rect(4,3,24,3,sun)
        rect(6,25,20,4,bronze)
    elif name=="pool":
        rect(12,13,8,13,bronze)
        rect(8,24,16,4,sun)
        oval(3,9,26,10,jade)
        oval(4,8,24,8,sun)
        oval(6,9,20,6,mint)
        for x in (10,15,20):oval(x,5,4,7,ruby)
    elif name=="altar":
        rect(6,15,20,12,night)
        rect(4,13,24,4,bronze)
        rect(4,25,24,3,sun)
        poly([(8,12),(15,3),(23,12),(16,15)],violet)
        poly([(15,3),(16,15),(10,11)],mint)
        oval(13,18,6,6,ruby)
    elif name=="spire":
        poly([(13,6),(16,2),(19,6),(22,26),(10,26)],violet)
        poly([(13,6),(16,2),(19,6),(16,9)],sun)
        for y in range(10,23,4):rect(14,y,4,2,mint)
        rect(6,24,20,4,bronze)
    elif name=="key":
        oval(3,3,15,15,sun)
        oval(6,6,9,9,jade)
        line([(15,15),(27,27)],bronze,4)
        line([(18,23),(14,27)],sun,3)
        line([(22,26),(20,28)],sun,3)
    elif name=="eye":
        poly([(2,14),(12,6),(20,6),(29,14),(20,21),(12,21)],sun)
        oval(10,7,12,14,jade)
        rect(14,10,4,8,night)
        rect(14,10,2,2,cream)
        line([(19,20),(21,26),(26,26)],bronze,3)
    else:
        oval(4,6,24,20,bronze)
        for j in range(3):
            rect(8,9+5*j,16,3,sand)
            rect(10+4*j,9+5*j,3,3,jade)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["duskseal."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["scarab","sun","vault",name],
        theme=["scarab","sun"], file=f"portable/duskseal/{name}.png",
        preview=f"portable/duskseal/{name}.png", version="0.1.0", style="pixel-art",
        source="source/duskseal.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




glimmer=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    gleam(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'sunstone.png').tobytes()
    unique.add(cell.tobytes())
    glimmer.paste(cell,(32*frame,0))
assert len(unique)==8
glimmer.save(out/"glimmer.png")
records["duskseal.sunstone"]["animations"]={"gleam":dict(file="portable/duskseal/glimmer.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"duskseal.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Scarab Vault Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"duskseal-v0.1.0-contact-sheet.png")

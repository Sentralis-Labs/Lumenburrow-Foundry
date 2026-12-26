"""Draw sixteen slurpstrip sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/slurpstrip")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["noodles","stall","record","deck","synth","tea","chip","battery","box","courier","board","drone","scanner","sign","print","headset"]):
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
    deep,grape,flash,lemon,melon,ice="#19153c","#58489d","#10d4da","#ffd246","#ff497d","#99f7fd"
    def vapor(f):
        rect(3,3,26,26,grape)
        rect(5,5,22,22,deep)
        poly([(6,16),(25,16),(20,23),(11,23)],melon)
        rect(7,16,18,2,lemon)
        rect(12,23,8,2,ice)
        for x in (10,15,20):
            for i in range(7):
                rect(x+[0,1,1,1,0,-1,-1,-1][(i+f)%8],14-i,2,1,ice if (i+f)%8<3 else flash)
        rect(5+f*2,3,7,2,melon)
    if name=="noodles": vapor(0)
    elif name=="stall":
        rect(6,5,20,23,grape)
        rect(8,10,16,10,deep)
        for x in range(4,26,4): rect(x,6,4,6,melon if x%8 else lemon)
        rect(4,19,24,3,flash)
    elif name=="record":
        oval(3,3,26,26,grape)
        oval(5,5,22,22,deep)
        draw.arc((7,7,24,24),180,252,fill=ice,width=2)
        oval(11,11,10,10,melon)
        rect(15,15,2,2,deep)
    elif name=="deck":
        rect(3,7,26,19,deep)
        oval(5,9,15,15,grape)
        oval(10,14,5,5,lemon)
        line([(24,10),(24,18),(18,21)],flash)
    elif name=="synth":
        rect(2,7,28,18,deep)
        for i in range(6):
            rect(4+i*4,15,3,8,ice)
            rect(4+i*4,9,3,3,melon if i%2 else lemon)
        for x in (6,10,18,22):rect(x,14,2,5,grape)
    elif name=="tea":
        poly([(6,9),(25,9),(22,28),(9,28)],melon)
        for x in range(10,22,4):oval(x,20+x%3,4,4,deep)
        line([(17,15),(22,3)],lemon,3)
        rect(5,8,22,4,flash)
    elif name=="chip":
        for i in range(4):
            rect(8+i*5,3,2,26,lemon)
            rect(3,8+i*5,26,2,lemon)
        rect(6,6,20,20,grape)
        rect(10,10,12,12,deep)
        rect(12,12,7,3,flash)
    elif name=="battery":
        rect(12,3,8,5,grape)
        rect(8,6,16,23,deep)
        for y in (9,15,21): rect(10,y,12,4,flash if y>9 else melon)
    elif name=="box":
        rect(5,8,22,19,grape)
        rect(5,8,22,5,melon)
        rect(13,8,5,19,lemon)
        rect(19,17,6,5,ice)
    elif name=="courier":
        oval(5,3,22,23,melon)
        rect(7,10,21,10,deep)
        rect(10,12,16,4,flash)
        rect(3,11,6,10,grape)
        rect(10,24,14,5,grape)
    elif name=="board":
        poly([(2,12),(21,12),(29,6),(29,14),(23,19),(4,19)],grape)
        rect(4,13,19,3,flash)
        for x in (5,18):
            rect(x,19,6,3,deep)
            rect(x,22,6,3,melon)
    elif name=="drone":
        rect(5,10,22,4,grape)
        rect(10,12,12,12,lemon)
        rect(14,12,4,12,melon)
        for x in (3,20):
            rect(x,6,9,3,flash)
            rect(x+3,8,3,5,deep)
    elif name=="scanner":
        rect(8,3,16,20,grape)
        rect(11,6,10,9,deep)
        rect(5,9,22,2,melon)
        rect(13,22,6,7,deep)
        rect(12,17,8,2,flash)
    elif name=="sign":
        rect(3,4,26,24,deep)
        for x in (7,15):line([(x,8),(x+7,15),(x,23)],flash if x==7 else melon,4)
    elif name=="print":
        rect(7,5,18,23,grape)
        oval(10,8,12,12,lemon)
        for y in (15,18,21):rect(9,y,14,2,melon)
        for y in (3,25):rect(5,y,22,4,deep)
    else:
        draw.arc((4,4,27,28),180,360,fill=grape,width=5)
        for x in (4,21):
            rect(x,14,7,13,deep)
            rect(x+2,17,3,7,flash)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["slurpstrip."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["retro","neon","market",name],
        theme=["retro","neon"], file=f"portable/slurpstrip/{name}.png",
        preview=f"portable/slurpstrip/{name}.png", version="0.1.0", style="pixel-art",
        source="source/slurpstrip.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




steam=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    vapor(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'noodles.png').tobytes()
    unique.add(cell.tobytes())
    steam.paste(cell,(32*frame,0))
assert len(unique)==8
steam.save(out/"steam.png")
records["slurpstrip.noodles"]["animations"]={"vapor":dict(file="portable/slurpstrip/steam.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"slurpstrip.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Neon Night Market Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"slurpstrip-v0.1.0-contact-sheet.png")

"""Draw sixteen tankview sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/tankview")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["bubbles","clown","angel","tang","puffer","wrasse","lion","kelp","coral","clam","ruin","wreck","tank","net","feed","placard"]):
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
    water,foam,deep,amber,mauve="#1186ad","#6bede8","#19304c","#ff8b22","#ad4bbb"
    def rise(f):
        for j in range(4):
            y=23-(f*2+j*5)%16
            x=4+j*6+(y//3)%2
            draw.ellipse((x,y,x+5,y+5),outline=water)
            rect(x+1,y+1,2,2,foam)
    if name=="bubbles":rise(0)
    elif index<=6:
        c=[deep,amber,cream,water,sun,teal,red][index]
        y=[0,10,9,8,6,12,9][index]
        if index==2:poly([(12,15),(20,3),(19,27)],deep)
        if index==6:
            for j in range(5):line([(7+3*j,21),(5+j*4,4+j)],amber)
        poly([(18,16),(28,10),(28,22)],c if index!=3 else sun)
        oval(3,y,21,32-2*y,c)
        if index==1:
            for x in (10,17):rect(x,11,3,10,cream)
        if index==2:rect(13,9,3,14,deep)
        if index==3:line([(14,11),(21,15),(15,19)],deep,3)
        if index==4:
            for j in range(3):
                for k in range(2):rect(11+j*4,11+k*7,2,3,wood)
        if index==5:line([(9,16),(23,16)],foam)
        if index==6:
            for j in range(3):line([(10+j*4,10),(12+j*4,20)],cream)
        oval(6,13,5,5,cream)
        rect(7,14,3,3,deep)
    elif name=="kelp":
        for j in range(3):
            x=8+j*7
            line([(x,28),(x+2,20),(x-2,12),(x+1,4+3*j)],moss,3)
            oval(x-5,12+j*3,6,6,sage)
    elif name=="coral":
        line([(15,27),(15,5)],red,4)
        for s in (-1,1):
            line([(16,20),(16+s*9,15),(16+s*9,8)],pink,4)
            rect(14+s*9,6,4,4,amber)
    elif name=="clam":
        for j in range(5):line([(16,23),(5+j*5,8+abs(j-2)*2)],mauve,5)
        oval(5,19,22,8,plum)
        oval(11,13,10,10,cream)
    elif name=="ruin":
        for x in (6,14,22):rect(x,10,4,16,water)
        rect(4,7,24,5,deep)
        rect(4,24,24,4,deep)
    elif name=="wreck":
        rect(6,10,20,15,soil)
        for x in (8,21):rect(x,8,3,18,amber)
        rect(5,13,22,3,wood)
        rect(14,13,4,6,sun)
    elif name=="tank":
        rect(3,6,26,21,deep)
        rect(5,9,22,13,water)
        rect(6,10,20,2,foam)
        oval(10,14,9,5,sun)
        poly([(18,16),(22,13),(22,19)],sun)
    elif name=="net":
        line([(4,28),(15,17)],wood,3)
        oval(9,3,20,20,teal)
        oval(11,5,16,16,foam)
        for x in range(14,26,4):rect(x,7,1,12,water)
    elif name=="feed":
        rect(8,7,16,21,water)
        rect(7,5,18,5,deep)
        for j in range(4):oval(10+j*3,13+3*(j%3),4,4,sun)
    else:
        rect(15,16,3,12,deep)
        rect(4,5,24,15,teal)
        oval(7,9,8,7,foam)
        for j in range(3):rect(17,9+j*3,8,1,cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["tankview."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["aquarium","fish","exhibit",name],
        theme=["aquarium","fish"], file=f"portable/tankview/{name}.png",
        preview=f"portable/tankview/{name}.png", version="0.1.0", style="pixel-art",
        source="source/tankview.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




bubbling=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    rise(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'bubbles.png').tobytes()
    unique.add(cell.tobytes())
    bubbling.paste(cell,(32*frame,0))
assert len(unique)==8
bubbling.save(out/"bubbling.png")
records["tankview.bubbles"]["animations"]={"rise":dict(file="portable/tankview/bubbling.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"tankview.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Public Aquarium Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"tankview-v0.1.0-contact-sheet.png")

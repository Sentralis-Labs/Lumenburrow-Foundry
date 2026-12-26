"""Draw sixteen saltstar sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/saltstar")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["bubble","crab","hermit","ray","star","octopus","puffer","shell","fountain","gate","coral","path","pail","spade","conch","pearl"]):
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
    sea,wave,foam,coral,grape,lilac,goldfish="#1b8fb0","#45cecb","#befff1","#fa6456","#74368f","#b56bd6","#fa8e28"
    def bubbles(f):
        x,y=[(15,22),(17,21),(18,18),(17,15),(15,13),(14,10),(13,9),(13,9)][f]
        if f<6:
            r=4+f//2
            oval(x-r,y-r,2*r+1,2*r+1,sea)
            oval(x-r+1,y-r+1,2*r-1,2*r-1,wave)
            oval(x-r+2,y-r+2,3,3,foam)
        else:
            for a,b in ((-1,-1),(-1,1),(1,-1),(1,1)):
                rect(x+a*f,y+b*f,3,2,foam)
        for j in range(3):rect(4+8*j,26+j%2,7,2,wave)
    def eyes(y):
        for x in (11,18):
            rect(x,y,3,4,ink)
            rect(x,y,1,1,cream)
    if name=="bubble":bubbles(0)
    elif name=="crab":
        for x in (3,21):
            oval(x,7,8,9,red)
            rect(x+3,6,2,4,cream)
            for y in (18,22):rect(x+1,y,7,3,red)
        oval(7,12,18,14,coral)
        for x in (9,16):oval(x,8,7,8,cream)
        eyes(10)
    elif name=="hermit":
        oval(6,5,21,19,grape)
        oval(10,6,15,15,lilac)
        oval(13,9,9,9,pink)
        oval(7,14,18,13,sun)
        for x in (4,21):oval(x,21,7,6,coral)
        eyes(17)
    elif name=="ray":
        line([(15,16),(18,7),(23,3)],sea,2)
        poly([(2,9),(16,16),(29,9),(24,21),(16,25),(6,21)],sea)
        oval(8,10,16,14,wave)
        eyes(16)
    elif name=="star":
        poly([(16,2),(20,11),(29,12),(22,19),(24,28),(16,23),(7,28),(10,19),(2,12),(12,11)],goldfish)
        oval(9,10,14,13,sun)
        eyes(14)
    elif name=="octopus":
        for x in (3,9,15,21):oval(x,19,8,8,lilac)
        oval(5,4,22,20,grape)
        oval(9,6,7,4,lilac)
        eyes(13)
        oval(14,18,5,4,pink)
    elif name=="puffer":
        for x in (8,14,20):poly([(x-2,11),(x+1,3),(x+5,11)],goldfish)
        oval(3,12,26,10,goldfish)
        oval(6,7,20,20,sun)
        oval(9,17,14,9,cream)
        eyes(13)
        oval(14,18,4,4,coral)
    elif name=="shell":
        for x in range(4,29,4):
            y=3+abs(x-16)//3
            line([(16,24),(x,y)],grape if x%8 else lilac,4)
        oval(5,20,22,8,coral)
        oval(9,12,14,14,grape)
        oval(10,13,12,12,foam)
        oval(12,14,5,5,'#ffffff')
    elif name=="fountain":
        oval(3,17,26,11,sea)
        oval(4,16,24,8,wave)
        rect(13,8,6,13,red)
        for x in (5,11,21,26):
            line([(16,12),(x,5),(x,13)],wave,2)
        oval(12,5,8,8,sun)
    elif name=="gate":
        for x in (5,22):
            rect(x,10,5,18,sea)
            for y in (15,20,25):rect(x,y,5,2,wave)
        rect(4,9,24,4,sea)
        for x in (8,12,16,20,24):line([(16,12),(x,4+abs(16-x)//2)],lilac if x%8 else grape,3)
        oval(13,9,6,5,cream)
    elif name=="coral":
        for j in range(5):
            x=6+5*j
            y=5+abs(j-2)*3
            line([(16,26),(x,y+5),(x,y)],red if j%2 else coral,4)
            oval(x-2,y-2,5,5,sun)
        rect(10,24,12,5,grape)
    elif name=="path":
        rect(3,7,26,18,sea)
        for x,y in [(4,12),(12,9),(20,13)]:oval(x,y,8,8,cream)
        for x in range(5,27,5):rect(x,22,3,2,sun)
    elif name=="pail":
        oval(6,4,20,20,goldfish)
        oval(9,7,14,14,cream)
        poly([(5,13),(26,13),(23,27),(8,27)],red)
        rect(4,12,24,4,coral)
        oval(11,17,9,8,sun)
    elif name=="spade":
        oval(11,3,10,9,sea)
        oval(13,5,6,4,foam)
        rect(14,10,4,12,goldfish)
        poly([(8,17),(23,17),(23,23),(16,29),(8,23)],wave)
        rect(14,18,4,7,sea)
    elif name=="conch":
        oval(5,5,22,22,pink)
        oval(8,7,16,16,grape)
        oval(11,9,13,10,lilac)
        oval(14,12,7,6,cream)
        poly([(5,14),(16,24),(3,28)],pink)
    else:
        oval(4,4,24,24,sea)
        oval(6,5,20,20,wave)
        oval(8,6,15,16,foam)
        oval(11,8,6,5,"#ffffff")
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["saltstar."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["tide","sea","playground",name],
        theme=["tide","sea"], file=f"portable/saltstar/{name}.png",
        preview=f"portable/saltstar/{name}.png", version="0.1.0", style="pixel-art",
        source="source/saltstar.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




pop=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    bubbles(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'bubble.png').tobytes()
    unique.add(cell.tobytes())
    pop.paste(cell,(32*frame,0))
assert len(unique)==8
pop.save(out/"pop.png")
records["saltstar.bubble"]["animations"]={"bubbles":dict(file="portable/saltstar/pop.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"saltstar.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Tide Pool Playground Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"saltstar-v0.1.0-contact-sheet.png")

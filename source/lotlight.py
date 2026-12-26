"""Draw sixteen lotlight sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/lotlight")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["screen","booth","stall","projector","arrow","popcorn","coupe","wagon","pickup","compact","roadster","van","ticket","speaker","soda","film"]):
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
    neon,hot,purple,night,light,glass,lemon="#43eddf","#f3497c","#7047be","#201736","#e7ffef","#2287a7","#ffc254"
    def show(f):
        for u in (7,22):rect(u,17,3,10,purple)
        rect(3,4,26,18,purple);rect(4,6,24,15,night)
        oval(6+2*f,7,7,7,lemon)
        poly([(4,18),(12,11),(18,17),(22,13),(27,18)],glass)
        rect(4,18,24,3,hot)
        rect(4,4,24,1,neon)
    def car(w,c):
        rect(4,16,w,7,c)
        rect(5,20,w-1,2,night)
        for u in (7,w-4):
            oval(u,19,7,7,night);oval(u+2,21,3,3,light)
        rect(4,17,3,2,lemon)
    if name=="screen":show(0)
    elif name=="booth":
        rect(7,7,18,21,hot);rect(8,8,16,10,glass);rect(5,6,22,4,purple)
        rect(5,5,22,2,neon);rect(6,17,20,3,night);rect(15,9,2,8,neon)
    elif name=="stall":
        rect(6,4,20,24,night)
        for u in (8,23):rect(u,5,1,22,light)
        rect(10,7,12,3,lemon);rect(4,12,6,6,glass)
    elif name=="projector":
        rect(6,12,16,11,purple);rect(9,22,11,5,night)
        for u in (4,14):oval(u,4,10,10,glass);oval(u+2,6,6,6,night)
        poly([(21,16),(28,12),(28,22),(21,19)],neon)
    elif name=="arrow":
        rect(14,12,4,16,glass)
        rect(3,5,26,16,purple)
        line([(6,13),(25,13)],hot,3);line([(18,8),(25,13),(18,18)],lemon,3)
    elif name=="popcorn":
        for j in range(5):oval(6+j*3,7-j%2*3,8,9,lemon if j%2 else cream)
        rect(7,13,18,14,hot)
        for u in (9,15,21):rect(u,13,2,14,light)
    elif name=="coupe":
        poly([(8,17),(13,10),(19,10),(24,17)],glass);car(24,hot)
        poly([(20,18),(27,11),(27,18)],hot)
    elif name=="wagon":
        rect(9,9,18,9,glass);rect(9,8,18,2,hot);rect(16,10,2,7,light)
        rect(11,5,13,2,night);car(24,neon)
    elif name=="pickup":
        rect(8,7,10,12,hot);rect(9,9,7,7,glass);car(24,hot)
        rect(18,14,10,3,purple)
    elif name=="compact":
        oval(6,7,15,15,lemon);rect(9,10,10,7,glass);car(19,lemon)
    elif name=="roadster":
        line([(12,17),(10,9)],neon,3);rect(17,12,4,6,hot);car(23,purple)
    elif name=="van":
        rect(5,6,21,12,neon)
        for u in (6,13,20):rect(u,9,5,6,glass)
        rect(10,4,12,3,purple);car(23,glass)
    elif name=="ticket":
        rect(3,9,26,15,lemon);rect(19,9,2,15,hot)
        for v in (12,16,20):rect(6,v,10,2,night)
    elif name=="speaker":
        rect(7,4,18,24,glass);oval(10,13,12,12,night);oval(13,16,6,6,hot)
        rect(11,7,10,3,neon)
    elif name=="soda":
        line([(14,14),(16,5),(23,4)],hot,2)
        rect(8,11,16,17,purple);rect(6,10,20,3,neon);rect(9,17,14,4,hot)
    else:
        rect(4,6,24,20,night);rect(6,10,20,12,purple)
        for j in range(4):
            for v in (7,23):rect(6+j*6,v,3,2,light)
        poly([(13,11),(21,16),(13,20)],neon)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["lotlight."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["cinema","car","drivein",name],
        theme=["cinema","car"], file=f"portable/lotlight/{name}.png",
        preview=f"portable/lotlight/{name}.png", version="0.1.0", style="pixel-art",
        source="source/lotlight.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flicker=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    show(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'screen.png').tobytes()
    unique.add(cell.tobytes())
    flicker.paste(cell,(32*frame,0))
assert len(unique)==8
flicker.save(out/"flicker.png")
records["lotlight.screen"]["animations"]={"show":dict(file="portable/lotlight/flicker.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"lotlight.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Drive-In Cinema Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"lotlight-v0.1.0-contact-sheet.png")

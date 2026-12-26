"""Draw sixteen airsign sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/airsign")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["propeller","aircraft","pontoon","fuel","ticket","suitcase","headset","badge","windsock","dock","radial","gate","lifevest","landing","buoy","beacon"]):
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
    navy,blue,sky,foam,coral,peach,gold,violet="#272158","#336aaa","#12bcdf","#a5fff2","#ff4975","#ffebbf","#ffba59","#884bbe"
    def rotor(f):
        from math import sin,cos,pi
        oval(6,6,20,20,navy);oval(8,8,16,16,blue)
        for j in range(3):
            t=f*pi/4+j*2*pi/3
            def p(a,r):return (16+round(r*cos(a)),16+round(r*sin(a)))
            poly([(16,16),p(t-.26,10),p(t,13),p(t+.25,10)],peach)
            line([p(t-.16,11),p(t+.15,11)],coral)
        oval(12,12,8,8,gold)
    if name=="propeller":rotor(0)
    elif name=="aircraft":
        poly([(3,11),(14,12),(16,4),(19,12),(28,13),(28,17),(19,17),(16,26),(13,17),(3,17)],sky)
        for u in (8,21):rect(u,15,3,10,navy);rect(u-2,22,7,4,gold)
        oval(12,11,9,9,coral)
    elif name=="pontoon":
        for v in (10,19):poly([(4,v),(28,v),(23,v+5),(9,v+5)],blue)
        for u in (10,19):rect(u,8,3,14,gold)
    elif name=="fuel":
        rect(5,6,14,21,coral);rect(7,9,10,6,peach)
        line([(18,16),(22,23),(25,21),(25,11),(22,8)],sky)
    elif name=="ticket":
        rect(3,8,26,16,navy);rect(4,9,24,14,peach);rect(19,9,2,14,coral);rect(7,12,9,3,navy)
        for u in range(7,17,3):rect(u,17,2,3,blue)
    elif name=="suitcase":
        rect(11,5,10,7,navy);rect(5,10,22,16,violet)
        for u in (8,21):rect(u,10,3,16,gold)
        rect(13,14,6,4,foam)
    elif name=="headset":
        line([(6,18),(6,10),(12,6),(21,6),(26,13),(25,21),(17,25)],blue,3)
        for u in (5,21):rect(u,13,6,10,navy)
        oval(13,22,7,6,coral)
    elif name=="badge":
        for j in range(3):rect(4+2*j,9+4*j,24-4*j,3,gold)
        oval(10,9,13,15,navy);oval(13,12,7,9,sky)
    elif name=="windsock":
        rect(6,5,3,22,sky)
        for j in range(5):rect(9+j*4,6+j,4,11-j,coral if j%2==0 else peach)
    elif name=="dock":
        for u in (6,22):rect(u,8,4,18,blue)
        for j in range(3):rect(4,10+4*j,24,3,gold)
    elif name=="radial":
        for u in (5,13,21):rect(u,8,6,16,violet)
        oval(7,6,18,20,navy);oval(9,9,14,14,sky);oval(12,12,8,8,blue)
    elif name=="gate":
        rect(5,6,22,20,navy);rect(8,9,16,14,sky)
        poly([(10,14),(16,14),(16,10),(22,16),(16,22),(16,18),(10,18)],peach)
    elif name=="lifevest":
        for s in (-1,1):
            u=16+s*7
            rect(u-5,7,10,19,coral);rect(u-4,9,8,9,gold)
        rect(4,19,24,3,navy)
    elif name=="landing":
        poly([(4,26),(12,6),(20,6),(28,26)],blue)
        for v in range(7,26,6):rect(15,v,2,4,peach)
    elif name=="buoy":
        oval(5,5,22,22,coral);oval(10,10,12,12,navy)
        rect(14,5,4,6,peach);rect(14,21,4,6,peach)
    else:
        rect(7,19,18,7,navy);rect(10,9,12,11,blue);oval(10,5,12,12,gold)
        rect(4,14,24,3,coral)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["airsign."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["lake","seaplane","airport",name],
        theme=["lake","seaplane"], file=f"portable/airsign/{name}.png",
        preview=f"portable/airsign/{name}.png", version="0.1.0", style="pixel-art",
        source="source/airsign.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




spinning=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    rotor(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'propeller.png').tobytes()
    unique.add(cell.tobytes())
    spinning.paste(cell,(32*frame,0))
assert len(unique)==8
spinning.save(out/"spinning.png")
records["airsign.propeller"]["animations"]={"rotor":dict(file="portable/airsign/spinning.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"airsign.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Seaplane Terminal Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"airsign-v0.1.0-contact-sheet.png")

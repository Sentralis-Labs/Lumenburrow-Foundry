"""Draw sixteen pourcrew sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pourcrew")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["mixer","helmet","vest","cone","trowel","drill","level","barrow","boots","crane","goggles","plans","brick","shovel","forklift","fence"]):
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
    tire,steel,ash,signal,lemon,glass="#222134","#47546b","#91a1ad","#f04a23","#ffbf23","#38afbf"
    def spin(f):
        from math import pi,cos,sin
        line([(6,27),(12,13),(24,26)],steel,3)
        oval(16,20,10,10,tire)
        oval(19,23,4,4,ash)
        oval(5,3,20,20,signal)
        oval(8,6,14,14,tire)
        for j in range(3):
            a=f*pi/4+j*pi*2/3
            line([(15+round(5*cos(a)),13+round(5*sin(a))),(15+round(2*cos(a)),13+round(2*sin(a)))],lemon if j==0 else ash,2)
    if name=="mixer": spin(0)
    elif name=="helmet":
        oval(5,6,22,22,lemon)
        rect(3,18,26,6,signal)
        rect(14,4,4,13,sun)
        rect(8,12,3,5,cream)
    elif name=="vest":
        rect(5,10,22,18,signal)
        for x in (7,19):
            rect(x,4,6,16,signal)
            rect(x+1,5,3,15,lemon)
        for y in (18,23): rect(5,y,22,3,lemon)
        rect(15,10,2,18,tire)
    elif name=="cone":
        poly([(14,4),(17,4),(25,26),(6,26)],signal)
        for y,w in ((11,8),(18,12)): rect(16-w//2,y,w,4,cream)
        rect(3,25,26,4,tire)
    elif name=="trowel":
        poly([(3,3),(23,10),(11,23)],ash)
        line([(12,12),(26,26)],tire,3)
        line([(19,19),(26,26)],wood,5)
    elif name=="drill":
        rect(3,9,22,4,steel)
        rect(11,6,17,11,lemon)
        rect(9,7,5,9,tire)
        rect(19,16,6,9,signal)
        rect(16,24,12,4,steel)
        for x in (18,22): rect(x,8,2,5,tire)
    elif name=="level":
        rect(3,10,26,12,lemon)
        rect(8,12,16,8,tire)
        rect(10,14,12,4,sage)
        oval(14,14,4,4,cream)
        for x in (3,26): rect(x,10,3,12,steel)
    elif name=="barrow":
        oval(19,19,10,10,tire)
        oval(22,22,4,4,ash)
        line([(3,10),(10,12),(24,24)],steel,3)
        line([(12,17),(9,27),(15,27)],steel)
        poly([(6,9),(29,9),(23,19),(10,19)],signal)
        rect(6,7,23,4,lemon)
    elif name=="boots":
        for x,y in ((4,6),(12,9)):
            rect(x,y,10,16,wood)
            rect(x,y+10,16,7,wood)
            rect(x,y+15,17,4,tire)
            rect(x,y,10,3,lemon)
    elif name=="crane":
        rect(7,4,6,24,lemon)
        rect(3,7,26,4,signal)
        rect(6,11,10,7,glass)
        rect(22,11,2,9,tire)
        line([(23,18),(25,22),(21,24),(19,22)],steel,3)
        rect(4,25,13,4,steel)
    elif name=="goggles":
        rect(3,10,26,10,tire)
        for x in (4,17):
            rect(x,10,11,13,steel)
            rect(x+2,12,7,9,glass)
            rect(x+3,13,2,5,cream)
    elif name=="plans":
        rect(5,5,22,22,teal)
        for y in (10,16,22): rect(9,y,14,2,cream)
        for x in (9,17,22): rect(x,10,2,14,cream)
        rect(3,4,5,24,ash)
    elif name=="brick":
        for x,y in ((3,17),(17,17),(10,8)):
            rect(x,y,12,8,red)
            rect(x,y+5,12,3,berry)
            for j in (2,7): rect(x+j,y+1,3,2,soil)
    elif name=="shovel":
        line([(6,26),(24,7)],wood,4)
        poly([(4,27),(4,17),(9,12),(19,22),(14,27)],steel)
        line([(17,5),(25,5),(25,13),(17,5)],signal,3)
    elif name=="forklift":
        rect(4,13,14,11,lemon)
        rect(18,4,3,20,steel)
        rect(18,21,11,3,steel)
        rect(5,5,11,9,glass)
        rect(4,4,13,3,tire)
        for x in (4,13): oval(x,21,7,7,tire)
    else:
        for x in (6,23): rect(x,8,3,20,tire)
        for y in (7,16):
            rect(3,y,26,6,signal)
            for x in (6,14,22): line([(x,y+5),(x+3,y)],cream,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["pourcrew."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["construction","safety","tools",name],
        theme=["construction","safety"], file=f"portable/pourcrew/{name}.png",
        preview=f"portable/pourcrew/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pourcrew.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




turn=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    spin(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'mixer.png').tobytes()
    unique.add(cell.tobytes())
    turn.paste(cell,(32*frame,0))
assert len(unique)==8
turn.save(out/"turn.png")
records["pourcrew.mixer"]["animations"]={"spin":dict(file="portable/pourcrew/turn.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"pourcrew.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Construction Site Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pourcrew-v0.1.0-contact-sheet.png")

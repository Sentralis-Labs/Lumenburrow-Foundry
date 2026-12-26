"""Draw sixteen pulsegrid sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pulsegrid")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["ambulance","pickup","entrance","chair","scanner","monitor","bed","case","radio","badge","splint","tube","divider","vest","chopper","board"]):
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
    ocean,cyan,steel,chrome,warm,navy,lit="#235c89","#41bcca","#67758b","#cad5e1","#f38234","#1b2c48","#f2ffff"
    def alert(f):
        rect(3,10,16,14,chrome)
        poly([(18,14),(24,14),(29,20),(29,24),(18,24)],lit)
        poly([(20,15),(23,15),(26,19),(20,19)],ocean)
        rect(3,19,16,3,warm)
        rect(6,12,9,5,ocean)
        for x in (5,21):
            oval(x,21,7,7,navy)
            oval(x+2,23,3,3,steel)
        rect(6,7,11,3,steel)
        for i in range(2):
            rect(6+i*6,7,5,3,(cyan,warm)[i] if f//4==i else ocean)
        rect(6+(f%4)*3,7,2,2,lit)
        rect(6+f%4*3,5,2,2,cyan if f<4 else warm)
    if name=="ambulance": alert(0)
    elif name=="pickup":
        rect(3,16,26,7,ocean)
        rect(11,9,12,9,cyan)
        rect(13,11,8,5,navy)
        rect(14,6,7,3,warm)
        for x in (5,20):oval(x,20,7,7,navy)
        for x in (7,22): rect(x,22,3,3,chrome)
    elif name=="entrance":
        rect(5,4,22,24,chrome)
        rect(8,13,16,15,ocean)
        rect(15,13,2,15,cyan)
        rect(3,8,26,5,warm)
        rect(11,5,10,3,navy)
    elif name=="chair":
        oval(3,10,18,18,steel)
        oval(6,13,12,12,navy)
        line([(7,4),(10,16),(22,16),(25,25),(28,25)],cyan,3)
        oval(21,23,6,6,chrome)
    elif name=="scanner":
        rect(4,23,24,5,steel)
        oval(4,3,24,24,chrome)
        oval(8,7,16,16,ocean)
        oval(11,10,10,10,navy)
        rect(12,17,8,8,cyan)
    elif name=="monitor":
        rect(3,4,26,21,steel)
        rect(6,7,20,14,navy)
        line([(6,16),(11,16),(14,9),(17,19),(20,13),(25,13)],cyan)
        rect(10,24,12,4,ocean)
    elif name=="bed":
        for x in (4,23):oval(x,22,6,6,navy)
        line([(6,23),(24,15)],steel,3)
        line([(6,15),(24,23)],steel,3)
        rect(3,11,26,6,ocean)
        rect(4,7,10,5,chrome)
    elif name=="case":
        rect(10,5,12,8,navy)
        rect(13,7,6,4,chrome)
        rect(4,10,24,17,warm)
        rect(4,16,24,3,navy)
        for x in (9,20):rect(x,15,3,6,lit)
    elif name=="radio":
        rect(8,3,3,9,steel)
        rect(6,9,19,20,ocean)
        rect(9,12,13,7,cyan)
        for y in (21,24):rect(10,y,10,2,navy)
    elif name=="badge":
        line([(7,3),(16,14),(25,3)],cyan,3)
        rect(6,13,20,16,chrome)
        oval(8,16,7,8,steel)
        rect(17,17,6,2,ocean)
        rect(17,21,5,2,ocean)
    elif name=="splint":
        poly([(4,6),(10,3),(26,20),(26,26),(21,28)],chrome)
        for x in (7,13,19): line([(x,x+5),(x+6,x)],ocean,3)
    elif name=="tube":
        line([(6,6),(8,19),(15,25),(23,20),(24,9)],cyan,4)
        for x in (4,21):oval(x,3,7,7,chrome)
        oval(11,21,9,8,steel)
    elif name=="divider":
        for x in (6,22):
            rect(x,4,3,22,steel)
            oval(x-1,24,5,5,navy)
        rect(8,6,16,16,cyan)
        rect(8,14,16,8,ocean)
    elif name=="vest":
        poly([(6,5),(11,5),(16,13),(20,5),(26,5),(28,27),(4,27)],warm)
        rect(6,18,20,4,lit)
        rect(15,13,2,15,navy)
    elif name=="chopper":
        rect(8,6,21,2,navy)
        rect(17,7,3,7,steel)
        oval(10,11,19,12,ocean)
        rect(20,13,7,5,cyan)
        line([(4,10),(6,15),(14,17)],warm,3)
        line([(16,21),(16,25),(26,25)],navy,3)
    else:
        rect(8,6,16,22,navy)
        rect(11,8,10,17,chrome)
        rect(12,3,8,7,cyan)
        for y in (13,17,21):rect(12,y,7,2,ocean)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["pulsegrid."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["city","emergency","hospital",name],
        theme=["city","emergency"], file=f"portable/pulsegrid/{name}.png",
        preview=f"portable/pulsegrid/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pulsegrid.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flash=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    alert(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'ambulance.png').tobytes()
    unique.add(cell.tobytes())
    flash.paste(cell,(32*frame,0))
assert len(unique)==8
flash.save(out/"flash.png")
records["pulsegrid.ambulance"]["animations"]={"alert":dict(file="portable/pulsegrid/flash.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"pulsegrid.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Emergency Department Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pulsegrid-v0.1.0-contact-sheet.png")

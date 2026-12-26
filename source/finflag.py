"""Draw sixteen finflag sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/finflag")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["captain","puffer","hammer","sword","angler","angel","sloop","chest","map","spyglass","hook","pearl","helm","anchor","loot","pennant"]):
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
    ocean,night,foam,coral,gilt,oak,lav="#12aaaa","#252141","#ffffcf","#fc474d","#ffba33","#995634","#7b54cb"
    def wave(f):
        x=[0,1,2,1,0,-1,-2,-1][f]
        y=[0,4,8,10,11,10,8,4][f]
        for a in (9,17):rect(a,23,6,5,oak)
        oval(6,8,20,18,lav)
        poly([(21,16),(27+x,17-y),(26+x,22-y),(21,21)],lav)
        poly([(9,14),(3,19),(4,22),(10,20)],lav)
        for a in (10,17):
            oval(a,13,5,6,foam)
            rect(a+1,15,2,3,night)
        rect(13,20,6,2,night)
        rect(5,9,22,3,night)
        oval(9,4,14,8,night)
        rect(14,6,4,4,gilt)
    if name=="captain":wave(0)
    elif name in ("puffer","hammer","sword","angler","angel"):
        c={"hammer":lav,"sword":ocean,"puffer":gilt,"angler":night,"angel":pink}[name]
        oval(6,9,20,18,c)
        if name=="puffer":
            for x in (3,24):
                for y in (11,16,21):rect(x,y,5,2,gilt)
            rect(8,8,16,4,coral)
        elif name=="hammer":
            rect(3,11,26,8,c)
            poly([(12,10),(19,4),(19,12)],ocean)
        elif name=="sword":
            poly([(2,23),(12,16),(14,20)],teal)
            rect(10,6,12,6,foam)
        elif name=="angler":
            line([(16,11),(16,5),(25,5),(25,10)],night)
            oval(22,8,7,7,gilt)
        else:
            poly([(9,13),(3,4),(5,23)],c)
            poly([(20,18),(28,11),(26,26)],c)
            rect(11,9,10,3,coral)
        for a in ((4,23) if name=="hammer" else (10,17)):
            oval(a,13,5,5,foam)
            rect(a+1,14,2,3,night)
        rect(14,21,4,2,coral)
    elif name=="sloop":
        rect(15,4,2,19,oak)
        poly([(13,5),(4,19),(13,19)],coral)
        poly([(18,6),(27,19),(18,19)],foam)
        poly([(3,21),(29,21),(22,27),(9,27)],oak)
    elif name=="chest":
        oval(5,5,22,17,oak)
        rect(5,12,22,14,wood)
        rect(5,15,22,3,gilt)
        rect(13,14,6,7,night)
    elif name=="map":
        rect(4,6,24,20,cream)
        oval(6,10,13,11,teal)
        line([(18,10),(25,18)],coral,3)
        line([(25,10),(18,18)],coral,3)
    elif name=="spyglass":
        line([(6,24),(23,7)],oak,6)
        line([(15,15),(23,7)],gilt,9)
        line([(19,3),(28,12)],ocean,3)
    elif name=="hook":
        oval(5,10,20,19,lav)
        draw.rectangle((9,11,20,24),fill=(0,0,0,0))
        draw.rectangle((17,8,26,16),fill=(0,0,0,0))
        rect(6,5,6,13,lav)
        rect(4,4,11,5,gilt)
    elif name=="pearl":
        oval(5,4,22,21,pink)
        oval(9,10,14,14,foam)
        oval(3,20,26,8,lav)
    elif name=="helm":
        oval(5,5,22,22,oak)
        draw.ellipse((9,9,22,22),fill=(0,0,0,0))
        for a,b in [((3,16),(28,16)),((16,3),(16,28)),((7,7),(25,25)),((25,7),(7,25))]:line([a,b],wood)
        oval(13,13,7,7,gilt)
    elif name=="anchor":
        rect(14,5,4,21,lav)
        rect(7,10,18,3,lav)
        line([(4,17),(9,23),(16,27),(23,23),(28,17)],lav,3)
        oval(12,3,8,7,gilt)
    elif name=="loot":
        for j in range(4):oval(4,21-4*j,14,7,gilt if j%2 else wood)
        oval(14,12,14,14,sun)
        rect(20,15,3,8,wood)
    else:
        rect(5,4,3,24,oak)
        poly([(8,5),(28,5),(22,12),(28,19),(8,19)],night)
        oval(11,8,9,7,foam)
        for a in (13,17):rect(a,11,2,2,night)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["finflag."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["pirate","fish","skiff",name],
        theme=["pirate","fish"], file=f"portable/finflag/{name}.png",
        preview=f"portable/finflag/{name}.png", version="0.1.0", style="pixel-art",
        source="source/finflag.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




salute=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    wave(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'captain.png').tobytes()
    unique.add(cell.tobytes())
    salute.paste(cell,(32*frame,0))
assert len(unique)==8
salute.save(out/"salute.png")
records["finflag.captain"]["animations"]={"wave":dict(file="portable/finflag/salute.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"finflag.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Pirate Fish Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"finflag-v0.1.0-contact-sheet.png")

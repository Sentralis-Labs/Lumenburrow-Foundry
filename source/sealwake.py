"""Draw sixteen sealwake sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/sealwake")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["seal","pup","bask","lookout","wave","flippers","spire","arch","ridge","landing","cave","drift","herring","ice","whisker","splash"]):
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
    sea,foam,ice,slate,night,fur,fish="#206892","#e1ffff","#72d5ee","#667da2","#203354","#b5cce3","#fd6b50"
    def water():
        rect(3,22,26,6,sea);rect(3,22,9,2,ice);rect(19,22,10,2,foam)
    def plunge(f):
        h=[10,8,6,7,10,14,17,15][f]
        u=[15,16,17,19,20,21,19,16][f]
        oval(5,h+4,18,9,slate)
        oval(u-4,h,10,10,fur);rect(u+2,h+3,2,2,night)
        rect(u+5,h+6,3,2,night)
        poly([(14,h+7),(6,h+10),(11,h+11)],night)
        for i in range(3):rect(3+i*2,21-(i+f)%4,2,2,ice)
        water()
    def face(u,v,c):
        oval(u-7,v-6,15,14,c)
        for s in (-1,1):rect(u+s*4,v-1,2,2,night)
        oval(u-4,v+1,10,5,foam);rect(u,v+2,2,2,night)
    def floe():
        poly([(3,18),(16,14),(28,17),(24,25),(8,25)],sea)
        oval(3,14,26,8,ice);oval(4,13,24,7,foam)
    def peak(u,v,w):
        poly([(u-w,17),(u,v),(u+w,18)],ice)
        poly([(u-w,17),(u,v),(u-1,19)],slate)
        poly([(u-3,v+5),(u,v),(u+3,v+5)],foam)
    if name=="seal":plunge(0)
    elif name=="pup":
        oval(4,15,24,11,fur);face(13,12,foam)
        oval(5,20,8,6,slate)
    elif name=="bask":
        oval(4,13,23,12,slate)
        face(12,13,fur)
        for x in (15,19,23):rect(x,20,2,2,night)
    elif name=="lookout":
        oval(8,9,16,19,slate);face(16,10,fur)
        for x in (5,21):oval(x,20,7,7,night)
    elif name=="wave":
        oval(6,14,17,13,sea);face(13,12,ice)
        line([(20,21),(26,10)],slate,4)
    elif name=="flippers":
        for s in (-1,1):poly([(16,22),(16+11*s,6),(16+10*s,16)],slate)
        rect(13,16,6,8,sea);water()
    elif name=="spire":
        floe();peak(16,3,8);peak(23,10,5)
    elif name=="arch":
        floe()
        for u in (5,21):rect(u,8,6,11,slate)
        rect(5,6,22,5,ice);rect(6,5,20,2,foam)
        for u in (11,15,19):poly([(u,10),(u+1,15),(u+3,10)],ice)
    elif name=="ridge":
        floe()
        for j in range(4):peak(7+6*j,6+j%2*4,4)
    elif name=="landing":
        floe()
        for j in range(3):
            rect(10+j,18+j*3,13-2*j,3,slate)
            rect(10+j,18+j*3,13-2*j,1,foam)
    elif name=="cave":
        oval(3,5,26,22,ice);oval(8,10,16,17,night)
        rect(6,23,20,4,foam)
    elif name=="drift":
        floe()
        for j in (6,14,21):oval(j,10+j%4,5,5,fur)
    elif name=="herring":
        poly([(3,8),(13,16),(3,23)],fish);oval(9,10,20,13,sea)
        rect(23,14,2,2,foam);rect(12,17,7,2,ice)
    elif name=="ice":
        for j in range(3):
            u=7+j*9
            poly([(u-4,11),(u,26-j*3),(u+4,11)],ice)
        rect(3,7,26,5,slate)
    elif name=="whisker":
        face(15,13,slate)
        for s in (-1,1):
            for j in (0,4):line([(16+3*s,16),(16+12*s,14+j)],night,1)
    else:
        for j in range(5):
            u=6+5*j
            line([(u,21),(u,8+j%2*6)],ice)
            oval(u-1,5+j%2*6,3,3,foam)
        water()
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["sealwake."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["polar","coast","seal",name],
        theme=["polar","coast"], file=f"portable/sealwake/{name}.png",
        preview=f"portable/sealwake/{name}.png", version="0.1.0", style="pixel-art",
        source="source/sealwake.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




diving=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    plunge(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'seal.png').tobytes()
    unique.add(cell.tobytes())
    diving.paste(cell,(32*frame,0))
assert len(unique)==8
diving.save(out/"diving.png")
records["sealwake.seal"]["animations"]={"plunge":dict(file="portable/sealwake/diving.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"sealwake.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Iceberg Coast Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"sealwake-v0.1.0-contact-sheet.png")

"""Draw sixteen racedash sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/racedash")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["dragon","fin","sprout","crown","bolt","ring","flags","timer","start","boost","wind","cup","medal","map","tunnel","star"]):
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
    navy,orchid,aqua,lemon,berryred,white="#251e50","#8a45cc","#18c6b0","#ffce31","#e83668","#f2fffd"
    def fly(f):
        y=[1,0,-1,-2,-1,0,1,2][f]
        h=[4,6,12,17,23,20,13,7][f]
        poly([(4,14+y),(14,13+y),(24,15+y),(14,22+y),(6,19+y),(3,23+y)],berryred)
        poly([(10,16+y),(6,h),(16,h+3),(17,17+y)],orchid)
        line([(11,17+y),(8,h+2),(15,h+4)],lemon)
        oval(15,8+y,12,12,berryred)
        poly([(16,10+y),(14,5+y),(22,10+y)],lemon)
        rect(21,11+y,4,4,white)
        rect(23,12+y,2,3,navy)
        rect(22,16+y,7,4,lemon)
    if name=="dragon": fly(0)
    elif name=="fin":
        oval(9,7,19,18,orchid)
        for y in (4,10,16):poly([(4,y),(17,y+5),(13,y+9)],aqua)
        rect(17,13,5,5,lemon)
        rect(20,19,9,4,pink)
    elif name=="sprout":
        oval(5,9,22,18,moss)
        for x in (6,16):oval(x,3,10,10,sage)
        for x in (10,19):rect(x,15,3,4,navy)
        oval(12,21,8,6,lemon)
    elif name=="crown":
        oval(7,9,18,18,orchid)
        poly([(6,3),(12,8),(16,3),(21,8),(26,3),(23,13),(9,13)],lemon)
        for x in (10,19):rect(x,15,4,5,white)
    elif name=="bolt":
        poly([(19,2),(6,17),(14,17),(10,29),(26,11),(18,11)],lemon)
        line([(12,15),(17,15),(14,22)],wood,2)
    elif name=="ring":
        draw.ellipse((3,3,28,28),outline=orchid,width=5)
        draw.arc((5,5,26,26),180,350,fill=lemon,width=3)
    elif name=="flags":
        rect(5,3,3,26,navy)
        for i in range(5):
            for j in range(3):rect(8+i*4,4+4*j,4,4,navy if (i+j)%2 else white)
    elif name=="timer":
        rect(12,2,8,6,navy)
        oval(4,6,24,24,orchid)
        oval(8,9,16,17,white)
        line([(16,11),(16,18),(22,21)],navy)
    elif name=="start":
        rect(3,7,26,17,orchid)
        for x,c in ((5,berryred),(13,lemon),(21,aqua)):oval(x,12,6,7,c)
    elif name=="boost":
        for i,c in enumerate((aqua,lemon,berryred)):line([(5,13+7*i),(16,5+7*i),(26,13+7*i)],c,4)
    elif name=="wind":
        rect(5,4,3,25,white)
        for i in range(5): rect(8+4*i,5+i,4,11-i,berryred if i%2 else lemon)
    elif name=="cup":
        draw.ellipse((3,6,28,18),outline=lemon,width=3)
        poly([(7,5),(24,5),(19,19),(12,19)],lemon)
        rect(14,18,4,9,lemon)
        rect(8,25,16,4,orchid)
    elif name=="medal":
        for x in (7,19):rect(x,3,6,13,berryred)
        oval(6,10,20,19,lemon)
        rect(14,14,4,11,orchid)
    elif name=="map":
        rect(3,5,26,22,aqua)
        line([(6,20),(12,11),(19,17),(25,9)],navy,3)
        for x,y in ((6,20),(12,11),(19,17),(25,9)):oval(x-2,y-2,5,5,lemon)
    elif name=="tunnel":
        oval(3,4,26,24,orchid)
        oval(7,8,18,16,navy)
        poly([(10,20),(16,11),(22,20)],aqua)
    else:
        oval(4,4,24,24,navy)
        poly([(16,6),(20,13),(26,16),(20,19),(16,26),(12,19),(6,16),(12,13)],lemon)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["racedash."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["cartoon","dragon","racing",name],
        theme=["cartoon","dragon"], file=f"portable/racedash/{name}.png",
        preview=f"portable/racedash/{name}.png", version="0.1.0", style="pixel-art",
        source="source/racedash.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




race=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    fly(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'dragon.png').tobytes()
    unique.add(cell.tobytes())
    race.paste(cell,(32*frame,0))
assert len(unique)==8
race.save(out/"race.png")
records["racedash.dragon"]["animations"]={"fly":dict(file="portable/racedash/race.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"racedash.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Dragon Race Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"racedash-v0.1.0-contact-sheet.png")

"""Draw sixteen nightkey sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/nightkey")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["vacancy","key","hanger","bell","ice","linen","cup","soap","dryer","phone","radio","suitcase","pool","shower","parking","exit"]):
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
    navy,sea,mint,foam,coral,wine="#21213a","#207b82","#5dc3b0","#a2e5cb","#ff765d","#96284b"
    def flash(f):
        rect(14,15,4,14,mint)
        rect(3,4,26,15,wine)
        rect(4,5,24,13,red)
        line([(8,15),(8,8),(15,14),(23,8),(23,15)],cream,3)
        rect(6,20,20,6,navy)
        for i in range(8):
            rect(8+2*i,22,2,2,[cream,sun,coral,wine,wine,wine,wine,wine][(f-i)%8])
    if name=="vacancy": flash(0)
    elif name=="key":
        oval(3,3,15,15,sun)
        oval(6,6,7,7,navy)
        line([(14,14),(27,27)],sun,5)
        for x in (20,25): line([(x,x),(x+3,x-4)],sun,3)
    elif name=="hanger":
        oval(9,3,14,14,coral)
        oval(12,6,8,8,navy)
        rect(18,8,6,4,navy)
        rect(9,14,14,15,red)
        rect(12,17,8,3,cream)
        rect(12,22,5,2,cream)
    elif name=="bell":
        rect(14,6,4,7,wood)
        rect(11,5,10,3,sun)
        oval(6,10,20,19,sun)
        rect(4,20,24,9,navy)
        rect(4,21,24,3,soil)
        rect(10,14,4,3,cream)
    elif name=="ice":
        rect(6,12,20,16,sea)
        for x,y in ((6,6),(17,4),(13,9)):
            rect(x,y,9,9,foam)
            rect(x+1,y+1,5,2,cream)
        rect(5,14,22,4,mint)
        rect(9,19,3,7,foam)
    elif name=="linen":
        for i,c in enumerate((mint,cream,coral)):
            rect(4+i,19-7*i,24-2*i,7,c)
            rect(5+i,24-7*i,22-2*i,2,sea if i!=2 else wine)
            rect(9+i,19-7*i,2,5,navy)
    elif name=="cup":
        oval(16,13,13,11,coral)
        oval(19,16,7,5,navy)
        rect(5,11,16,15,coral)
        rect(7,12,12,3,soil)
        for x in (9,15): line([(x,9),(x+1,6),(x,3)],foam)
    elif name=="soap":
        oval(3,12,26,16,sea)
        oval(3,10,26,15,mint)
        oval(8,13,16,8,foam)
        for x,y in ((5,6),(12,3),(21,5)): oval(x,y,5,5,cream)
    elif name=="dryer":
        rect(10,13,6,15,red)
        oval(4,5,18,15,coral)
        rect(17,8,11,9,coral)
        rect(25,7,4,11,navy)
        for x in (8,12): rect(x,9,2,7,wine)
    elif name=="phone":
        rect(6,12,20,15,mint)
        oval(10,13,12,12,sea)
        oval(13,16,6,6,foam)
        rect(4,5,24,5,sea)
        for x in (3,22): rect(x,7,7,8,navy)
    elif name=="radio":
        rect(3,8,26,17,coral)
        rect(6,11,20,6,navy)
        for x in (8,11,16,19): rect(x,12,2,4,mint)
        for x in (6,12,18): rect(x,19,4,2,cream)
    elif name=="suitcase":
        rect(11,4,10,8,wood)
        rect(13,6,6,5,navy)
        rect(3,9,26,18,soil)
        for x in (7,22):
            rect(x,9,3,18,wood)
            rect(x-1,15,5,4,sun)
        rect(12,12,6,5,mint)
    elif name=="pool":
        for y in (18,23): line([(3,y),(9,y+3),(16,y),(22,y+3),(28,y)],mint,3)
        for x in (6,19): line([(x,10),(x,6),(x+5,6),(x+5,21)],sea,3)
        for y in (11,16): rect(11,y,14,2,foam)
    elif name=="shower":
        line([(5,27),(5,6),(18,6),(18,11)],mint,4)
        oval(11,9,15,8,sea)
        for x in (13,18,23):
            for y in (18,24): rect(x,y,2,4,foam)
    elif name=="parking":
        rect(14,18,4,11,navy)
        rect(6,3,20,20,sea)
        rect(11,6,4,14,cream)
        rect(14,6,7,9,cream)
        rect(14,9,4,3,sea)
    else:
        rect(3,7,26,18,wine)
        rect(5,9,22,14,coral)
        line([(8,16),(24,16)],cream,3)
        line([(18,11),(24,16),(18,21)],cream,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["nightkey."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["roadside","motel","lodging",name],
        theme=["roadside","motel"], file=f"portable/nightkey/{name}.png",
        preview=f"portable/nightkey/{name}.png", version="0.1.0", style="pixel-art",
        source="source/nightkey.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




blink=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    flash(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'vacancy.png').tobytes()
    unique.add(cell.tobytes())
    blink.paste(cell,(32*frame,0))
assert len(unique)==8
blink.save(out/"blink.png")
records["nightkey.vacancy"]["animations"]={"flash":dict(file="portable/nightkey/blink.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"nightkey.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Roadside Motel Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"nightkey-v0.1.0-contact-sheet.png")

"""Draw sixteen sortables sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/sortables")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["returner","bottle","tin","carton","paper","jar","battery","phone","cord","shirt","board","tub","wrap","crate","voucher","bulb"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    coal,steel,gray,paper,leaf,lime,amber,rust,blue,foam,violet="#19253a","#375678","#8ca6b7","#f4f4e3","#137565","#86da53","#ffba35","#de5736","#2867c5","#90f0df","#8c579f"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def can(x,y,w,h,c):
        rect(x,y,w,h,c)
        rect(x+2,y,2,h,foam)
        for k in (y,y+h-2): rect(x-1,k,w+2,2,gray)
    def returner(f):
        rect(13,4,15,24,steel)
        rect(15,5,11,21,leaf)
        rect(14,10,10,9,coal)
        rect(17,6,7,2,lime if f>=5 else amber)
        rect(17,21,7,2,coal)
        if f<6:
            housing=cell.copy()
            x=3+f*3
            rect(x,12,8,5,foam)
            rect(x+6,13,5,3,leaf)
            rect(x+3,12,3,5,blue)
            rect(x+10,12,2,5,amber)
            cell.paste(housing.crop((21,10,32,17)),(21,10))
        if f>=5:
            rect(18,22,5,f-3,paper)
            rect(19,23,3,1,gray)
        rect(3,17,18,2,gray)
        rect(14,26,14,2,coal)
    if name=="returner":
        returner(0)
    elif name=="bottle":
        rect(13,4,6,9,leaf)
        rect(12,4,8,3,amber)
        oval(8,10,16,11,leaf)
        rect(8,15,16,12,leaf)
        rect(8,16,16,7,paper)
        rect(11,12,2,13,foam)
        rect(15,18,6,3,lime)
    elif name=="tin":
        can(8,8,15,19,blue)
        oval(7,4,17,8,gray)
        oval(9,5,12,5,coal)
        rect(14,5,5,2,paper)
        line([(14,21),(18,15),(21,20)],amber,3)
    elif name=="carton":
        rect(8,10,16,17,blue)
        poly([(8,10),(14,4),(22,4),(24,10)],foam)
        rect(11,4,9,2,steel)
        rect(18,11,6,16,steel)
        rect(8,17,10,5,paper)
        rect(11,15,4,4,amber)
    elif name=="paper":
        for i in range(3):
            x=5+i*2
            y=11-i*3
            rect(x,y,18,16,steel)
            rect(x,y,17,14,paper)
            rect(x+2,y+2,11,2,blue)
            for j in range(3): rect(x+2,y+6+j*2,10,1,gray)
        rect(15,5,2,22,rust)
    elif name=="jar":
        oval(6,8,20,19,teal)
        rect(6,13,20,11,teal)
        rect(8,14,16,8,foam)
        rect(11,9,2,14,paper)
        rect(7,6,18,5,amber)
        rect(7,9,18,2,rust)
    elif name=="battery":
        for x,y in ((6,9),(17,5)):
            rect(x+2,y-2,4,3,gray)
            rect(x,y,8,27-y,coal)
            rect(x,y,8,7,amber)
            rect(x+3,y+1,2,5,coal)
            rect(x+1,y+3,6,1,coal)
            rect(x+2,23,4,1,paper)
    elif name=="phone":
        rect(8,3,16,25,coal)
        rect(10,6,12,17,blue)
        rect(14,24,4,2,paper)
        line([(21,9),(15,13),(18,17),(12,20)],foam,1)
        rect(11,7,4,2,sky)
    elif name=="cord":
        for i in range(2):
            draw.ellipse((5,7+i*4,23,20+i*4),outline=amber,width=3)
        line([(22,16),(25,16),(25,7)],rust,3)
        rect(22,6,6,6,steel)
        for x in (23,26): rect(x,3,1,4,gray)
        rect(4,14,6,6,steel)
    elif name=="shirt":
        poly([(11,6),(20,6),(28,11),(24,17),(21,15),(21,27),(10,27),(10,15),(7,17),(3,11)],violet)
        rect(13,6,6,4,paper)
        rect(10,19,12,3,amber)
        rect(11,11,2,6,foam)
    elif name=="board":
        rect(5,5,22,21,leaf)
        for x in (7,11,15,19,23):
            rect(x,23,2,5,amber)
            rect(x,8,2,10,lime)
        rect(10,10,12,10,coal)
        rect(13,12,6,5,steel)
        for x in (7,21): rect(x,6,3,3,paper)
    elif name=="tub":
        poly([(5,10),(26,10),(23,26),(8,26)],blue)
        rect(4,8,24,5,sky)
        rect(5,7,22,2,steel)
        rect(11,16,9,6,paper)
        rect(12,17,4,3,leaf)
    elif name=="wrap":
        poly([(6,7),(10,12),(13,5),(20,7),(22,11),(26,8),(23,22),(17,26),(8,24)],gray)
        line([(7,8),(14,15),(9,21),(18,23),(23,13)],paper)
        line([(15,7),(20,11),(17,18)],foam)
    elif name=="crate":
        rect(4,9,24,17,rust)
        rect(3,8,26,4,amber)
        for j in range(2):
            for i in range(4): rect(6+i*5,14+j*5,3,4,coal)
        rect(12,9,8,2,coal)
    elif name=="voucher":
        rect(8,4,16,21,steel)
        rect(9,5,14,20,paper)
        rect(11,7,10,4,leaf)
        for i in range(5): rect(11+2*i,17,1,5,coal)
        for i in range(4): rect(9+4*i,25,2,2,gray)
    elif name=="bulb":
        oval(7,4,18,17,amber)
        oval(9,5,14,12,paper)
        for j in range(3): rect(11+j,19+j*3,10-2*j,3,gray if j%2 else coal)
        line([(12,12),(16,17),(20,12)],rust)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["sortables."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["recycling","sorting","materials",name],
        theme=["urban","modern"], file=f"portable/sortables/{name}.png",
        preview=f"portable/sortables/{name}.png", version="0.1.0", style="pixel-art",
        source="source/sortables.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




intake=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    returner(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    assert cell.crop((14,26,28,28)).tobytes()==Image.open(out/"returner.png").crop((14,26,28,28)).tobytes()
    assert cell.crop((21,10,32,17)).tobytes()==Image.open(out/"returner.png").crop((21,10,32,17)).tobytes()
    assert (cell.getpixel((18,23))[:3]==(244,244,227))==(frame>=5)
    unique.add(cell.tobytes())
    intake.paste(cell,(32*frame,0))
assert len(unique)==8
intake.save(out/"intake.png")
records["sortables.returner"]["animations"]={"deposit":dict(file="portable/sortables/intake.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"sortables.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Urban Recycling Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"sortables-v0.1.0-contact-sheet.png")

"""Draw sixteen moontide sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/moontide")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["lotus","pole","moon","arch","hare","owl","sun","carp","dumplings","noodles","sweets","tea","drum","bells","fan","boat"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    dusk,navy,carmine,coral,amber,cream,jade,mint,lilac,plum="#39334e","#211f3f","#b13756","#f36457","#ffaf3d","#fff4ad","#198081","#70e4c9","#d490dd","#774283"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def dot(x,y,r,c):
        oval(x-r,y-r,2*r+1,2*r+1,c)
    def frame(c):
        rect(5,8,3,20,wood);rect(24,8,3,20,wood)
        rect(4,18,24,9,dusk);rect(3,17,26,4,wood)
        poly([(3,13),(6,4),(25,4),(28,13)],c)
        rect(3,11,26,3,navy)
        for k in range(5):
            rect(4+k*5,11,4,4,amber if k%2 else c)
    if name=="lotus":
        oval(3,19,26,9,jade)
        for x in [6,25,11,20,16]:
            y=7+abs(x-16)
            poly([(16,25),(x-3,y+4),(x,y),(x+3,y+3)],coral if x in (11,20) else lilac)
        dot(16,18,4,amber);dot(16,17,2,cream)
    elif name=="pole":
        rect(13,3,5,24,wood);rect(9,25,13,3,dusk)
        rect(4,5,24,3,amber)
        for x in (8,23):
            rect(x-1,7,2,15,coral)
            oval(x-5,9,11,11,carmine);oval(x-3,10,7,9,coral)
            rect(x-1,12,3,5,cream)
    elif name=="moon":
        rect(13,15,6,11,plum);rect(7,25,18,3,jade)
        dot(15,13,10,amber);dot(18,11,8,navy)
        line([(18,6),(18,15)],cream,1);line([(14,11),(22,11)],cream,1)
    elif name=="arch":
        for x in (6,23):
            rect(x,7,3,21,carmine);rect(x-1,24,5,4,amber)
        poly([(2,4),(15,7),(29,4),(26,10),(5,10)],jade)
        rect(4,10,24,2,amber);rect(12,7,8,8,coral);dot(16,11,2,cream)
    elif name=="hare":
        for x in (10,21):
            oval(x-3,3,7,16,plum);rect(x-1,6,3,7,coral)
        oval(6,12,20,16,lilac)
        for x in (11,20):
            dot(x,19,2,navy)
        rect(14,22,4,2,carmine)
    elif name=="owl":
        poly([(4,6),(16,10),(27,6),(25,21),(16,28),(6,21)],jade)
        for x in (11,20):
            dot(x,15,5,amber);dot(x,15,3,navy);dot(x-1,14,1,cream)
        poly([(13,20),(18,20),(16,25)],coral)
    elif name=="sun":
        for x,y in [(16,5),(16,25),(5,15),(26,15),(8,8),(8,23),(23,8),(23,23)]:
            dot(x,y,2,carmine)
        dot(16,15,10,amber);dot(16,15,7,coral)
        line([(11,14),(14,16)],navy);line([(18,16),(21,14)],navy);dot(16,20,1,cream)
    elif name=="carp":
        poly([(10,19),(5,28),(16,25),(26,28),(21,19)],carmine)
        oval(6,4,20,20,coral);rect(7,14,18,4,amber)
        for x in (10,21):
            dot(x,10,2,navy)
        rect(13,6,6,2,amber);rect(13,15,6,2,carmine)
    elif name=="dumplings":
        frame(jade);rect(6,18,20,6,teal)
        for x in [9,16,23]:
            dot(x,18,3,cream);rect(x-1,16,2,2,amber)
    elif name=="noodles":
        frame(carmine);oval(8,16,16,10,coral);oval(8,16,16,5,cream)
        line([(18,18),(24,9)],dusk,1);line([(16,18),(19,9)],dusk,1)
    elif name=="sweets":
        rect(4,17,24,9,plum);rect(4,16,24,3,amber)
        for x in (8,16,24):
            dot(x,26,2,navy);rect(x,4,1,12,wood)
            for y,c in [(6,coral),(10,lilac),(14,mint)]:
                dot(x,y,3,c)
        rect(11,21,10,2,cream)
    elif name=="tea":
        rect(4,20,24,8,wood);rect(3,19,26,3,amber)
        oval(6,7,16,13,jade);rect(9,6,10,4,mint);dot(14,5,2,coral)
        poly([(18,12),(26,8),(27,10),(21,17)],mint)
        oval(20,17,8,5,lilac)
    elif name=="drum":
        rect(8,17,3,11,wood);rect(21,17,3,11,wood)
        rect(5,10,22,12,carmine);oval(5,5,22,11,amber);oval(7,6,18,8,cream)
        for x in range(7,26,4):
            dot(x,18,1,amber)
        line([(8,4),(14,11)],wood);line([(24,4),(18,11)],wood)
    elif name=="bells":
        rect(14,4,4,24,wood);rect(7,25,18,3,plum)
        for x,y in [(9,10),(22,16)]:
            rect(x-3,y-4,7,9,amber);rect(x-5,y+3,11,3,coral);dot(x,y+7,2,plum)
            line([(x,y-4),(16,y-5)],mint)
    elif name=="fan":
        poly([(15,26),(3,12),(9,6),(16,4),(23,6),(28,12),(17,26)],coral)
        for x in [5,10,16,22,27]:
            line([(16,24),(x,8+abs(x-16)//2)],cream,1)
        rect(14,22,4,6,amber);dot(16,23,1,plum)
    elif name=="boat":
        poly([(3,17),(9,20),(23,20),(28,16),(24,24),(16,28),(7,24)],jade)
        rect(9,21,14,2,mint);rect(15,4,2,17,wood)
        poly([(18,5),(26,14),(18,15)],coral)
        rect(7,12,6,8,amber);rect(9,14,2,4,carmine)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["moontide."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["festival","scenery","overhead",name],
        theme=["fantasy","village"], file=f"portable/moontide/{name}.png",
        preview=f"portable/moontide/{name}.png", version="0.1.0", style="pixel-art",
        source="source/moontide.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"moontide.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Moontide   /   Lantern festival     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"moontide-v0.1.0-contact-sheet.png")

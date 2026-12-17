"""Draw sixteen duskcap sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/duskcap")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["bonnet","bells","cup","lattice","puff","lanterns","spindle","colony","stump","log","fan","roots","vein","spire","silt","nursery"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    bark,loam,iris,plum,sea,mint,star,sun,rust,cap,night="#553448","#875055","#6552ac","#993d7e","#278d87","#60dca9","#ffe2b4","#ffb742","#c84b3c","#ff7355","#30264e"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def dot(x,y,r,c):
        oval(x-r,y-r,r*2+1,r*2+1,c)
    def foot():
        oval(5,23,22,5,night);oval(9,22,14,4,sea)
    def fleck(x,y,c):
        rect(x-2,y,5,1,c);rect(x,y-2,1,5,c)
    if name=="bonnet":
        foot()
        poly([(10,26),(15,12),(19,12),(21,26)],star)
        oval(5,10,22,8,plum);poly([(4,13),(12,5),(20,5),(28,13)],cap)
        dot(12,10,2,star);dot(19,8,1,sun);rect(21,11,3,2,star)
    elif name=="bells":
        foot()
        for x,y in [(9,10),(17,5),(23,13)]:
            line([(16,25),(x,y+3)],iris,3)
            poly([(x-5,y+7),(x-2,y),(x+2,y),(x+4,y+7)],sea)
            rect(x-4,y+6,9,2,mint);rect(x-1,y,2,4,star)
    elif name=="cup":
        foot();rect(13,14,6,11,star)
        poly([(4,8),(28,8),(24,16),(17,20),(8,17)],rust)
        oval(4,5,25,9,sun);oval(6,6,21,6,bark);rect(11,8,8,2,cap)
    elif name=="lattice":
        foot();rect(13,16,6,9,mint);oval(8,3,16,18,cap)
        for j in range(3):
            for k in range(2+j%2):
                dot(13+5*k-2*(j%2),7+5*j,2,night)
        rect(10,19,12,2,iris)
    elif name=="puff":
        foot();dot(15,18,9,iris);dot(13,16,6,plum)
        oval(11,8,9,5,night);rect(13,9,5,1,mint)
        for x,y in [(8,7),(16,4),(24,9)]:
            fleck(x,y,rust)
    elif name=="lanterns":
        foot()
        for s in (-1,1):
            x=16+8*s
            line([(16,24),(16,11),(x,7),(x,14)],sea,3)
            oval(x-4,11,9,11,plum);oval(x-3,13,7,7,sun);rect(x-1,15,2,3,star)
    elif name=="spindle":
        foot()
        for x,y in [(8,13),(15,4),(23,9)]:
            line([(16,25),(x,y+5)],sea)
            poly([(x-3,y+5),(x,y),(x+3,y+5),(x,y+11)],mint)
            rect(x,y+3,1,5,star)
    elif name=="colony":
        foot()
        for x,y in [(7,18),(13,12),(20,16),(25,19),(14,21)]:
            dot(x,y,4,night);dot(x,y-1,3,sea);rect(x-1,y-3,2,2,mint)
    elif name=="stump":
        poly([(4,27),(9,19),(8,10),(18,6),(24,10),(22,21),(28,27)],bark)
        oval(8,6,17,8,loam);oval(11,7,11,5,night)
        for x,y in [(9,15),(22,12),(18,20)]:
            oval(x-4,y,9,5,rust);rect(x-3,y,7,2,sun)
    elif name=="log":
        poly([(4,19),(20,9),(27,11),(27,18),(12,27),(5,26)],bark)
        line([(11,17),(22,11),(26,12)],loam,3)
        dot(9,22,5,loam);dot(9,22,3,night)
        line([(17,15),(15,10),(19,6)],sea,3);dot(19,6,2,mint)
    elif name=="fan":
        rect(13,11,7,17,bark)
        for x,y in [(15,18),(19,11),(11,5)]:
            oval(x-8,y,17,8,night);oval(x-8,y,17,6,plum);rect(x-6,y+2,12,2,cap)
    elif name=="roots":
        for x,y in [(4,24),(11,26),(21,25),(27,22)]:
            line([(15,12),(x,19),(x-1, y)],loam,3)
            dot(x,y,1,mint)
        poly([(10,5),(21,8),(19,17),(12,16)],bark)
        line([(10,6),(14,10),(15,7),(21,9)],sun)
    elif name=="vein":
        oval(3,14,26,14,night);oval(6,12,20,11,loam)
        line([(6,19),(14,16),(12,21),(23,18)],sun)
        rect(20,14,3,2,star)
    elif name=="spire":
        foot()
        poly([(7,23),(11,10),(16,4),(24,20),(21,24)],iris)
        poly([(15,23),(16,4),(24,20),(21,24)],plum)
        line([(10,18),(15,9),(16,16)],mint)
        fleck(23,9,rust)
    elif name=="silt":
        oval(4,18,24,10,bark);oval(4,16,24,9,loam)
        for j in range(4):
            x=8+j*5
            line([(x,22),(x+2,19),(x,12+j%2*3)],sea)
            rect(x-2,11+j%2*3,4,3,mint)
    elif name=="nursery":
        rect(5,16,22,11,bark);rect(4,15,24,4,loam)
        for x,y in [(9,11),(16,6),(22,10)]:
            rect(x-1,y,3,17-y,sea);oval(x-4,y-3,9,6,cap)
        rect(8,22,16,2,sun)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["duskcap."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["fungi","cavern","scenery",name],
        theme=["fantasy","underground"], file=f"portable/duskcap/{name}.png",
        preview=f"portable/duskcap/{name}.png", version="0.1.0", style="pixel-art",
        source="source/duskcap.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"duskcap.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Duskcap   /   Mushroom garden     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"duskcap-v0.1.0-contact-sheet.png")

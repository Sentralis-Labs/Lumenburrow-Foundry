"""Draw sixteen goldleaf glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/goldleaf")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["uncial","verso","vine","motif","folio","leaf","shell","lapis","muller","binder","inkhorn","quill","knife","brush","agate","palette"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    black,ink,navy,blue,ruby,red,leaf,jade,brown,amber,gold,ivory="#281b38","#48304f","#342974","#486dde","#872739","#e44338","#227057","#70b45c","#834232","#e79031","#f7c443","#ffecc2"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def dot(x,y,r,c):oval(x-r,y-r,r*2+1,r*2+1,c)
    def frame(c):
        rect(4,3,24,26,brown);rect(5,4,22,24,gold);rect(7,6,18,20,c)
        for x in [6,25]:
            for y in [5,26]:dot(x,y,2,amber);rect(x,y,1,1,ivory)
    if name=="uncial":
        frame(navy)
        line([(9,22),(15,9),(22,22)],gold,3)
        rect(10,16,11,2,ivory)
        dot(15,9,2,red)
        rect(8,21,5,2,ivory)
    elif name=="verso":
        frame(ruby)
        oval(11,9,12,14,gold)
        oval(13,11,7,10,ruby)
        rect(10,8,4,16,ivory)
        line([(13,21),(21,24)],jade)
        dot(21,23,2,leaf)
    elif name=="vine":
        line([(5,26),(10,18),(19,14),(23,6)],leaf)
        for x,y in [(11,19),(17,15),(22,9)]:
            poly([(x,y),(x-5,y-2),(x-6,y-6),(x-2,y-5)],jade)
            dot(x+2,y+2,2,ruby)
            rect(x+1,y+1,2,2,red)
        dot(24,5,2,gold)
    elif name=="motif":
        for x,y in [(16,8),(22,11),(24,18),(16,23),(8,18),(9,11)]:
            dot(x,y,5,ruby);dot(x,y,3,red)
        dot(16,15,6,gold);dot(16,15,3,navy);rect(14,13,2,2,ivory)
    elif name=="folio":
        rect(6,3,20,26,brown)
        rect(7,4,18,23,gold)
        rect(9,5,6,8,red)
        for y in range(6,25,3):rect(17 if y<14 else 9,y,6 if y<14 else 14,1,ink)
        rect(11,7,2,4,gold)
    elif name=="leaf":
        poly([(4,8),(20,3),(28,22),(10,28)],brown)
        poly([(5,8),(20,4),(27,21),(11,26)],gold)
        poly([(5,8),(20,4),(15,16)],amber)
        poly([(11,25),(15,16),(27,21)],amber)
    elif name=="shell":
        for j in range(5):
            x=7+4*j
            y=9+abs(j-2)*2
            dot(x,y,4,amber)
            line([(x,y),(16,25)],gold,5)
        oval(9,12,14,10,navy);oval(11,12,10,7,blue)
        rect(12,24,8,3,brown)
    elif name=="lapis":
        poly([(4,15),(10,6),(22,4),(28,17),(16,27),(7,25)],navy)
        poly([(4,15),(10,6),(22,4),(14,14)],blue)
        for x,y in [(10,12),(19,9),(12,22),(22,17)]:rect(x,y,3,2,gold)
    elif name=="muller":
        oval(3,16,26,12,leaf)
        oval(4,14,24,11,jade)
        poly([(9,20),(14,7),(18,7),(23,20)],amber)
        dot(16,8,5,brown);dot(15,6,3,navy)
        rect(12,16,2,4,ivory)
    elif name=="binder":
        rect(11,4,10,7,brown)
        oval(6,10,20,18,amber)
        oval(8,11,16,15,gold)
        rect(9,8,14,5,leaf)
        rect(11,16,3,6,ivory)
    elif name=="inkhorn":
        poly([(4,8),(26,8),(23,20),(14,27),(5,24),(13,20)],brown)
        oval(4,4,23,10,amber)
        oval(6,5,19,7,black)
        rect(10,7,6,2,navy)
        line([(13,17),(22,16)],gold)
    elif name=="quill":
        poly([(9,20),(11,9),(23,3),(28,4),(24,14),(16,19)],blue)
        poly([(9,20),(11,9),(23,3),(26,4)],jade)
        line([(4,27),(24,6)],gold)
        for i in range(3):line([(14+3*i,17-3*i),(18+3*i,17-3*i)],ivory,1)
    elif name=="knife":
        line([(5,26),(13,18)],brown,6)
        line([(9,14),(18,23)],gold,3)
        poly([(12,16),(17,20),(26,11),(28,3),(22,6)],ink)
        line([(17,18),(26,6)],blue)
    elif name=="brush":
        line([(5,26),(17,14)],ruby,5)
        line([(13,18),(19,12)],gold,5)
        poly([(17,10),(20,15),(26,11),(27,3),(22,7)],brown)
        rect(24,6,3,4,red)
    elif name=="agate":
        line([(5,26),(18,13)],brown,6)
        line([(15,16),(20,11)],amber,6)
        poly([(16,9),(21,14),(27,10),(27,4),(22,4)],leaf)
        line([(19,9),(24,6)],jade)
    else:
        rect(6,6,21,20,ink)
        rect(8,5,17,19,amber)
        for i,c in enumerate([blue,leaf,red,gold]):
            dot(12+i%2*8,10+i//2*9,4,brown)
            dot(12+i%2*8,10+i//2*9,3,c)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["goldleaf."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["manuscript","pigment","scribe",name],
        theme=["medieval","fantasy"], file=f"portable/goldleaf/{name}.png",
        preview=f"portable/goldleaf/{name}.png", version="0.1.0", style="pixel-art",
        source="source/goldleaf.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"goldleaf.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Goldleaf   /   Illumination     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"goldleaf-v0.1.0-contact-sheet.png")

"""Draw sixteen clayhive sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/clayhive")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["scout","soldier","courier","queen","honey","grub","nursery","heap","sap","arch","portal","rib","drop","jaws","cocoon","guard"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    black,inkred,blood,fire,rust,orange,gold,peach,butter,lime,leaf,fern,wing,clay,mud="#221a30","#9a5144","#a93f38","#99373a","#b75235","#e27a3e","#f3ab4a","#ffde81","#fff1be","#a4bf46","#58944d","#30624c","#84c6bd","#906251","#71443c"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def ant(y,c):
        for x in (8,14,20):
            line([(x,y+1),(x-4,24),(x-4,27)],inkred)
            line([(x+1,y+1),(x+4,22),(x+3,27)],blood)
        oval(10,y-3,13,8,blood)
        oval(4,y-5,11,10,c)
        line([(8,y-3),(6,y-8),(3,y-7)],orange)
        rect(6,y-2,3,3,black)
        rect(6,y-2,1,1,peach)
    def egg(x,y):
        oval(x-3,y-5,7,11,rust)
        oval(x-2,y-4,5,8,peach)
    if name=="scout":
        oval(18,15,11,8,inkred)
        ant(18,rust)
        poly([(13,17),(8,5),(13,3),(17,7),(16,16)],wing)
        poly([(15,17),(22,5),(28,5),(26,11)],wing)
        line([(16,16),(25,7)],peach,1)
    elif name=="soldier":
        oval(17,11,12,11,inkred)
        ant(18,blood)
        oval(5,10,12,12,fire)
        rect(7,14,4,3,black)
        line([(7,19),(3,18),(4,14)],gold)
        line([(12,20),(9,23),(6,21)],peach)
        poly([(14,15),(17,6),(12,10)],rust)
    elif name=="courier":
        oval(19,15,10,8,rust)
        ant(19,orange)
        poly([(7,15),(11,6),(20,3),(25,8),(18,13)],lime)
        line([(5,17),(20,6)],fern,2)
    elif name=="queen":
        oval(11,5,18,20,blood)
        for x in (15,20,25):rect(x,9,2,6,rust)
        ant(20,rust)
        poly([(4,14),(3,8),(7,11),(9,7),(11,11),(14,8),(13,14)],gold)
    elif name=="honey":
        ant(21,rust)
        oval(12,8,17,19,orange)
        oval(13,8,15,15,gold)
        oval(16,6,9,4,blood)
        rect(22,12,3,5,butter)
    elif name=="grub":
        for x,y in [(25,21),(21,23),(16,22),(12,20),(9,15)]:egg(x,y)
        oval(4,8,11,10,orange)
        for x in (5,11):rect(x,11,2,4,black)
    elif name=="nursery":
        for x,y in [(8,19),(15,14),(23,19),(16,21)]:
            egg(x,y-3)
            poly([(x-5,y),(x+5,y),(x+3,y+7),(x-3,y+7)],clay)
            rect(x-4,y,9,2,mud)
    elif name=="heap":
        oval(3,14,26,14,mud)
        for x,y,c in [(6,14,fern),(16,13,leaf),(10,19,lime),(17,20,fern)]:
            poly([(x-2,y),(x,y-5),(x+10,y-7),(x+7,y),(x+1,y+3)],c)
            line([(x,y),(x+7,y-4)],inkred,1)
    elif name=="sap":
        oval(3,21,26,7,clay)
        for x,y in [(8,15),(16,11),(24,8)]:
            rect(x-2,y,5,25-y,mud)
            oval(x-4,y-5,9,11,orange)
            rect(x-2,y-3,3,4,peach)
    elif name=="arch":
        for s in [-1,1]:
            for x,y in [(10,24),(10,18),(8,12),(5,9)]:
                oval(12+s*x,y-4,8,8,clay if y==18 or y==9 else mud)
        oval(11,3,10,9,rust)
    elif name=="portal":
        oval(3,6,26,22,mud)
        rect(3,18,26,10,mud)
        oval(10,13,12,12,black)
        rect(10,19,12,9,black)
        for x in range(8,24,4):oval(x,9,5,5,orange)
    elif name=="rib":
        for j in range(5):
            oval(6+j*2,20-j*4,13-j,9,mud if j%2 else clay)
        for j in range(4):oval(6+2*j,22-j*4,6,6,rust)
    elif name=="drop":
        oval(7,11,18,17,orange)
        poly([(7,19),(16,4),(24,17)],orange)
        oval(10,13,11,12,gold)
        rect(11,15,3,5,butter)
    elif name=="jaws":
        for s in [-1,1]:
            line([(16+4*s,26),(16+10*s,15),(16+6*s,6)],inkred,5)
            line([(16+7*s,7),(16+3*s,4)],gold,3)
    elif name=="cocoon":
        oval(8,4,16,25,rust)
        oval(9,5,14,23,peach)
        for y in [9,14,19]:line([(10,y+2),(21,y)],orange)
        line([(9,12),(20,20)],butter)
    else:
        oval(6,16,20,12,inkred)
        oval(8,10,16,12,rust)
        for s in [-1,1]:
            line([(16+s*3,13),(16+s*9,7),(16+s*12,10)],clay)
            rect(15+s*4,15,3,3,black)
        rect(13,21,6,3,peach)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["clayhive."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["ant","underground","dungeon",name],
        theme=["fantasy","dungeon"], file=f"portable/clayhive/{name}.png",
        preview=f"portable/clayhive/{name}.png", version="0.1.0", style="pixel-art",
        source="source/clayhive.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"clayhive.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Clayhive   /   Sugar vaults     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"clayhive-v0.1.0-contact-sheet.png")

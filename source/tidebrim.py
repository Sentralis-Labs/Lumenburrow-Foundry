"""Draw sixteen tidebrim sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/tidebrim")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["crab","hermit","shrimp","urchin","conch","scallop","clam","barnacles","driftwood","kelp","anemone","coral","seaglass","star","limpet","cuttle"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    navy,surf,lagoon,foam,carmine,coral,peach,rust,sun,shell,iris,lilac,kelp,leaf="#173454","#3285ad","#358384","#a9e7cb","#ad3753","#ef684a","#ffad73","#974637","#ffc354","#f8d9a5","#675391","#be8ad0","#256467","#83b75c"
    def dot(x,y,r,c):
        oval(x-r,y-r,r*2+1,2*r+1,c)
    def ln(p,c,w=2):
        draw.line(p,c,width=w)
    if name=="crab":
        for s in (-1,1):
            for k in range(3):
                ln([(16+s*5,17+k*2),(16+s*10,18+k*3),(16+s*11,21+k*3)],carmine)
            x=16+9*s
            ln([(16+6*s,18),(x,12)],coral,3)
            dot(x,11,4,coral);rect(x-1,6,2,5,navy)
        oval(7,13,19,12,coral);oval(11,18,11,6,peach)
        for x in (12,20):
            dot(x,13,2,navy);dot(x,12,1,shell)
    elif name=="hermit":
        oval(8,17,18,9,carmine)
        dot(12,14,10,iris);dot(12,13,7,lilac);dot(13,13,4,iris);dot(14,14,2,shell)
        for x in (21,26):
            ln([(x-2,23),(x,15)],coral);dot(x,15,2,navy)
        for x in (10,15,20):
            ln([(x,22),(x+3,27)],peach,2)
        dot(25,23,4,coral)
    elif name=="shrimp":
        ln([(6,9),(12,4),(23,5),(27,12)],peach,1)
        ln([(4,14),(11,11),(16,9),(23,14),(20,23),(14,25)],coral,5)
        for x,y in [(22,13),(21,18),(19,22)]:
            ln([(x-2,y),(x+2,y+1)],peach)
        dot(11,11,2,navy)
        poly([(16,24),(7,19),(7,27)],carmine)
    elif name=="urchin":
        for x,y in [(3,16),(28,16),(16,4),(16,28),(6,7),(25,6),(7,25),(25,25),(11,4),(22,27)]:
            ln([(16,16),(x,y)],iris)
        dot(16,16,9,navy);dot(14,14,6,iris)
        for x,y in [(11,14),(17,11),(15,17)]:
            dot(x,y,1,lilac)
    elif name=="conch":
        poly([(3,25),(9,12),(18,5),(27,11),(25,21),(17,24)],rust)
        for x,y,r in [(20,14,8),(12,17,6),(8,21,4)]:
            dot(x,y,r,coral);dot(x-1,y-1,r-2,peach)
        oval(15,16,13,9,rust);oval(17,17,10,5,carmine)
    elif name=="scallop":
        for k in range(5):
            x=6+k*5
            y=9+abs(k-2)*2
            ln([(16,25),(x,y)],coral,6)
            dot(x,y,3,coral);ln([(16,24),(x,y)],sun)
        rect(10,24,13,4,rust)
    elif name=="clam":
        oval(5,4,22,16,iris);oval(8,7,16,11,lilac)
        oval(3,15,26,12,navy);oval(5,16,22,8,iris)
        dot(16,16,6,shell);dot(14,14,2,foam)
    elif name=="barnacles":
        oval(3,16,25,11,navy)
        for x,y in [(9,15),(17,8),(22,16),(13,19)]:
            poly([(x-5,y+6),(x-3,y-1),(x+3,y-1),(x+5,y+6)],surf)
            oval(x-4,y-2,9,6,foam);oval(x-2,y-1,5,4,navy)
    elif name=="driftwood":
        ln([(5,24),(13,18),(21,8),(27,6)],rust,6)
        ln([(11,19),(10,10),(5,7)],rust,4)
        ln([(5,22),(15,14),(22,7)],peach)
        ln([(16,15),(23,16),(28,13)],rust,3)
        dot(6,24,3,sun);dot(6,24,1,rust)
    elif name=="kelp":
        for x,y in [(7,9),(17,4),(26,11)]:
            ln([(15,26),(x,15),(x,y)],kelp,3)
            oval(x-3,y-1,6,10,leaf)
        oval(6,23,20,5,navy);oval(12,18,7,8,lagoon)
    elif name=="anemone":
        oval(7,15,18,13,carmine)
        for x in range(6,28,5):
            y=6+(x%3)*3
            ln([(16,22),(x,16),(x,y)],lilac,4)
            dot(x,y,2,coral)
        oval(10,14,12,6,iris);oval(13,15,6,3,peach)
    elif name=="coral":
        ln([(16,26),(14,7)],carmine,5)
        for x,y in [(6,11),(22,6),(25,15)]:
            ln([(15,y+9),(x,y+5),(x,y)],coral,4);dot(x,y,2,peach)
        oval(7,24,18,4,rust)
    elif name=="seaglass":
        poly([(4,22),(8,9),(19,4),(25,13),(17,27)],kelp)
        poly([(6,20),(10,10),(19,6),(15,21)],lagoon)
        ln([(9,15),(12,10),(16,8)],foam)
        poly([(18,25),(24,15),(28,20),(25,26)],surf)
    elif name=="star":
        poly([(15,3),(19,12),(29,12),(22,18),(25,28),(16,22),(6,28),(10,18),(2,12),(12,12)],rust)
        for x,y in [(15,6),(24,13),(21,24),(10,24),(7,13)]:
            ln([(16,16),(x,y)],coral,3)
        dot(16,16,3,sun)
    elif name=="limpet":
        oval(4,14,24,13,navy)
        poly([(5,21),(12,8),(19,6),(27,21),(14,24)],iris)
        for x in (9,15,21):
            ln([(16,9),(x,20)],lilac)
        oval(12,6,9,5,foam)
    elif name=="cuttle":
        oval(5,4,22,18,surf);oval(9,4,14,16,lagoon)
        for x in range(9,25,5):
            ln([(x,16),(x-2,23),(x+1,27)],kelp,3)
        for x in (11,21):
            dot(x,17,4,foam);dot(x,18,2,navy)
        rect(13,8,6,2,foam)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["tidebrim."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["beach","coastal","tidepool",name],
        theme=["nature","shoreline"], file=f"portable/tidebrim/{name}.png",
        preview=f"portable/tidebrim/{name}.png", version="0.1.0", style="pixel-art",
        source="source/tidebrim.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"tidebrim.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Tidebrim   /   Tidepool finds     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"tidebrim-v0.1.0-contact-sheet.png")

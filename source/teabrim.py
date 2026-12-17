"""Draw sixteen teabrim glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/teabrim")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["teapot","kettle","pot","ewer","chalice","bowl","cup","mug","strainer","infuser","whisk","scoop","mint","petals","root","buds"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    tea,moss,fern,glow,jade,ceramic,rose,pale,copper,moon="#824034","#377447","#77b945","#c8eb68","#198478","#48529b","#ee6688","#ffd4c3","#ce7846","#d3e3ff"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def dot(x,y,r,c):
        oval(x-r,y-r,r*2+1,r*2+1,c)
    def spark(x,y):
        rect(x-2,y,5,1,gold);rect(x,y-2,1,5,gold)
    def rim(x,y,w,c):
        oval(x,y,w,7,c);oval(x+2,y+1,w-4,4,tea)
    if name=="teapot":
        draw.ellipse((19,10,29,23),outline=gold,width=3)
        poly([(4,10),(8,10),(15,18),(11,23),(6,19)],ceramic)
        oval(8,10,17,16,ceramic);rect(9,9,14,3,gold);dot(16,7,2,rose)
        dot(16,18,5,moon);dot(18,16,4,ceramic)
    elif name=="kettle":
        line([(7,14),(9,5),(21,5),(25,17)],gold,3)
        poly([(3,12),(7,12),(14,18),(11,23)],copper)
        oval(7,12,21,15,copper);rect(10,11,15,3,gold)
        line([(11,18),(18,23),(24,18)],light);rect(12,4,7,3,rose)
    elif name=="pot":
        oval(6,11,21,17,jade);rect(10,8,13,9,jade)
        rect(8,7,17,3,gold);rect(12,4,9,4,tea)
        poly([(9,14),(23,14),(16,24)],fern);spark(16,17)
    elif name=="ewer":
        line([(18,13),(26,12),(24,21),(19,21)],gold,3)
        oval(5,16,17,11,rose);rect(10,7,9,13,rose);rim(6,5,15,pale)
        rect(8,20,12,2,gold);rect(11,12,3,6,pale)
    elif name=="chalice":
        rect(14,15,4,10,copper);rect(9,24,14,3,copper)
        poly([(5,8),(27,8),(21,18),(11,18)],ceramic)
        rim(5,5,23,gold);spark(16,14)
    elif name=="bowl":
        oval(4,10,24,16,tea);oval(4,8,24,13,jade);oval(7,10,18,9,fern)
        line([(9,15),(13,12),(22,14),(17,16)],glow)
        rect(9,24,14,3,ink)
    elif name=="cup":
        oval(3,19,26,8,ceramic);draw.ellipse((16,10,28,20),outline=jade,width=3)
        oval(6,9,16,14,jade);rim(6,7,16,moon)
        rect(9,16,11,2,gold)
    elif name=="mug":
        draw.ellipse((16,12,28,23),outline=tea,width=3)
        rect(5,10,17,16,copper);rim(5,7,17,gold);rect(7,16,13,7,rose)
        spark(13,19)
    elif name=="strainer":
        line([(15,16),(26,26)],tea,5);dot(13,13,10,copper);dot(13,13,8,moon)
        for x in [9,13,17]:
            rect(x,7,1,13,ceramic);rect(7,x,13,1,ceramic)
        spark(22,7)
    elif name=="infuser":
        line([(15,13),(15,5),(24,5),(24,11)],ceramic)
        oval(6,10,15,17,jade);rect(5,15,17,3,gold)
        for y in (19,22):
            for x in (10,13,16):
                dot(x,y,1,moon)
        rect(21,9,6,6,rose)
    elif name=="whisk":
        rect(13,4,7,12,tea);rect(12,12,9,3,gold)
        for x in (6,10,14,18,22,26):
            line([(16,15),(x,23),(x,27)],copper)
        line([(6,23),(26,23)],tea)
    elif name=="scoop":
        line([(11,18),(25,6)],copper,5)
        dot(10,21,7,tea);dot(10,19,6,fern)
        rect(7,17,4,2,glow);dot(25,6,3,rose)
    elif name=="mint":
        line([(8,27),(17,16),(24,6)],moss)
        poly([(14,19),(6,16),(4,7),(13,10)],fern)
        poly([(12,22),(22,14),(28,17),(21,23)],glow)
        poly([(16,14),(17,5),(27,3),(22,12)],jade)
        line([(8,27),(17,16),(24,6)],moss,1)
    elif name=="petals":
        for x,y in [(10,9),(21,10),(8,18),(20,22),(15,15)]:
            dot(x,y,5,tea);dot(x,y-1,4,rose);rect(x-1,y-3,3,2,pale)
        dot(15,15,3,gold)
    elif name=="root":
        line([(6,24),(13,18),(15,9),(26,6)],tea,6)
        line([(11,20),(24,23)],copper,5)
        line([(5,23),(13,18),(16,9),(26,6)],gold)
        dot(25,6,3,rose);spark(22,15)
    elif name=="buds":
        for x,y in [(8,14),(15,7),(24,11)]:
            line([(14,26),(x,y)],moss,3)
            oval(x-4,y-4,9,12,ceramic);rect(x-1,y-2,3,6,sky)
        line([(10,21),(20,23)],gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["teabrim."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["tea","inventory","botanical",name],
        theme=["fantasy","household"], file=f"portable/teabrim/{name}.png",
        preview=f"portable/teabrim/{name}.png", version="0.1.0", style="pixel-art",
        source="source/teabrim.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"teabrim.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Teabrim   /   Enchanted tea     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"teabrim-v0.1.0-contact-sheet.png")

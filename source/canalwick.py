"""Draw sixteen canalwick glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/canalwick")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["mitre","bypass","spill","gauge","bridge","swing","lift","steps","cleat","coil","raft","buoy","towboat","quay","ladder","wheel"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    deep,stone,rim,oak,tan,sea,foam,leaf,rust,coal="#25334c","#6c7584","#cbd1bf","#894838","#e3a75c","#248c98","#92efcf","#768245","#bc4036","#352236"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def dot(x,y,r,c):
        oval(x-r,y-r,r*2+1,r*2+1,c)
    def block(x,y,w,h):
        rect(x,y,w,h,deep);rect(x+1,y+1,w-2,h-2,stone)
        rect(x+1,y+1,w-2,2,rim)
    def post(x,y):
        dot(x,y,3,coal);dot(x,y-1,2,tan)
    def boards(x,y,w,n):
        for j in range(n):
            rect(x,y+j*4,w,4,oak);rect(x+1,y+j*4,w-2,2,tan)
    if name=="mitre":
        for s in (-1,1):
            x=16+s*10
            line([(x,10),(16,18)],oak,6);line([(x,9),(16,17)],tan,2)
            block(x-3,6,7,17);post(x,10)
        rect(13,16,6,5,deep)
    elif name=="bypass":
        block(5,4,21,24)
        rect(11,4,9,24,sea)
        for y in (7,13,21):
            rect(12,y,5,2,foam)
        for y in (10,17):
            rect(7,y,17,3,deep)
    elif name=="spill":
        block(4,6,24,12);rect(7,9,18,14,sea)
        for x in range(8,25,4):
            rect(x,12,2,13-x%3,foam)
            dot(x,24,2,sky)
        rect(5,9,22,3,deep)
    elif name=="gauge":
        block(11,3,10,26)
        for j in range(6):
            rect(11,6+j*4,6-j%2*3,2,light)
        rect(7,17,18,4,rust);rect(9,17,4,2,gold)
    elif name=="bridge":
        boards(5,4,22,6)
        for x in (6,25):
            rect(x,4,2,24,deep)
            for y in (6,25):
                post(x,y)
    elif name=="swing":
        dot(10,22,7,deep);dot(10,22,5,stone)
        line([(8,24),(24,7)],oak,9);line([(7,23),(23,6)],tan,5)
        post(10,21);post(23,7)
    elif name=="lift":
        for x in (5,18):
            boards(x,4,9,6)
            rect(x,14,9,4,deep)
            for y in (6,25):
                post(x+4,y)
        line([(14,7),(17,23)],rim)
    elif name=="steps":
        for j in range(5):
            block(4+j,4+j*5,24-j*2,5)
        line([(5,5),(9,26)],oak);line([(26,5),(22,26)],oak)
    elif name=="cleat":
        block(5,9,22,14)
        for x in (9,23):
            dot(x,16,4,coal);dot(x,15,3,stone)
        rect(4,14,24,3,rim);rect(14,13,4,5,deep)
    elif name=="coil":
        for j in range(4):
            r=11-2*j
            dot(15,15,r,oak);dot(15,15,r-1,tan)
        dot(15,15,4,deep);line([(16,14),(20,18),(24,26),(28,24)],gold)
    elif name=="raft":
        for j in range(5):
            x=6+j*4
            rect(x,4+j%2*2,4,22,oak);rect(x,6+j%2*2,2,17,tan)
        for y in (10,21):
            rect(4,y,24,2,coal);rect(5,y,22,1,rim)
    elif name=="buoy":
        dot(16,16,12,deep);dot(16,16,10,rust);dot(16,16,7,light)
        dot(16,16,5,rust);dot(16,16,2,coal)
        rect(14,5,4,3,gold)
    elif name=="towboat":
        poly([(10,5),(16,2),(22,5),(25,21),(20,28),(12,28),(7,21)],deep)
        rect(11,8,11,17,tan);rect(10,11,13,10,rust)
        rect(11,9,11,4,foam);post(16,21)
    elif name=="quay":
        for j in range(3):
            block(4+j*8,5,8,9);block(4+j*8,14,8,8)
        rect(5,22,22,3,oak)
        for x in (7,24):
            post(x,22)
    elif name=="ladder":
        for x in (8,21):
            rect(x,4,4,24,deep);rect(x+1,5,2,21,rim)
        for y in range(7,27,5):
            rect(11,y,11,3,stone);rect(11,y,11,1,rim)
    elif name=="wheel":
        for a,b in [((4,16),(28,16)),((16,4),(16,28)),((7,7),(25,25)),((7,25),(25,7))]:
            line([a,b],oak,3)
        draw.ellipse((6,6,26,26),outline=tan,width=3)
        post(16,16)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["canalwick."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["lock","overhead","scenery",name],
        theme=["medieval","canal"], file=f"portable/canalwick/{name}.png",
        preview=f"portable/canalwick/{name}.png", version="0.1.0", style="pixel-art",
        source="source/canalwick.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"canalwick.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Canalwick   /   Canal district     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"canalwick-v0.1.0-contact-sheet.png")

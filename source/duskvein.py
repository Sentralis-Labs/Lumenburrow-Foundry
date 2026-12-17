"""Draw sixteen duskvein sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/duskvein")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["geode","organ","tube","veil","seam","basin","quartz","ore","torch","arch","cairn","sign","explorer","pack","lantern","pick"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    coal,ink,slate,shale,dust,amber,lava,rust,ice,crystal,deep,pearl="#211831","#39243e","#53425f","#746783","#a095a1","#ffce4e","#fb6626","#b83c27","#a0efd8","#47b6bf","#275377","#f8d88a"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def dot(x,y,r,c):oval(x-r,y-r,r*2+1,r*2+1,c)
    def shard(x,y,h,w,c):
        poly([(x-w,y-1),(x-w,y-h+5),(x,y-h),(x+w,y-h+4),(x+w,y-2),(x,y)],c)
        poly([(x,y-h),(x+w,y-h+4),(x+w,y-2),(x,y)],deep)
    def fire(x,y):
        poly([(x-4,y),(x-3,y-6),(x,y-3),(x+1,y-9),(x+4,y-2),(x+2,y)],lava)
        rect(x-2,y-3,4,4,amber)
    if name=="geode":
        poly([(3,25),(4,10),(9,4),(15,21),(21,5),(28,13),(27,27)],shale)
        poly([(5,24),(9,10),(20,21),(26,16),(24,25)],ink)
        for x,y in [(10,19),(22,18),(16,25)]:shard(x,y,11,3,crystal)
    elif name=="organ":
        for j,h in enumerate([11,19,22,17,10]):
            x=4+5*j
            rect(x,27-h,5,h,shale)
            rect(x+3,27-h,2,h,slate)
            oval(x,26-h,5,4,dust)
            rect(x+1,27-h,3,1,coal)
    elif name=="tube":
        for x,y in [(8,9),(23,14),(15,18)]:
            rect(x-4,y,9,28-y,shale)
            rect(x+1,y,4,28-y,slate)
            oval(x-5,y-3,11,7,rust)
            oval(x-4,y-2,9,5,lava)
            rect(x-2,y-1,5,2,amber)
    elif name=="veil":
        for j in range(5):
            x=4+j*5
            poly([(x,7),(x+4,7),(x+2,18+(j*7)%10)],crystal)
            rect(x,4+j%2,5,7,shale)
            rect(x,9+j%2,4,3,deep)
    elif name=="seam":
        oval(3,15,26,12,slate)
        line([(5,19),(13,22),(20,18),(27,21)],lava,3)
        for x in [9,15,22]:line([(x,16),(x+2,11),(x-1,7)],shale)
    elif name=="basin":
        oval(4,13,24,15,shale)
        oval(5,12,22,11,deep)
        for x,y in [(10,15),(16,12),(22,16),(15,19)]:
            dot(x,y,5,deep)
            dot(x,y,4,pearl)
            dot(x-1,y-1,2,light)
    elif name=="quartz":
        shard(11,25,20,6,crystal)
        shard(20,27,16,6,ice)
        rect(8,10,1,7,ice)
    elif name=="ore":
        poly([(4,18),(12,9),(24,14),(28,23),(8,27)],slate)
        line([(9,17),(16,18),(20,13)],lava,3)
        line([(16,19),(17,22),(23,20)],amber,2)
    elif name=="torch":
        rect(14,13,4,15,shale)
        rect(11,11,10,7,slate)
        rect(12,15,8,2,rust)
        fire(16,13)
    elif name=="arch":
        for x in [4,22]:
            rect(x,9,6,19,shale)
            for y in (12,19,25):rect(x-1,y,8,2,dust)
        poly([(3,11),(8,5),(24,5),(29,11),(24,14),(19,9),(12,9),(8,14)],slate)
        shard(16,12,9,3,amber)
    elif name=="cairn":
        for j in range(4):
            oval(5+j*2,22-5*j,22-j*4,6,shale if j%2 else dust)
        rect(14,9,4,2,lava)
    elif name=="sign":
        rect(15,12,4,16,slate)
        poly([(5,7),(21,7),(28,13),(21,19),(5,19)],shale)
        line([(15,9),(20,13),(15,17)],amber)
        rect(9,12,10,2,amber)
    elif name=="explorer":
        rect(10,17,4,11,ink)
        rect(18,17,4,11,ink)
        rect(8,13,16,9,deep)
        rect(10,6,12,8,pearl)
        rect(18,10,2,2,ink)
        oval(8,3,16,7,slate)
        rect(10,7,16,3,rust)
        dot(21,7,3,rust)
        dot(21,7,2,amber)
        rect(20,16,6,8,lava)
        rect(21,17,4,5,amber)
    elif name=="pack":
        rect(7,10,18,18,deep)
        rect(6,8,20,7,crystal)
        rect(13,13,6,6,amber)
        rect(10,21,12,4,shale)
        rect(7,5,18,4,slate)
    elif name=="lantern":
        line([(11,11),(11,5),(21,5),(21,11)],slate)
        rect(7,10,18,18,ink)
        rect(10,12,12,12,amber)
        fire(16,23)
        rect(6,9,20,3,shale)
    else:
        line([(7,26),(23,7)],rust,4)
        line([(9,6),(15,5),(23,9),(27,17)],shale,4)
        rect(17,6,5,5,slate)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["duskvein."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["dungeon","minerals","exploration",name],
        theme=["fantasy","dungeon"], file=f"portable/duskvein/{name}.png",
        preview=f"portable/duskvein/{name}.png", version="0.1.0", style="pixel-art",
        source="source/duskvein.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"duskvein.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Duskvein   /   Basalt caverns     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"duskvein-v0.1.0-contact-sheet.png")

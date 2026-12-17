"""Draw sixteen sparglow sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/sparglow")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["blades","bloom","spar","twins","needles","cairn","chest","sight","vane","chain","desk","explorer","lamp","arrow","mark","pack"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    bed,ore,rust,tan,ivory,chalk,slate,lagoon,shine="#403140","#694443","#976344","#d1a782","#f7e0ba","#fff1d9","#37485b","#437479","#94c2ab"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def chunk(x,y,w):
        poly([(x-w,y+4),(x-w+2,y),(x+w-3,y-2),(x+w,y+4),(x+w-4,y+7),(x-w+4,y+7)],ore)
        poly([(x-w+1,y+3),(x-w+2,y),(x+w-3,y-2),(x+w-2,y+2)],rust)
    def shard(x,y,w,h):
        poly([(x-w,y-h+4),(x,y-h),(x+w,y-h+3),(x+w-1,y),(x-w+1,y)],ivory)
        poly([(x,y-h),(x+w,y-h+3),(x+w-1,y),(x,y)],tan)
    if name=="blades":
        chunk(16,20,12)
        shard(11,22,4,14)
        shard(17,21,5,18)
        shard(23,23,3,10)
    elif name=="bloom":
        chunk(16,20,7)
        for s in [-1,1]:
            for i in range(2):
                line([(16,21),(16+s*4,10+i*5),(16+s*9,9+i*5),(16+s*12,13+i*5),(16+s*11,16+i*5)],tan if i else ivory)
        shard(16,21,2,18)
    elif name=="spar":
        for i in range(3):
            x=8+i*8
            chunk(x,20-i,5)
            for j in range(4):rect(x-4+2*j,13-i,2,9,ivory if j%2 else tan)
            chunk(x,8-i,5)
    elif name=="twins":
        chunk(16,20,10)
        line([(16,22),(8,6)],tan,7)
        line([(17,21),(22,4)],ivory,6)
        line([(16,22),(22,4)],tan,2)
        line([(14,20),(6,6)],ivory,2)
    elif name=="needles":
        rect(4,22,24,6,ore)
        for j in range(9):
            x=5+j*2
            line([(x,24),(x+(-1)**j*3,8+j*5%12)],rust if j%2 else tan)
    elif name=="cairn":
        for j in range(3):
            chunk(16+j%2,20-j*5,11-3*j)
        oval(12,4,8,8,lagoon)
        rect(14,5,4,3,shine)
    elif name=="chest":
        rect(5,6,22,12,slate)
        rect(9,9,14,5,tan)
        rect(4,18,24,10,rust)
        for x in [6,13,20]:
            rect(x,20,6,6,bed)
            oval(x+1,19,4,5,tan)
    elif name=="sight":
        for x in [6,15,25]:line([(16,12),(x,27)],rust)
        rect(13,8,6,7,slate)
        rect(6,5,20,5,lagoon)
        rect(22,4,4,7,gold)
    elif name=="vane":
        rect(15,4,3,22,tan)
        line([(5,27),(16,20),(26,27)],rust,3)
        rect(4,10,22,2,gold)
        poly([(20,5),(28,11),(20,16)],shine)
        rect(5,7,5,8,lagoon)
    elif name=="chain":
        oval(6,7,20,20,lagoon)
        oval(9,10,14,14,tan)
        oval(11,12,10,10,ore)
        line([(16,17),(22,11),(26,11)],gold)
        line([(5,27),(16,17),(26,27)],rust,3)
    elif name=="desk":
        for x in [6,23]:rect(x,17,3,11,rust)
        rect(4,14,24,5,ore)
        rect(6,11,13,6,ivory)
        line([(10,15),(11,13),(15,15)],lagoon,1)
        rect(21,8,5,7,lagoon)
        rect(23,4,2,5,tan)
    elif name=="explorer":
        for x in [10,17]:rect(x,21,4,7,rust)
        rect(9,13,13,10,lagoon)
        oval(11,5,11,11,tan)
        rect(17,10,2,2,ink)
        rect(9,5,14,5,ore)
        rect(19,5,5,4,gold)
        rect(19,16,8,3,rust)
        rect(22,18,7,8,slate)
        rect(24,19,3,5,light)
    elif name=="lamp":
        line([(9,12),(12,6),(20,6),(23,12)],rust)
        rect(8,11,16,17,slate)
        rect(11,14,10,11,gold)
        oval(13,16,6,8,chalk)
        rect(6,10,20,4,ore)
    elif name=="arrow":
        chunk(16,20,9)
        rect(14,8,4,14,ore)
        poly([(4,7),(18,7),(18,3),(28,10),(18,17),(18,13),(4,13)],lagoon)
        rect(6,9,12,2,shine)
    elif name=="mark":
        poly([(4,26),(9,7),(17,4),(25,8),(28,27)],ore)
        poly([(9,25),(12,9),(20,7),(25,25)],rust)
        line([(13,19),(17,12),(21,19),(13,19)],chalk)
    else:
        rect(7,12,18,15,rust)
        oval(6,8,20,12,tan)
        rect(12,5,8,4,ore)
        rect(11,17,10,4,slate)
        rect(15,17,3,5,gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["sparglow."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["cave","survey","crystal",name],
        theme=["dungeon","fantasy"], file=f"portable/sparglow/{name}.png",
        preview=f"portable/sparglow/{name}.png", version="0.1.0", style="pixel-art",
        source="source/sparglow.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"sparglow.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Sparglow   /   Gypsum grotto     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"sparglow-v0.1.0-contact-sheet.png")

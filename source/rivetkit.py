"""Draw sixteen rivetkit glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/rivetkit")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["cracked","dull","rust","frayed","join","patch","sharpen","oil","upgrade","socket","temper","reinforce","salvage","inspect","jammed","ready"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    iron,tin,ice,blue,rust,fire,cream,green="#465072","#8899b0","#cef3fb","#37597e","#ab462e","#f5713e","#ffdc79","#5cc495"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def disk(x,y,r,c):
        oval(x-r,y-r,r*2+1,r*2+1,c)
    def bolt(x,y):
        disk(x,y,3,iron);disk(x,y,2,ice);line([(x-1,y+1),(x+1,y-1)],blue,1)
    def spark(x,y,r):
        poly([(x,y-r),(x+1,y-1),(x+r,y),(x+1,y+1),(x,y+r),(x-1,y+1),(x-r,y),(x-1,y-1)],gold)
    if name=="cracked":
        poly([(4,5),(26,5),(26,18),(15,28),(4,18)],iron)
        poly([(6,7),(24,7),(24,17),(15,25),(6,17)],tin)
        line([(17,5),(12,14),(18,13),(14,22)],red,3)
    elif name=="dull":
        poly([(5,24),(5,20),(19,6),(26,6),(26,10),(22,14),(19,13),(19,17),(11,25)],tin)
        line([(6,19),(19,6),(26,6)],ice)
        line([(5,17),(14,26)],gold,4)
        line([(4,27),(9,22)],wood,4)
    elif name=="rust":
        poly([(4,11),(11,4),(21,4),(28,11),(28,21),(21,28),(11,28),(4,21)],rust)
        for x,y in [(9,12),(14,7),(23,18),(12,24),(22,11)]:
            disk(x,y,2,fire)
        disk(16,16,7,wood);disk(16,16,5,ink)
    elif name=="frayed":
        for k in range(4):
            line([(4,13+2*k),(10,13+2*k),(13,8+5*k)],wood if k%2 else gold)
            line([(27,13+2*k),(22,13+2*k),(18,10+4*k)],gold if k%2 else wood)
        line([(16,4),(16,8)],fire);line([(16,24),(16,28)],fire)
    elif name=="join":
        for x,y,c in [(4,12,teal),(17,19,iron)]:
            rect(x,y,11,8,c);rect(x,y,11,2,sky);bolt(x+5,y+4)
        poly([(15,4),(24,4),(24,9),(28,9),(23,15),(18,9),(21,9),(21,7),(15,7)],gold)
    elif name=="patch":
        rect(4,5,24,22,wood);rect(9,9,14,14,cream)
        for i in range(4):
            for y in [8,21]:
                rect(10+3*i,y,1,4,rust)
        line([(10,17),(20,14)],teal,2)
        for i in range(3):
            line([(11+3*i,15-i),(13+3*i,19-i)],wood,2)
    elif name=="sharpen":
        disk(13,18,10,iron);disk(13,18,8,tin);bolt(13,18)
        line([(11,5),(26,13)],blue,4);spark(24,6,4);spark(26,19,3)
    elif name=="oil":
        poly([(4,14),(15,14),(25,6),(27,7),(18,19),(17,25),(4,25)],teal)
        line([(7,14),(7,8),(13,8),(13,14)],iron,3)
        rect(5,16,11,2,sky);disk(25,19,3,gold);rect(24,14,2,5,gold)
    elif name=="upgrade":
        for y,c in [(4,gold),(15,teal)]:
            poly([(5,y+8),(16,y),(27,y+8),(27,y+13),(16,y+6),(5,y+13)],c)
            line([(5,y+8),(16,y),(27,y+8)],cream if y==4 else sky)
    elif name=="socket":
        disk(16,16,12,iron);disk(16,16,9,blue)
        poly([(9,14),(13,9),(19,9),(23,14),(16,24)],teal)
        poly([(9,14),(13,9),(19,9),(23,14)],sky)
        poly([(13,14),(19,14),(16,23)],green)
    elif name=="temper":
        poly([(15,3),(23,13),(25,10),(27,19),(21,27),(10,27),(4,20),(6,10),(10,15)],fire)
        poly([(16,11),(22,21),(19,25),(12,25),(10,22)],cream)
        line([(5,18),(17,18),(23,25)],iron,4)
    elif name=="reinforce":
        rect(9,4,13,24,wood)
        for y in [5,19]:
            rect(6,y,19,8,iron);rect(6,y,19,2,tin)
            for x in [10,21]:
                bolt(x,y+4)
    elif name=="salvage":
        line([(10,8),(6,12),(6,22),(12,26),(20,26)],teal,4)
        poly([(6,3),(17,5),(12,13)],sky)
        for x,y in [(19,15),(25,9),(23,21),(12,19)]:
            bolt(x,y)
    elif name=="inspect":
        line([(18,18),(27,27)],wood,5)
        disk(13,13,10,iron);disk(13,13,8,sky);disk(14,14,6,teal)
        line([(10,14),(13,17),(18,10)],light)
    elif name=="jammed":
        for i in range(4):
            for x in [4,21]:
                rect(x,5+i*6,7,4,tin)
        rect(4,8,4,17,iron);rect(24,8,4,17,iron)
        rect(14,4,4,15,fire);disk(16,24,2,red)
    elif name=="ready":
        disk(16,16,12,teal);disk(16,16,10,green)
        line([(8,16),(14,22),(24,10)],light,4)
        spark(7,7,4)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["rivetkit."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["crafting","workshop","status",name],
        theme=["medieval","fantasy"], file=f"portable/rivetkit/{name}.png",
        preview=f"portable/rivetkit/{name}.png", version="0.1.0", style="pixel-art",
        source="source/rivetkit.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"rivetkit.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Rivetkit   /   Workshop status     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"rivetkit-v0.1.0-contact-sheet.png")

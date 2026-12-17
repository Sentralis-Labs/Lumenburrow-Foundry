"""Draw sixteen deepvault glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/deepvault")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["lever","plate","grate","keyhole","spikes","snare","darts","sawblade","chest","altar","coffin","rune","stairs","portal","shackle","torch"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    iron, zinc, ash, plum = "#534a68","#9d9eba","#d6ccc0","#9961ac"
    def rim(x,y,w,h,c):
        rect(x,y,w,h,ink); rect(x+1,y+1,w-2,h-2,c)
    def stone():
        rim(4,5,24,23,shadow)
        rect(5,6,22,18,iron); rect(5,6,22,2,zinc)
        for a in (6,24):
            for b in (9,21):rect(a,b,2,2,zinc)
    def jewel(x,y,c):
        poly([(x,y-5),(x+4,y),(x,y+5),(x-4,y)],c)
        rect(x-1,y-2,2,2,light)
    if name=="lever":
        stone(); rim(13,9,6,14,ink);rect(14,10,1,10,shadow)
        draw.line([(16,19),(11,9)],zinc,width=4)
        oval(6,4,10,10,wood);oval(7,4,8,7,red);rect(9,5,3,2,light)
    elif name=="plate":
        stone();rim(8,8,16,15,zinc);rect(10,10,12,10,iron)
        poly([(11,14),(21,14),(16,19)],gold)
    elif name=="grate":
        for x in range(6,27,5):
            rect(x-1,5,3,19,iron);rect(x-1,5,1,19,zinc)
            poly([(x-2,23),(x+2,23),(x,28)],ash)
        for y in (6,15):
            rim(3,y,26,6,iron);rect(4,y+1,24,1,zinc)
            for x in range(6,27,5):rect(x,y+2,2,2,gold)
    elif name=="keyhole":
        oval(5,3,22,25,iron);oval(6,4,20,20,gold)
        oval(9,7,14,14,wood);oval(12,8,8,8,ink)
        poly([(16,11),(20,21),(12,21)],ink)
        rect(6,13,3,2,light);rect(23,13,3,2,light)
    elif name=="spikes":
        stone()
        for y in (13,21):
            for x in (10,16,22):
                oval(x-3,y-1,7,5,ink)
                poly([(x,y-6),(x+2,y+1),(x-2,y+1)],zinc)
                draw.line([(x,y-5),(x-1,y)],light)
    elif name=="snare":
        for j in range(3):rim(13,15+j*4,6,6,iron)
        oval(4,5,24,19,iron); oval(7,7,18,14,(0,0,0,0))
        for x in (8,13,18,23):
            poly([(x-2,7),(x+2,7),(x,12)],iron)
            poly([(x-2,21),(x+2,21),(x,16)],zinc)
        rect(13,12,6,5,red)
    elif name=="darts":
        rim(3,4,9,24,iron);rect(4,5,2,22,zinc)
        for y in (9,16,23):
            oval(5,y-3,6,6,ink);rect(8,y-1,14,2,wood)
            rect(13,y-2,4,4,red)
            poly([(21,y-2),(28,y),(21,y+2)],iron)
    elif name=="sawblade":
        oval(6,6,20,20,iron)
        for dx,dy in [(0,-9),(6,-6),(9,0),(6,6),(0,9),(-6,6),(-9,0),(-6,-6)]:
            x,y=16+dx,16+dy
            poly([(x-dy//3,y+dx//3),(x+int(dx/2),y+int(dy/2)),(x+dy//3,y-dx//3)],zinc)
        oval(9,9,14,14,zinc);oval(12,12,8,8,wood);rect(14,14,4,4,gold)
    elif name=="chest":
        rim(4,7,24,20,wood);rect(5,8,22,6,gold)
        rect(5,15,22,3,ink)
        for x in (7,21):rect(x,8,4,18,zinc)
        rim(12,13,8,9,gold);rect(15,16,2,4,ink)
    elif name=="altar":
        rim(5,20,22,7,iron);rim(8,16,16,6,zinc)
        rim(4,13,24,5,ash);jewel(16,8,plum)
        for x in (7,23):
            rect(x-1,9,3,5,wood);oval(x-1,6,3,4,gold)
    elif name=="coffin":
        poly([(11,3),(21,3),(26,10),(21,28),(11,28),(6,10)],ink)
        poly([(12,5),(20,5),(24,10),(20,26),(12,26),(8,10)],wood)
        rect(15,8,3,14,gold);rect(11,11,11,3,gold)
        rect(13,24,6,1,gold)
    elif name=="rune":
        stone()
        draw.line([(16,8),(10,15),(16,21),(22,15),(16,8)],sky,width=2)
        rect(15,7,2,17,sky);rect(9,14,14,2,teal)
    elif name=="stairs":
        rim(4,4,24,24,ink)
        for j in range(5):
            rect(5+j,22-j*4,22-j*2,4,iron)
            rect(5+j,22-j*4,22-j*2,2,ash if j<2 else zinc)
    elif name=="portal":
        oval(4,3,24,25,iron);oval(8,6,16,20,plum);oval(11,10,10,14,shadow)
        rim(3,24,26,5,zinc);jewel(16,7,sky)
        rect(6,12,2,9,zinc);rect(24,12,2,9,zinc)
    elif name=="shackle":
        for x,y in [(6,4),(10,8),(13,12)]:
            oval(x,y,7,8,zinc); oval(x+2,y+2,3,4,ink)
        oval(10,13,18,16,iron);oval(14,16,10,10,(0,0,0,0))
        rim(9,17,6,8,zinc);rect(11,19,2,3,ink)
    elif name=="torch":
        rim(11,15,10,13,wood);rim(7,14,18,6,iron)
        poly([(9,15),(6,7),(13,11),(16,3),(19,10),(25,6),(23,15)],red)
        poly([(11,15),(16,7),(20,15)],gold)
        rect(15,11,3,4,light);rect(8,15,16,2,zinc)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["deepvault."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["dungeon","mechanisms","interactable",name],
        theme=["medieval","fantasy"], file=f"portable/deepvault/{name}.png",
        preview=f"portable/deepvault/{name}.png", version="0.1.0", style="pixel-art",
        source="source/deepvault.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"deepvault.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Deepvault   /   Dungeon fittings     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"deepvault-v0.1.0-contact-sheet.png")

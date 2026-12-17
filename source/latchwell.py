"""Draw sixteen latchwell glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/latchwell")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["lock","lever","plate","weight","pulley","spring","spikes","socket","chain","tripwire","crank","gear","valve","beam","rune","portcullis"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    iron,slate,steel,silver,brass,orange,acid,blue="#2b2350","#504677","#8886b3","#c9d8ff","#bc633a","#ec503e","#aadb66","#51d2e0"
    def wire(p,c,w=2):
        draw.line(p,c,width=w)
    def bolt(x,y,r=2):
        oval(x-r,y-r,2*r+1,2*r+1,gold);rect(x-1,y-1,2,2,light)
    def gem(x,y):
        poly([(x,y-5),(x+4,y),(x,y+5),(x-4,y)],blue);rect(x-1,y-2,2,3,light)
    if name=="lock":
        draw.arc((8,3,23,23),180,360,steel,4)
        rect(5,12,22,15,brass);rect(6,12,20,12,gold)
        oval(13,14,6,6,iron);rect(15,18,2,5,iron)
        rect(7,13,4,2,light)
    elif name=="lever":
        rect(4,22,24,6,slate);rect(6,21,20,3,steel)
        wire([(14,21),(23,9)],silver,4)
        oval(18,3,10,10,orange);rect(20,5,4,2,light)
        oval(8,16,12,11,iron);bolt(14,21,3)
    elif name=="plate":
        poly([(3,16),(16,8),(28,16),(28,21),(16,28),(3,21)],slate)
        poly([(3,16),(16,7),(28,16),(16,24)],steel)
        poly([(7,15),(16,9),(24,15),(16,20)],iron);gem(16,15)
    elif name=="weight":
        draw.ellipse((12,3,20,12),outline=gold,width=3)
        poly([(10,11),(21,11),(28,27),(3,27)],slate)
        poly([(10,11),(14,11),(10,25),(6,25)],steel)
        rect(4,23,23,3,brass);rect(9,11,14,3,gold);bolt(17,19)
    elif name=="pulley":
        wire([(5,23),(5,10),(10,5),(21,5),(26,10),(26,24)],gold,3)
        oval(7,5,18,18,steel);oval(10,8,12,12,iron);bolt(16,14,3)
        draw.arc((18,19,27,28),0,175,slate,3);rect(3,21,5,5,brass)
    elif name=="spring":
        rect(5,4,22,4,brass);rect(5,24,22,4,gold)
        for j in range(3):
            y=8+j*6
            wire([(9,y),(23,y+2),(9,y+6)],steel,3)
            wire([(10,y+5),(21,y+2)],silver,2)
    elif name=="spikes":
        for x,h in [(8,9),(16,4),(24,9)]:
            poly([(x-4,23),(x,h),(x+3,23)],steel)
            wire([(x-2,19),(x,h+4)],silver,1)
        rect(3,21,26,6,slate);rect(3,21,26,2,orange)
        for x in (7,16,25):
            rect(x,24,2,2,gold)
    elif name=="socket":
        poly([(10,4),(22,4),(28,11),(28,22),(22,28),(10,28),(4,22),(4,11)],brass)
        oval(5,4,22,22,gold);oval(8,7,16,16,iron);gem(16,15)
    elif name=="chain":
        for y in (3,17):
            draw.ellipse((9,y,22,y+11),outline=steel,width=3)
            rect(11,y+2,2,4,silver)
        rect(14,10,4,12,brass);rect(15,10,2,10,gold)
    elif name=="tripwire":
        for x in (5,22):
            rect(x,8,5,17,steel);rect(x-2,23,9,4,slate);bolt(x+2,10)
        wire([(8,16),(24,16)],orange)
        wire([(13,12),(17,20),(20,12)],gold,1)
    elif name=="crank":
        draw.ellipse((4,6,24,26),outline=brass,width=4)
        wire([(14,16),(24,6)],silver,4)
        bolt(14,16,4);oval(20,3,9,9,orange);rect(23,4,3,2,light)
    elif name=="gear":
        for x,y in ((14,3),(14,23),(3,14),(23,14),(6,6),(21,6),(6,21),(21,21)):
            rect(x,y,5,5,brass)
        oval(8,8,17,17,gold);oval(11,11,11,11,brass);oval(13,13,7,7,iron)
        rect(14,8,5,2,light)
    elif name=="valve":
        rect(3,17,26,9,steel);rect(3,19,26,3,silver)
        for x in (5,23):
            rect(x,15,4,13,slate)
        rect(13,8,6,17,brass)
        draw.ellipse((6,3,25,14),outline=orange,width=3)
        wire([(9,8),(23,8)],orange)
        bolt(16,9)
    elif name=="beam":
        rect(3,7,7,19,steel);rect(22,7,7,19,steel)
        rect(5,11,6,11,slate);rect(21,11,6,11,slate)
        rect(8,14,16,5,blue);rect(8,16,16,1,light)
        for x in (6,25):
            rect(x,9,2,2,acid)
    elif name=="rune":
        poly([(8,5),(21,3),(28,13),(23,26),(7,28),(4,19)],slate)
        wire([(10,22),(16,8),(22,21),(10,14),(21,14)],acid)
        rect(15,8,2,4,light)
    elif name=="portcullis":
        for x in (7,15,23):
            rect(x-2,5,5,17,steel);rect(x-2,6,1,16,silver)
            poly([(x-3,21),(x+3,21),(x,28)],slate)
        for y in (7,16):
            rect(3,y,26,4,brass)
            for x in (7,15,23):
                rect(x-1,y+1,2,2,gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["latchwell."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["mechanism","puzzle","dungeon",name],
        theme=["fantasy","dungeon"], file=f"portable/latchwell/{name}.png",
        preview=f"portable/latchwell/{name}.png", version="0.1.0", style="pixel-art",
        source="source/latchwell.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"latchwell.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Latchwell   /   Dungeon mechanisms     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"latchwell-v0.1.0-contact-sheet.png")

"""Draw sixteen cogwrit sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/cogwrit")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["plate","bolt","socket","train","wheel","teeth","lever","iris","bellows","coil","track","keyway","vents","drum","relay","timer"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    from math import sin,cos,tau
    coal,iron,slate,steel,brass,copper,shine,glow,quartz,rust="#2e2241","#514062","#766381","#a69ab0","#ed953c","#ae5334","#ffe389","#69e8dd","#d1fff5","#7d3638"
    def line(a,c,w=2):
        draw.line(a,c,width=w)
    def disk(x,y,r,c):
        oval(x-r,y-r,r*2+1,r*2+1,c)
    def gear(x,y,r,c):
        for i in range(8):
            a=i*tau/8
            rect(round(x+r*cos(a))-1,round(y+r*sin(a))-1,3,3,c)
        disk(x,y,r-1,c);disk(x,y,r-3,coal);disk(x,y,1,shine)
    def base(x,y,w,h):
        rect(x,y,w,h,iron);rect(x+1,y,w-2,h-3,slate)
        rect(x+2,y+1,w-4,h-5,coal)
    if name=="plate":
        base(3,7,26,21);rect(6,9,20,13,copper);rect(6,8,20,11,brass)
        poly([(11,12),(21,12),(16,17)],rust)
        for x in (8,23):
            rect(x,10,2,2,shine)
    elif name=="bolt":
        base(3,11,26,15)
        rect(4,15,18,5,steel);rect(4,15,18,1,quartz)
        for x in (7,19):
            rect(x,11,4,11,copper);rect(x,11,4,3,brass)
        rect(13,7,3,10,brass);disk(14,7,3,brass)
    elif name=="socket":
        poly([(3,17),(16,4),(29,17),(16,28)],iron)
        poly([(5,16),(16,5),(27,16),(16,26)],steel)
        poly([(8,16),(16,8),(24,16),(16,23)],coal)
        line([(13,16),(16,13),(19,16),(16,19),(13,16)],glow)
    elif name=="train":
        base(3,7,26,21)
        gear(11,16,7,brass);gear(23,20,5,copper);gear(23,10,4,steel)
    elif name=="wheel":
        disk(16,16,12,copper);disk(16,16,9,coal)
        for i in range(6):
            a=i*tau/6
            line([(16,16),(16+round(10*cos(a)),16+round(10*sin(a)))],brass)
        disk(16,16,4,steel);disk(16,16,2,iron);disk(23,8,3,shine)
    elif name=="teeth":
        base(3,15,26,13)
        for x in range(7,26,6):
            poly([(x-3,21),(x,6),(x+2,21)],steel)
            line([(x,7),(x-1,16)],quartz,1)
        rect(4,22,24,2,rust)
    elif name=="lever":
        base(6,17,20,11);disk(15,19,6,copper)
        line([(15,19),(22,7)],steel,4);disk(22,7,4,red);rect(20,5,3,2,shine)
    elif name=="iris":
        gear(16,16,11,steel)
        for i in range(6):
            a=tau*i/6
            line([(16,16),(16+round(7*cos(a)),16+round(7*sin(a)))],slate,3)
        disk(16,16,4,glow);disk(16,16,2,quartz)
    elif name=="bellows":
        poly([(5,11),(22,7),(24,25),(6,22)],rust)
        for y in (11,15,19):
            line([(6,y),(23,y+1)],copper,3)
        line([(4,10),(25,5)],brass,3);line([(4,22),(26,26)],brass,3)
        rect(3,13,5,6,steel)
    elif name=="coil":
        base(8,21,16,7)
        rect(13,9,6,14,steel)
        for y in (10,14,18):
            line([(8,y+2),(23,y)],brass,3)
        disk(16,7,4,glow);disk(15,6,2,quartz)
    elif name=="track":
        for y in range(6,27,5):
            rect(5,y,22,3,copper)
        for x in (8,21):
            rect(x,4,3,24,slate);rect(x,4,1,24,steel)
        rect(6,15,19,6,iron);rect(7,16,17,2,glow)
    elif name=="keyway":
        base(6,5,20,23)
        disk(16,12,7,brass);rect(11,14,11,10,brass)
        disk(16,12,4,coal);rect(14,14,5,8,coal)
        rect(15,10,3,3,glow)
    elif name=="vents":
        base(3,8,26,20)
        for x in range(7,27,5):
            rect(x,10,3,13,red);rect(x,14,3,8,gold);rect(x,18,2,4,shine)
    elif name=="drum":
        rect(6,10,20,12,iron)
        for x in range(10,24,3):
            line([(x,11),(x-2,21)],brass)
        for x in (5,23):
            rect(x,7,4,18,steel);rect(x,7,4,3,quartz)
        rect(15,19,2,9,copper)
    elif name=="relay":
        base(3,16,26,12)
        for x in (7,24):
            rect(x-2,10,5,12,copper);disk(x,10,4,brass)
        line([(7,10),(15,7),(13,14),(24,10)],glow,2)
    elif name=="timer":
        disk(16,16,12,slate);disk(16,16,10,iron)
        for i in range(12):
            a=i*tau/12
            disk(16+round(9*cos(a)),16+round(9*sin(a)),1,brass)
        line([(16,9),(16,17),(21,19)],quartz)
        disk(16,16,2,glow)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["cogwrit."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["dungeon","mechanism","fixture",name],
        theme=["fantasy","underground"], file=f"portable/cogwrit/{name}.png",
        preview=f"portable/cogwrit/{name}.png", version="0.1.0", style="pixel-art",
        source="source/cogwrit.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"cogwrit.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Cogwrit   /   Dungeon mechanisms     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"cogwrit-v0.1.0-contact-sheet.png")

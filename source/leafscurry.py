"""Draw sixteen leafscurry sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/leafscurry")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["ladybird","stag","ant","hopper","snail","slug","worm","grub","frog","newt","toad","skink","moth","bee","spider","firefly"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    plum,blue,grey,cream,rust,berry,honey,leaf,moss,fern,lilac,aqua="#432f51","#33506e","#73859f","#ffe9b0","#a9453c","#ee5149","#ffb134","#a6d44e","#38735c","#65ab54","#c890da","#7de7ca"
    def d(x,y,r,c):
        oval(x-r,y-r,2*r+1,2*r+1,c)
    def l(p,c,w=2):
        draw.line(p,c,width=w)
    def eye(x,y):
        d(x,y,2,plum);rect(x,y-1,1,2,light)
    if name=="ladybird":
        for x in (8,13,18,23):
            rect(x,22,2,5,grey)
        d(22,20,6,blue);eye(24,20)
        oval(4,9,19,16,berry)
        for x,y in [(9,18),(15,14),(17,21)]:
            d(x,y,2,plum)
        rect(9,12,3,2,cream)
    elif name=="stag":
        for s in (-1,1):
            for i in range(3):
                l([(16+s*5,16+3*i),(16+s*11,14+6*i)],grey)
            l([(16+s*3,13),(16+s*7,8),(16+s*4,4)],rust,3)
            l([(16+s*6,9),(16+s*3,8)],rust)
        oval(8,10,17,18,plum);oval(10,17,13,9,blue)
        rect(16,16,1,10,plum)
        for x in (12,20):
            rect(x,13,2,2,honey)
    elif name=="ant":
        for x in (8,14,20):
            l([(x,20),(x-2,23),(x-1,27)],grey)
        d(8,19,5,rust);d(15,20,3,berry)
        l([(21,16),(21,10),(17,8)],grey)
        l([(23,16),(25,10),(28,10)],grey)
        d(22,17,5,rust);eye(24,16)
        poly([(7,4),(18,7),(21,13),(12,11)],leaf)
    elif name=="hopper":
        l([(6,26),(11,11),(16,21)],moss,3)
        l([(20,18),(23,27)],moss)
        l([(22,16),(27,6)],fern)
        oval(5,16,19,7,fern);d(22,15,5,leaf);eye(24,14)
        poly([(3,21),(17,14),(19,18)],leaf)
        l([(10,27),(16,16),(19,23)],moss,2)
    elif name=="snail":
        for x in (20,26):
            l([(23,21),(x,11)],moss)
            eye(x,10)
        oval(5,22,23,6,fern);oval(19,16,9,11,leaf)
        d(12,17,8,rust);d(12,17,6,honey);d(13,18,4,rust);d(14,17,2,honey)
    elif name=="slug":
        l([(17,20),(12,12)],rust);l([(21,20),(25,11)],rust)
        d(12,12,2,plum);d(25,11,2,plum)
        poly([(3,26),(10,20),(18,17),(25,18),(28,26)],honey)
        rect(5,26,23,2,rust)
        for x in (11,16,21):
            rect(x,22,2,2,rust)
    elif name=="worm":
        p=[(4,25),(9,18),(16,25),(21,24),(25,13)]
        l(p,rust,6);l(p,berry,4)
        d(24,11,4,berry);eye(25,10)
        l([(21,20),(25,21)],cream)
    elif name=="grub":
        for i in range(5):
            x=6+4*i
            y=[22,20,17,19,21][i]
            d(x,25,2,moss);d(x,y,4,leaf if i%2 else fern)
        d(24,17,5,honey);eye(26,16)
    elif name=="frog":
        for x in (8,23):
            d(x,22,5,moss);d(x,13,5,leaf);eye(x+1,12)
        oval(6,14,20,13,fern);oval(10,19,12,8,cream)
        rect(10,17,12,1,moss)
        for x in (6,21):
            rect(x,25,6,3,leaf)
    elif name=="newt":
        l([(4,16),(5,22),(12,23),(18,17),(24,16)],blue,6)
        for x,y in [(12,21),(19,17)]:
            for s in (-1,1):
                l([(x,y),(x-3*s,y-5*s),(x,y-7*s)],fern)
        d(23,14,5,blue);eye(25,13)
        for i in range(4):
            d(8+4*i,22-max(0,i-1)*3,1,honey)
    elif name=="toad":
        for s in (-1,1):
            d(16+s*8,22,5,wood)
            d(16+s*6,15,5,gold)
            eye(16+s*6,14)
        oval(5,15,23,12,wood)
        l([(10,21),(16,19),(22,21)],plum)
        for x,y in [(12,24),(8,19),(21,23),(24,17)]:
            d(x,y,1,gold)
    elif name=="skink":
        l([(3,13),(6,17),(14,20),(24,20)],moss,4)
        for x in (12,21):
            l([(x,21),(x-3,26),(x+1,26)],blue)
        oval(9,16,15,7,fern);oval(20,13,10,9,leaf);eye(25,16)
        l([(9,18),(17,19),(21,18)],cream)
    elif name=="moth":
        for s in (-1,1):
            d(16+s*6,21,5,lilac)
            d(16+s*9,14,4,berry)
            poly([(16,16),(16+12*s,7),(16+10*s,19),(16,21)],lilac)
            d(16+s*8,14,2,cream)
            l([(16,14),(16+s*4,7)],plum)
        oval(14,12,5,14,blue)
    elif name=="bee":
        for x in (9,16):
            oval(x,7,8,13,aqua)
        oval(5,15,21,11,honey)
        for x in (10,16):
            rect(x,16,3,9,plum)
        d(23,19,5,honey);eye(25,18)
        poly([(3,20),(6,18),(6,22)],blue)
    elif name=="spider":
        for s in (-1,1):
            for j in range(4):
                l([(16,18),(16+s*(6+j),10+j*4),(16+s*12,7+6*j)],grey)
        d(16,14,7,blue);d(16,21,6,plum)
        for x in (13,19):
            d(x,21,2,cream);rect(x,21,1,2,blue)
        rect(14,10,5,3,berry)
    elif name=="firefly":
        d(10,20,7,honey);d(10,20,5,light)
        oval(10,13,14,10,blue)
        oval(8,6,12,10,aqua);oval(8,15,12,6,teal)
        d(23,13,4,blue);eye(25,12)
        for x,y in [(4,9),(21,26),(26,22)]:
            rect(x,y-1,1,3,honey);rect(x-1,y,3,1,honey)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["leafscurry."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["wildlife","woodland","creature",name],
        theme=["forest","nature"], file=f"portable/leafscurry/{name}.png",
        preview=f"portable/leafscurry/{name}.png", version="0.1.0", style="pixel-art",
        source="source/leafscurry.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"leafscurry.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Leafscurry   /   Forest floor     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"leafscurry-v0.1.0-contact-sheet.png")

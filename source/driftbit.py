"""Draw sixteen driftbit sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/driftbit")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["bell","helmet","drum","dials","cage","tank","column","palm","sponge","anemone","drift","pearl","compass","anchor","urn","gem"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    navy,copper,brass,gleam,glass,mint,weed,blade,rock,shell,peach="#142d40","#ac562c","#e38c33","#ffdb7c","#227483","#85e5be","#247157","#97b856","#665877","#c34369","#ff977c"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def dot(x,y,r,c):oval(x-r,y-r,r*2+1,r*2+1,c)
    def lens(x,y,r):
        dot(x,y,r,gleam)
        dot(x,y,r-1,navy)
        dot(x,y,r-2,glass)
        rect(x-2,y-2,2,2,mint)
    if name=="bell":
        rect(12,3,8,6,glass)
        oval(7,5,18,19,copper)
        poly([(7,14),(24,14),(27,27),(4,27)],brass)
        for y in (10,24):rect(6,y,20,2,glass)
        lens(16,17,6)
    elif name=="helmet":
        dot(16,16,10,brass)
        for x in (4,24):rect(x,13,4,7,copper)
        rect(7,24,18,4,copper)
        lens(14,16,7)
        rect(13,11,2,11,gleam)
    elif name=="drum":
        rect(5,24,22,4,glass)
        rect(6,10,17,15,rock)
        for x in [7,11,15,19]:rect(x,11,2,13,navy)
        for x in (4,21):rect(x,8,4,17,brass)
        rect(24,10,2,8,copper)
        rect(25,8,4,4,gleam)
    elif name=="dials":
        rect(4,24,24,4,glass)
        for x,y,d in [(8,15,-2),(16,8,1),(24,17,2)]:
            rect(x-1,y,3,25-y,copper)
            dot(x,y,5,brass)
            dot(x,y,4,light)
            line([(x,y),(x+d,y-2)],navy)
    elif name=="cage":
        for x,y in [(9,10),(15,5),(22,8)]:
            rect(x-1,y,3,6,weed)
            oval(x-3,y+5,7,13,glass)
            rect(x-2,y,5,2,copper)
        for j in range(5):line([(4+6*j,13),(8+4*j,27)],brass)
        rect(3,13,26,2,copper)
        rect(7,25,19,3,copper)
    elif name=="tank":
        rect(6,17,20,11,glass)
        oval(5,14,22,8,copper)
        oval(7,15,18,5,mint)
        for x,y in [(9,8),(16,5),(23,10)]:
            line([(16,17),(x,y)],weed,3)
            dot(x,y,2,blade)
    elif name=="column":
        line([(16,25),(13,10),(16,4)],weed,3)
        for j in range(5):
            x=24 if j%2 else 6
            y=j*4+3
            poly([(14,y+6),(x,y),(x+1,y+5)],blade if j%2 else teal)
        oval(10,24,12,4,rock)
    elif name=="palm":
        rect(15,10,3,16,weed)
        oval(9,23,14,5,rock)
        for x,y in [(4,14),(7,8),(14,3),(21,7),(27,10)]:
            poly([(16,15),(x,y),(x+1,y+5)],blade if x%2 else weed)
    elif name=="sponge":
        oval(4,22,24,6,rock)
        for x,y in [(9,9),(21,5),(15,15)]:
            rect(x-3,y,7,25-y,shell)
            oval(x-4,y-2,9,6,peach)
            oval(x-2,y,5,2,navy)
    elif name=="anemone":
        oval(5,19,22,9,rock)
        for x,y in [(5,12),(10,7),(16,10),(21,5),(26,11)]:
            line([(16,20),(x,y)],shell,3)
            dot(x,y,2,peach)
        oval(9,14,14,7,shell)
        oval(12,15,8,3,copper)
    elif name=="drift":
        line([(4,25),(26,9)],blade)
        for j in range(4):
            x=7+j*5
            y=23-4*j
            poly([(x,y),(x-4,y-3),(x-3,y-8)],weed)
            poly([(x,y),(x+6,y+1),(x+4,y+4)],blade)
    elif name=="pearl":
        oval(5,5,22,20,peach)
        oval(7,8,18,15,shell)
        dot(16,17,6,mint)
        dot(15,16,4,light)
        oval(4,21,24,7,shell)
        rect(8,22,16,2,peach)
    elif name=="compass":
        rect(12,3,8,7,copper)
        dot(16,17,10,brass)
        dot(16,17,8,navy)
        poly([(9,22),(15,15),(18,18)],mint)
        poly([(22,11),(15,15),(18,18)],red)
        dot(16,17,1,gleam)
    elif name=="anchor":
        dot(16,7,5,rock)
        dot(16,7,2,glass)
        rect(14,10,4,16,rock)
        rect(6,11,20,3,copper)
        line([(5,18),(9,24),(16,26),(23,24),(27,18)],rock,3)
    elif name=="urn":
        oval(6,10,20,18,copper)
        rect(11,5,10,9,copper)
        rect(9,4,14,3,glass)
        rect(6,15,20,5,glass)
        for x in (10,16,22):dot(x,17,1,gleam)
    else:
        poly([(6,12),(13,5),(22,5),(26,13),(23,22),(16,27),(7,21)],glass)
        poly([(7,13),(14,7),(21,8),(17,19)],mint)
        poly([(17,19),(24,13),(22,21),(16,25)],teal)
        rect(12,10,4,2,light)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["driftbit."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["salvage","diving","kelp",name],
        theme=["fantasy","marine"], file=f"portable/driftbit/{name}.png",
        preview=f"portable/driftbit/{name}.png", version="0.1.0", style="pixel-art",
        source="source/driftbit.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"driftbit.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Driftbit   /   Kelp salvage     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"driftbit-v0.1.0-contact-sheet.png")

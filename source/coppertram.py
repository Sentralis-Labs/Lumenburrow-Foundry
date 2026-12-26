"""Draw sixteen coppertram tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/coppertram")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["pavement","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    blue,road,tie,spark,iron,copper="#554081","#202047","#754c6a","#c3ffef","#181431","#f89457"
    for y in range(32):
        for x in range(32):
            u,v=abs(2*x-31),abs(2*y-31)
            north_south=i&(1 if y<16 else 4)
            east_west=i&(8 if x<16 else 2)
            d=max(u,v) if i else 99
            if north_south:d=min(d,u)
            if east_west:d=min(d,v)
            inside=0<x<31 and 0<y<31
            seed=(x*13+y*37+x*y*5)%103

            c=blue if inside and (x%8==0 or y%8==0) else road
            axis=y if i==5 or (i!=10 and u<v) else x
            if d<=21:c=iron
            if d<=17 and i not in (5,10) and axis%5 in (2,3) and inside:c=tie
            if d in (9,11):c=copper if d==11 else spark
            if i in (5,10) and d<=17 and axis%8 in (3,4) and d not in (9,11):c=tie
            draw.point((x,y),fill=c)
    if i and i not in (5,10):
        draw.rectangle((7,7,24,24),fill=iron)
        draw.ellipse((8,8,23,23),fill=blue,outline=copper,width=2)
        draw.ellipse((12,12,19,19),fill=iron,outline=spark)
        for mask,box in ((1,(13,7,18,9)),(2,(22,13,24,18)),(4,(13,22,18,24)),(8,(7,13,9,18))):
            if i&mask:draw.rectangle(box,fill=spark)
    if i==10:
        # Flush pedestrian crossing between the rails and on both approaches.
        for x in (9,13,17,21):
            for a,b in ((1,9),(12,19),(22,30)):
                draw.rectangle((x,a,x+1,b),fill=spark)
        for y in (6,24):
            draw.rectangle((7,y,24,y+1),fill=copper)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["coppertram."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["pavement","tile","rail",name],
        theme=["streetcar","rail"], file=f"portable/coppertram/{name}.png",
        preview=f"portable/coppertram/{name}.png", version="0.1.0", style="pixel-art",
        source="source/coppertram.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"coppertram.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Streetcar Junction Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"coppertram-v0.1.0-contact-sheet.png")

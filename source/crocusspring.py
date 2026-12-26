"""Draw sixteen crocusspring tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/crocusspring")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["bulbs","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    earth,rich,hill,water,rim,leaf,bloom,tip="#713934","#9c5140","#d58954","#32898a","#7bd3b5","#528036","#aa60cf","#ffe6a1"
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

            c=earth
            if inside:
                c=rich if (x+2)%8<5 else earth
                if seed<9:c=hill
            if d<=13:c=earth
            if d<=11:c=hill
            if d<=7:c=water
            if d<=5 and inside and seed<15:c=rim
            draw.point((x,y),fill=c)
    for x in (5,26):
        for y in (5,26):
            draw.line((x-3,y,x,y+3,x+3,y),fill=leaf,width=2)
            draw.ellipse((x-2,y-3,x+2,y+1),fill=bloom)
            draw.line((x,y-2,x,y),fill=tip)
    if i==10:
        for x in (13,18):draw.rectangle((x,9,x+1,22),fill=earth)
        draw.rectangle((12,13,20,17),fill=hill)
    elif i and i!=5:
        draw.ellipse((9,9,22,22),fill=water,outline=rim)
        draw.arc((11,12,20,19),16,137,fill=rim)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["crocusspring."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["bulbs","tile","furrow",name],
        theme=["saffron","furrow"], file=f"portable/crocusspring/{name}.png",
        preview=f"portable/crocusspring/{name}.png", version="0.1.0", style="pixel-art",
        source="source/crocusspring.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"crocusspring.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Crocus Irrigation Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"crocusspring-v0.1.0-contact-sheet.png")

"""Draw sixteen snowcut tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/snowcut")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["snow","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    snow,shade,ice,ballast,tie,rail,glint="#e6f6f8","#bdd4e6","#83a6bf","#536078","#8d5840","#293046","#ccd8dc"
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
            c=snow
            if inside and seed<12:c=shade
            if d<=17:
                c=ballast if not inside or seed>27 else ice
                if inside and ((north_south and y%8 in (2,3,4)) or (east_west and x%8 in (2,3,4))):c=tie
                if d in (11,13):c=rail if d==13 else glint
            elif d<=19:c=ice
            elif d<=23:c=shade
            draw.point((x,y),fill=c)
    if i.bit_count()==1:
        for a,b in [(9,10),(21,22)]:
            draw.rectangle((a,9,b,22),fill=rail)
            draw.rectangle((9,a,22,b),fill=rail)
        draw.rectangle((11,12,20,19),fill=tie,outline=rail)
        for x in (12,16):draw.rectangle((x,14,x+1,17),fill="#ffc04b")
    if i.bit_count()>=3:
        draw.rectangle((10,10,21,21),outline=rail,width=2)
        draw.rectangle((12,12,19,19),fill=ice,outline=glint)
        draw.ellipse((14,14,17,17),fill=rail)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["snowcut."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["snow","tile","rail",name],
        theme=["winter","rail"], file=f"portable/snowcut/{name}.png",
        preview=f"portable/snowcut/{name}.png", version="0.1.0", style="pixel-art",
        source="source/snowcut.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"snowcut.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Snowbound Rail Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"snowcut-v0.1.0-contact-sheet.png")

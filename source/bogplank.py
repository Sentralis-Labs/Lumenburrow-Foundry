"""Draw sixteen bogplank tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/bogplank")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["marsh","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    pool,wave,log,plank,pale,reed,fern,rust="#144653","#25696b","#442937","#ab6040","#e9ad69","#56904f","#9aba58","#f9d28c"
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

            c=pool
            if inside and (x+5*y*y)%27<6:c=wave
            if d<=21:
                c=log
                if d<=17:
                    vertical=v>17 or (u<=17 and v<=17 and i in (1,4,5))
                    a,b=(x,y) if vertical else (y,x)
                    if b%5!=0 or not inside:
                        c=plank
                        if inside and (b%5==1 or seed<5):c=pale
                    if not inside:c=plank
                    if inside and abs(2*a-31)==13 and b%5==3:c=log
            draw.point((x,y),fill=c)
    for x,y in ((3,4),(27,27)):
        draw.ellipse((x-2,y-2,x+2,y+1),fill=reed)
        draw.line((x,y,x+2,y-2),fill=fern)
    if i:
        for x in (5,26):
            for y in (5,26):
                draw.ellipse((x-2,y-2,x+2,y+2),fill=log)
                draw.ellipse((x-1,y-2,x+1,y),fill=rust)
    if i.bit_count()==1:
        draw.line((10,16,21,16),fill=log,width=2)
        draw.rectangle((14,13,17,20),fill=pale)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["bogplank."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["marsh","tile","boardwalk",name],
        theme=["wetlands","boardwalk"], file=f"portable/bogplank/{name}.png",
        preview=f"portable/bogplank/{name}.png", version="0.1.0", style="pixel-art",
        source="source/bogplank.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"bogplank.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Marsh Boardwalk Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"bogplank-v0.1.0-contact-sheet.png")

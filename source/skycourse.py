"""Draw sixteen skycourse tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/skycourse")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["cloud","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    sky,cloud,wind,trail,ruby,amber="#83d1f7","#fff9df","#b1f5ff","#5493db","#d33252","#ffbd52"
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

            c=sky
            if d<=17:
                c=trail
                if inside and d in (5,13) and (x+y)%10<5:c=wind
            elif d==19:c=cloud
            draw.point((x,y),fill=c)
    for x,y in ((1,2),(24,25)):
        draw.ellipse((x,y+1,x+6,y+4),fill=cloud)
        draw.ellipse((x+1,y-1,x+4,y+3),fill=cloud)
    if i:
        for x,y in ((5,6),(26,25)):
            draw.polygon([(x-3,y+1),(x,y-4),(x+3,y+1),(x,y+4)],fill=ruby)
            draw.rectangle((x-1,y-1,x+1,y+1),fill=amber)
    if i.bit_count()!=2 and i:
        draw.ellipse((10,10,21,21),outline=amber,width=2)
        draw.line((12,11,15,10),fill=cloud,width=2)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["skycourse."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["cloud","tile","course",name],
        theme=["dragon","course"], file=f"portable/skycourse/{name}.png",
        preview=f"portable/skycourse/{name}.png", version="0.1.0", style="pixel-art",
        source="source/skycourse.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"skycourse.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Dragon Air Race Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"skycourse-v0.1.0-contact-sheet.png")

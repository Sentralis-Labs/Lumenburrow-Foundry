"""Draw sixteen orbitchart tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/orbitchart")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["nebula","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    sky,cloud,glow,core,flare="#211839","#3f255b","#7962c3","#65f5fc","#ffcd68"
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
            if inside and (x+y//2)%17<6:c=cloud
            if inside and seed<4:c=glow
            if d<=5:c=glow
            if d==1:c=core
            draw.point((x,y),fill=c)
    if i:
        r=2+i.bit_count()
        draw.polygon([(15-r,15),(14,14),(15,15-r),(17,14),(16+r,16),(17,17),(16,16+r),(14,17)],fill=flare)
        draw.rectangle((14,14,17,17),fill="#fff3db")
    for x,y in ((6,5),(25,23)):
        draw.line((x-1,y,x+1,y),fill=core)
        draw.line((x,y-2,x,y+2),fill=core)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["orbitchart."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["nebula","tile","constellation",name],
        theme=["planetarium","constellation"], file=f"portable/orbitchart/{name}.png",
        preview=f"portable/orbitchart/{name}.png", version="0.1.0", style="pixel-art",
        source="source/orbitchart.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"orbitchart.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Planetarium Star Map Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"orbitchart-v0.1.0-contact-sheet.png")

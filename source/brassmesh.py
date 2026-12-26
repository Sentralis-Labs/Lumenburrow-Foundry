"""Draw sixteen brassmesh tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/brassmesh")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["brass","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    metal,shadow,brass,steel,bronze,shine="#37405c","#211e34","#ffc756","#868499","#cb682b","#ffecae"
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

            c=metal if inside and x%16 and y%16 else shadow
            if d<=3:c=steel
            elif d<=5:c=shadow
            elif d<=9:c=bronze if inside and (y if u<v else x)%8<3 else shadow
            draw.point((x,y),fill=c)
    for x in (4,25):
        for y in (4,25):
            draw.rectangle((x,y,x+1,y+1),fill=steel)
    if i:
        draw.ellipse((8,8,23,23),fill=bronze)
        for x in (8,14,20):
            for y in (8,14,20):draw.rectangle((x,y,x+3,y+3),fill=brass)
        draw.ellipse((10,10,21,21),fill=brass)
        draw.ellipse((12,12,19,19),fill=shadow)
        draw.rectangle((14,14,17,17),fill=shine)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["brassmesh."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["brass","tile","axle",name],
        theme=["clock","axle"], file=f"portable/brassmesh/{name}.png",
        preview=f"portable/brassmesh/{name}.png", version="0.1.0", style="pixel-art",
        source="source/brassmesh.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"brassmesh.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Clock Tower Gear Train Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"brassmesh-v0.1.0-contact-sheet.png")

"""Draw sixteen ropewalk tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/ropewalk")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["sea","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    sea,tide,wake,rope,pine,oak,tar="#124668","#17778b","#5ac6c5","#ffdf8c","#bb6839","#dd9651","#502f39"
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
            c=sea
            if inside and (y+((x//4)**2)%5)%8<2:c=tide
            if inside and seed in (4,25,82):c=wake
            if d<=17:
                along=x if u>17 else y
                cross=y if u>17 else x
                if not inside:along=0
                c=tar if along%6==1 else pine if (along//6)%2 else oak
                if inside and along%6 in (2,3) and seed<56:c=oak
                if cross in (8,23) and along%6==4:c=tar
            elif d<=19:c=rope
            elif d<=21:c=tar
            draw.point((x,y),fill=c)
    if i:
        for x in (5,26):
            for y in (5,26):
                draw.ellipse((x-2,y-2,x+2,y+2),fill=tar)
                draw.ellipse((x-1,y-2,x+1,y),fill=rope)
    if i.bit_count()==1:
        draw.ellipse((10,10,21,21),outline="#ec4943",width=3)
        for x,y in [(15,10),(15,19),(10,15),(19,15)]:draw.rectangle((x,y,x+2,y+2),fill="#fff7d7")
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["ropewalk."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["sea","tile","pontoon",name],
        theme=["coastal sailing","pontoon"], file=f"portable/ropewalk/{name}.png",
        preview=f"portable/ropewalk/{name}.png", version="0.1.0", style="pixel-art",
        source="source/ropewalk.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"ropewalk.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Harbor Pontoon Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"ropewalk-v0.1.0-contact-sheet.png")

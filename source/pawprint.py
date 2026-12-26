"""Draw sixteen pawprint tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pawprint")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["scrub","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    ochre,dirt,sand,reeds,shade,bark="#c18a3a","#e6ac54","#ffda80","#efba3e","#82522d","#583333"
    for y in range(32):
        for x in range(32):
            u,v=abs(2*x-31),abs(2*y-31)
            north_south=i&(1 if y<16 else 4)
            east_west=i&(8 if x<16 else 2)
            d=max(u,v) if i else 99
            if north_south:d=min(d,u)
            if east_west:d=min(d,v)
            inside=0<x<31 and 0<y<31
            seed=((x*5309 ^ y*3889 ^ (x*y*137))>>2)%103
            c=reeds if inside and seed<11 else ochre
            if d<=19:
                c=sand if d<=15 else dirt
                if inside and seed<12:c=dirt if d<17 else ochre
            elif inside and d<=21:c=shade if seed<55 else ochre
            draw.point((x,y),fill=c)
    if i:
        for x,y in [(3,4),(26,26),(26,4),(3,26)]:
            draw.line((x-1,y-1,x+1,y+2,x+3,y-2),fill=shade)
            draw.line((x+1,y+1,x+1,y-2),fill=sand)
        for x,y in ([(16,16)] if i.bit_count()>2 else [(12,18),(20,11)]):
            draw.ellipse((x-2,y,x+2,y+3),fill=shade)
            for dx in (-3,0,3):
                j=y-4+abs(dx)//2
                draw.rectangle((x+dx-1,j,x+dx,j+1),fill=bark)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["pawprint."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["scrub","tile","track",name],
        theme=["savanna","track"], file=f"portable/pawprint/{name}.png",
        preview=f"portable/pawprint/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pawprint.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"pawprint.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Savanna Game Trail Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pawprint-v0.1.0-contact-sheet.png")

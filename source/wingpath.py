"""Draw sixteen wingpath tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/wingpath")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["obsidian","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    slab,stud,ink,rim,glass,moon,amber="#241c39","#513762","#181428","#cf8653","#863884","#b0f4ec","#ffe993"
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

            c=stud if inside and (x+y)%9==1 else slab
            if d<=19:c=ink
            if d in (15,17):c=rim
            if d<=11:c=glass
            if d<=9 and inside:
                m=abs((x+2)%8-4)+abs((y+2)%8-4)
                if m==3:c=ink
                if m<2:c=moon
            draw.point((x,y),fill=c)
    if i:
        draw.polygon([(6,16),(16,6),(25,16),(16,25)],fill=ink,outline=amber)
        if i==10:
            draw.ellipse((11,12,20,19),fill=moon)
            draw.ellipse((14,13,17,18),fill=ink)
        elif i==5:
            draw.polygon([(13,16),(16,10),(19,16),(16,22)],fill=amber)
        else:
            for s in (-1,1):
                draw.polygon([(16,16),(16+s*4,12),(16+s*5,16),(16+s*2,19)],fill=moon)
            draw.line((16,13,16,19),fill=amber)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["wingpath."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["obsidian","tile","mosaic",name],
        theme=["sanctuary","mosaic"], file=f"portable/wingpath/{name}.png",
        preview=f"portable/wingpath/{name}.png", version="0.1.0", style="pixel-art",
        source="source/wingpath.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"wingpath.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Moth Sanctuary Mosaic Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"wingpath-v0.1.0-contact-sheet.png")

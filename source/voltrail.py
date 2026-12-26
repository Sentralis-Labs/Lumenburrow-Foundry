"""Draw sixteen voltrail tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/voltrail")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["board","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    base,slot,track,glow,hot,pin,lightpin,trace="#1a1736","#342457","#0f6678","#20dacf","#adfff1","#e059a5","#ffe0a4","#564783"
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
            c=slot if (x%8 in (0,7) or y%8 in (0,7)) else base
            if inside and x%8==y%8==3:c=trace
            if d<=3:c=hot if d==1 else glow
            elif d<=7:c=track
            elif d<=9:c=base
            elif d<=11:c=pin
            elif d<=13:c=trace
            draw.point((x,y),fill=c)
    if i.bit_count() in (1,3,4):
        draw.rectangle((9,9,22,22),fill=base,outline=trace)
        for q in (11,15,19):
            for side in (8,22):
                draw.rectangle((q,side,q+1,side+1),fill=lightpin)
                draw.rectangle((side,q,side+1,q+1),fill=lightpin)
        draw.rectangle((12,12,19,19),fill=track,outline=glow)
        draw.rectangle((14,14,17,17),fill=hot if i==15 else pin)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["voltrail."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["board","tile","circuit",name],
        theme=["science fiction","circuit"], file=f"portable/voltrail/{name}.png",
        preview=f"portable/voltrail/{name}.png", version="0.1.0", style="pixel-art",
        source="source/voltrail.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"voltrail.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Neon Circuit Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"voltrail-v0.1.0-contact-sheet.png")

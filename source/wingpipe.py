"""Draw sixteen wingpipe tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/wingpipe")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["shale","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    night,shale,slate,arch,fur,eyes="#171329","#3c304e","#554567","#867094","#b989b4","#ffc26c"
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
            c=shale
            if inside and ((x+y//4*3)%9==0 or y%6==0):c=slate
            if inside and seed<3:c=night
            if d<=21:c=arch
            if d<=17:c=slate
            if d<=13:c=night
            if d==19 and inside and seed%5==1:c=shale
            draw.point((x,y),fill=c)
    if i:
        for s in (-1,1):
            draw.polygon([(16,16),(16+s*6,11),(16+s*10,16),(16+s*6,15),(16+s*4,19)],fill=fur)
        draw.ellipse((13,13,18,20),fill=arch)
        for a in (14,17):draw.point((a,15),fill=eyes)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["wingpipe."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["shale","tile","passage",name],
        theme=["bat","passage"], file=f"portable/wingpipe/{name}.png",
        preview=f"portable/wingpipe/{name}.png", version="0.1.0", style="pixel-art",
        source="source/wingpipe.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"wingpipe.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Gothic Bat Passage Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"wingpipe-v0.1.0-contact-sheet.png")

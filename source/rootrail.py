"""Draw sixteen rootrail tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/rootrail")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["gravel","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    gravel,shale,ore,bed,tie,iron,silver,brass="#44354a","#655064","#96624e","#2a2337","#ae6544","#697889","#b3c3ca","#ffcc68"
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

            c=gravel
            if inside and seed<27:c=shale if seed>4 else ore
            if d<=23:c=bed
            if (north_south and u<=19 and y%8 in (2,3,4)) or (east_west and v<=19 and x%8 in (2,3,4)):
                c=tie
            if i and max(u,v)<=17 and i not in (5,10):
                c=ore if (x+y)%5 else tie
            if north_south and u in (11,13,15):c=iron if u!=13 else silver
            if east_west and v in (11,13,15):c=iron if v!=13 else silver
            draw.point((x,y),fill=c)
    if i not in (0,5,10):
        draw.ellipse((6,6,25,25),fill=iron,outline=bed)
        draw.ellipse((8,8,23,23),fill=ore,outline=silver)
        for bit,x,y in [(1,16,6),(2,25,16),(4,16,25),(8,6,16)]:
            if i&bit:draw.line((16,16,x,y),fill=brass,width=3)
        draw.ellipse((12,12,19,19),fill=bed,outline=iron)
        draw.rectangle((15,15,16,16),fill=brass)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["rootrail."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["gravel","tile","rail",name],
        theme=["mine","rail"], file=f"portable/rootrail/{name}.png",
        preview=f"portable/rootrail/{name}.png", version="0.1.0", style="pixel-art",
        source="source/rootrail.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"rootrail.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Mine Cart Track Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"rootrail-v0.1.0-contact-sheet.png")

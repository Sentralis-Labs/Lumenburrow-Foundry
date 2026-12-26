"""Draw sixteen bookmaze tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/bookmaze")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["parquet","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    floor,boards,edge,oak,gold="#a36546","#bb7a51","#492135","#783739","#ffcb71"
    tomes=["#245751","#ce5142","#546594","#73305b"]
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

            c=boards if inside and ((x//4+y//4)%2) else floor
            if inside and (x%4==0 or y%4==0):c=oak
            along=y if i==5 or (i!=10 and u<v) else x
            if d<=17:c=edge
            if d in (7,15):c=oak
            if d in (1,3,5,9,11,13) and along%4:
                c=tomes[along//4%4]
                if d in (5,13) and along%4!=3:c=gold
            if d<=17 and not inside:c=edge
            draw.point((x,y),fill=c)
    if i and i not in (5,10):
        draw.rectangle((7,7,24,24),fill=edge)
        draw.rectangle((9,9,22,22),outline=gold)
        draw.polygon([(11,12),(15,14),(20,12),(20,18),(16,20),(11,18)],fill=gold)
        draw.line((16,14,16,19),fill=oak)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["bookmaze."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["parquet","tile","bookcase",name],
        theme=["enchanted","bookcase"], file=f"portable/bookmaze/{name}.png",
        preview=f"portable/bookmaze/{name}.png", version="0.1.0", style="pixel-art",
        source="source/bookmaze.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"bookmaze.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Enchanted Library Shelf Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"bookmaze-v0.1.0-contact-sheet.png")

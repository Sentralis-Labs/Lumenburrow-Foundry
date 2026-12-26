"""Draw sixteen leafhold tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/leafhold")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["leaves","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    canopy,lightleaf,shade,post,beam,trim,gold,ring="#32704d","#579043","#205241","#442939","#925032","#d18745","#fed071","#ffb056"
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

            c=canopy
            if inside:
                a=(x//2+y//3*7+(x//3)*(y//2)*3)%17
                if a<4:c=lightleaf
                elif a>12:c=shade
            if d<=11:
                axis=x if u>=v else y
                c=beam if not inside or axis%4 in (0,3) else trim
                if d in (7,9):c=post if d==9 else ring
            elif d<=15:c=post
            elif d<=19:c=shade
            draw.point((x,y),fill=c)
    if i:
        for x,y in [(16,5),(26,16),(16,26),(5,16)]:
            if (x==16 and i&(1 if y==5 else 4)) or (y==16 and i&(2 if x==26 else 8)):
                draw.rectangle((x-2,y-2,x+1,y+1),fill=post)
                draw.rectangle((x-1,y-1,x,y),fill=gold)
    if i and i not in (5,10):
        for a,c in [(8,post),(10,trim),(11,beam),(12,post)]:
            draw.rectangle((a,a,31-a,31-a),fill=c)
        draw.rectangle((13,14,14,15),fill=gold)
        draw.rectangle((17,14,18,15),fill=gold)
        draw.rectangle((15,16,16,17),fill=ring)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["leafhold."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["leaves","tile","wall",name],
        theme=["fortress","wall"], file=f"portable/leafhold/{name}.png",
        preview=f"portable/leafhold/{name}.png", version="0.1.0", style="pixel-art",
        source="source/leafhold.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"leafhold.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Owl Fortress Wall Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"leafhold-v0.1.0-contact-sheet.png")

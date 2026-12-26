"""Draw sixteen drystack tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/drystack")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["heather","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    leaf,grass,peat,shade,stone,chalk,lichen="#618441","#92aa50","#574539","#615769","#92828a","#bda995","#b6c862"
    for y in range(32):
        for x in range(32):
            u,v=abs(2*x-31),abs(2*y-31)
            north_south=i&(1 if y<16 else 4)
            east_west=i&(8 if x<16 else 2)
            d=max(u,v) if i else 99
            if north_south:d=min(d,u)
            if east_west:d=min(d,v)
            inside=0<x<31 and 0<y<31
            seed=((x*5309 ^ y*3889 ^ (x*y*67))>>2)%103
            c=grass if inside and seed<13 else leaf
            if inside and seed==8:c="#db82a9"
            if d<=15:
                a,b=(y,x) if u>15 else (x,y)
                seam=(a-8)%6
                k=(b+4*((a-8)//6))%9
                c=shade if seam==0 or k==0 else chalk if seam==1 else stone
                if inside and seed<9 and seam>1 and k>0:c=lichen
                if not inside:c=stone if (a-8)%6 else shade
            elif d<=17:c=peat
            elif d<=19:c=lichen
            draw.point((x,y),fill=c)
    if i:
        for x,y in [(4,4),(25,25),(4,25),(25,4)]:
            draw.line((x,y+2,x+2,y-1),fill=grass,width=2)
            draw.rectangle((x,y-1,x+1,y+1),fill="#ab507d")
    if i.bit_count()>2:
        draw.rectangle((10,10,21,21),fill=shade)
        draw.rectangle((11,11,20,19),fill=stone)
        draw.rectangle((12,12,19,18),fill=lichen)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["drystack."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["heather","tile","wall",name],
        theme=["highland pasture","wall"], file=f"portable/drystack/{name}.png",
        preview=f"portable/drystack/{name}.png", version="0.1.0", style="pixel-art",
        source="source/drystack.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"drystack.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Highland Dry Stone Wall Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"drystack-v0.1.0-contact-sheet.png")

"""Draw sixteen skychain tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/skychain")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["cloud","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    skyblue,haze,cloud,bright,rope,plank,rim,post="#5684c7","#80afe2","#c9e4ff","#fff7df","#653953","#ba6145","#eea454","#613742"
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
            c=skyblue
            if inside and ((x-7)**2+(y-8)**2<33 or (x-13)**2+(y-9)**2<23 or (x-24)**2+(y-23)**2<24):
                c=cloud if (y%16)<10 else haze
            if d<=13:
                axis=y if north_south and v>13 else x if east_west and u>13 else y
                c=plank
                if axis%5==0 and inside:c=rope
                elif axis%5==1 and inside:c=rim
                elif inside and seed<7:c=rim
            elif d<=15:c=post
            elif d<=17:c=rim
            elif d<=19:c=rope
            draw.point((x,y),fill=c)
    if i:
        for x in (5,23):
            for y in (5,23):
                draw.rectangle((x,y,x+3,y+3),fill=post)
                draw.rectangle((x+1,y,x+2,y+2),fill=rim)
                draw.point((x+1,y),fill=bright)
    if i.bit_count()==1:
        draw.rectangle((11,11,20,20),fill=rope)
        draw.rectangle((12,12,19,19),fill=rim)
        draw.polygon([(15,12),(19,16),(15,19),(12,16)],fill=bright)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["skychain."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["cloud","tile","bridge",name],
        theme=["sky","bridge"], file=f"portable/skychain/{name}.png",
        preview=f"portable/skychain/{name}.png", version="0.1.0", style="pixel-art",
        source="source/skychain.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"skychain.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Sky Island Bridge Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"skychain-v0.1.0-contact-sheet.png")

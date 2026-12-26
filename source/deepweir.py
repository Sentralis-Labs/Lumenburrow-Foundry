"""Draw sixteen deepweir tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/deepweir")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["basalt","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    dark,rock,stone,grout,mud,slime,acid,foam="#15162a","#272447","#454163","#645375","#23513f","#51a635","#9bd73d","#edff75"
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
            a,b=(x+y//8*4)%8,y%8
            c=rock
            if a in (0,7) or b in (0,7):c=dark
            elif a==1 or b==1:c=stone
            if d<=11:
                c=slime if d>7 else acid
                if inside and seed in (1,4,11,21,67):c=foam
                if inside and seed%11==5:c=mud
            elif d<=13:c=mud
            elif d<=15:c=dark
            elif d<=21:
                c=grout if d==21 else stone
                if inside and seed<9:c=rock
            elif d<=23:c=dark
            draw.point((x,y),fill=c)
    if i.bit_count()==1:
        draw.ellipse((10,10,21,21),fill=rock,outline=dark)
        for x in (13,16,19):
            draw.line((x,12,x,19),fill=dark,width=2)
            draw.point((x,13),fill=acid)
    if i.bit_count()>=3:
        draw.ellipse((11,10,15,14),outline=foam)
        draw.ellipse((17,17,20,20),outline=foam)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["deepweir."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["basalt","tile","canal",name],
        theme=["dungeon","canal"], file=f"portable/deepweir/{name}.png",
        preview=f"portable/deepweir/{name}.png", version="0.1.0", style="pixel-art",
        source="source/deepweir.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"deepweir.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Dungeon Poison Canal Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"deepweir-v0.1.0-contact-sheet.png")

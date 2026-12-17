"""Draw sixteen kerbline tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/kerbline")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["asphalt","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    road,stone,edge,curb,strip,shade,grout,lit="#333649","#babeae","#e3e0bc","#737878","#faba50","#525667","#939b91","#fcf1cd"
    for y in range(32):
        for x in range(32):
            u,v=abs(2*x-31),abs(2*y-31)
            d=max(u,v) if i else 32
            if i&1 and y<16 or i&4 and y>=16:d=min(d,u)
            if i&2 and x>=16 or i&8 and x<16:d=min(d,v)
            a,b=x%8,y%8
            inside=0<x<31 and 0<y<31
            c=road
            if d<=15:
                c=stone
                if a in [0,7] or b in [0,7]:c=grout
                elif b==1 or a==1:c=edge
                if inside and (x+y*7)%53==0:c=grout
            elif d<=17:c=lit
            elif d<=21:
                c=curb if (x%8 in [0,7] or y%8 in [0,7]) else grout
            elif d<=23:c=shade
            elif d<=25:c=strip
            elif inside and (x*39+y*17)%23==3:c=shade
            draw.point((x,y),fill=c)
    if i in [1,2,4,8]:
        for r,c in [(5,curb),(4,edge),(3,shade)]:
            draw.ellipse((15-r,15-r,16+r,16+r),fill=c)
        for x in (14,16,18):
            draw.line((x,14,x,17),fill=curb)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["kerbline."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["asphalt","tile","terrain",name],
        theme=["modern","urban"], file=f"portable/kerbline/{name}.png",
        preview=f"portable/kerbline/{name}.png", version="0.1.0", style="pixel-art",
        source="source/kerbline.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"kerbline.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Kerbline   /   City sidewalks     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"kerbline-v0.1.0-contact-sheet.png")

"""Draw sixteen mintpool tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/mintpool")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["basin","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    grout,ochre,clay,cream,jade,deep,blue,foam="#704751","#d58c62","#ac5c4b","#faddac","#268280","#234865","#309baf","#93ebca"
    def dist(x,y):
        u,v=abs(2*x-31),abs(2*y-31)
        d=max(u,v,(u+v)*.63)
        if i&1 and y<16 or i&4 and y>=16:
            d=min(d,u)
        if i&2 and x>=16 or i&8 and x<16:
            d=min(d,v)
        return d
    for y in range(32):
        for x in range(32):
            d=dist(x,y)
            a,b=x%8,y%8
            c=grout
            if d<=13:
                c=blue
                if (y>1 and y<30 and dist(x,y-2)>13) or d>=12:
                    c=deep
                elif 1<y<30 and 1<x<30 and y%6==3 and (x+3*(y//6)+i)%11<5:
                    c=foam
                elif 1<y<30 and 1<x<30 and (x-2*(y//4))%13<4:
                    c=jade
            elif d<=16:
                c=jade
            elif d<=20:
                c=cream if (min(x,y,31-x,31-y)==0 or (x+y)%7) else ochre
            elif d<=22:
                c=clay
            elif a not in [0,7] and b not in [0,7]:
                c=clay if b==6 else ochre
                if abs(a-3.5)+abs(b-3.5)<2:
                    c=cream
            draw.point((x,y),fill=c)
    if i==0:
        for r,c in [(6,deep),(5,jade),(3,foam),(1,cream)]:
            draw.polygon([(15-r,15),(15,15-r),(16+r,16),(16,16+r)],fill=c)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["mintpool."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["basin","tile","terrain",name],
        theme=["interior","bathhouse"], file=f"portable/mintpool/{name}.png",
        preview=f"portable/mintpool/{name}.png", version="0.1.0", style="pixel-art",
        source="source/mintpool.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"mintpool.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Mintpool   /   Mosaic baths     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"mintpool-v0.1.0-contact-sheet.png")

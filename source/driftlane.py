"""Draw sixteen driftlane tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/driftlane")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["snow","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    snow,ice,bank,slush,base,lightstone,warm = "#e2effa","#aed2ed","#779ac6","#555d80","#896c69","#b99480","#e1b894"
    for y in range(32):
        for x in range(32):
            u,v=abs(2*x-31),abs(2*y-31)
            dist=100
            if i:
                dist=max(u,v)+(min(u,v)//3)
            if (i&1 and y<16) or (i&4 and y>=16):
                dist=min(dist,u)
            if (i&2 and x>=16) or (i&8 and x<16):
                dist=min(dist,v)
            inside=1<x<30 and 1<y<30
            if inside:
                dist+=((x//3+7*y//4+i*3)%5)-2
            c=snow
            if dist<=12:
                c=base
                m=(x+4*((y+4)//8%2))%8
                if (y+4)%8==1 or m==1:
                    c=slush
                elif (y+4)%8==2 or m==2:
                    c=warm
                else:
                    c=lightstone
            elif dist<=15:
                c=slush
            elif dist<=18:
                c=bank
            elif dist<=21:
                c=ice
            elif inside and (11*x+7*y+5*i)%97==1:
                c=ice
            draw.point((x,y),fill=c)
    if not i:
        for x,y in [(8,8),(21,20),(14,25)]:
            draw.line((x-4,y,x+4,y),fill=ice)
            draw.line((x-2,y-1,x+1,y-1),fill="#ffffff")
            draw.point((x+3,y),fill=bank)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["driftlane."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["snow","tile","terrain",name],
        theme=["village","winter"], file=f"portable/driftlane/{name}.png",
        preview=f"portable/driftlane/{name}.png", version="0.1.0", style="pixel-art",
        source="source/driftlane.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="winter and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"driftlane.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Driftlane   /   Snowy streets     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"driftlane-v0.1.0-contact-sheet.png")

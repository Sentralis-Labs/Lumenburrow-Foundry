"""Draw sixteen shellbay tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/shellbay")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["sea","nw","ne","north","se","shoals","east","inletsw","sw","west","reef","inletse","south","inletne","inletnw","beach"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    sea,reef,surf,foam,wet,sand,sun = "#20608b","#20899c","#48beb2","#ecfff3","#d8874a","#efb769","#ffda8a"
    nw,ne,se,sw=[int(bool(i & bit)) for bit in (1,2,4,8)]
    for y in range(32):
        for x in range(32):
            land=nw*(31-x)*(31-y)+ne*x*(31-y)+se*x*y+sw*(31-x)*y
            # Interior undulation fades completely at the shared borders.
            t=min(x,y,31-x,31-y,5)
            if i in (5,10):
                land-=26*t
            land+=t*((x//4+2*(y//5)+i)%7-3)
            c=sea if land<90 else reef if land<288 else surf if land<414 else foam if land<481 else wet if land<554 else sand if land<719 else sun
            draw.point((x,y),fill=c)
    for j in range(16):
        x=3+(j*11+i*3)%24
        y=3+(j*7+j*j+i*5)%26
        color=cell.getpixel((x,y))
        if color[:3]==(32,96,139):
            draw.line((x,y,x+3,y),fill=reef)
            if j%2:
                draw.point((x+1,y-1),fill=surf)
        elif color[:3]==(255,218,138):
            draw.line((x,y,x+1,y),fill=sand)
            if j%3==0:
                draw.point((x+2,y+1),fill=wet)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["shellbay."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["beach","tile","terrain",name],
        theme=["nature","coast"], file=f"portable/shellbay/{name}.png",
        preview=f"portable/shellbay/{name}.png", version="0.1.0", style="pixel-art",
        source="source/shellbay.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="coast and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"shellbay.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Shellbay   /   Tidal shores     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"shellbay-v0.1.0-contact-sheet.png")

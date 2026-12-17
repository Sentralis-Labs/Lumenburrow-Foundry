"""Draw sixteen leafroad tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/leafroad")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["moss","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    moss,base,bark,russet,copper,leaf,gold,red,lightgreen="#466244","#3c573d","#503135","#853a30","#bd5a25","#e38d32","#ffc452","#b13231","#567642"
    for y in range(32):
        for x in range(32):
            u,v=abs(2*x-31),abs(2*y-31)
            d=u*u+v*v if i else 4000
            if (i&1 and y<=15) or (i&4 and y>=16):d=min(d,u*u)
            if (i&2 and x>=16) or (i&8 and x<=15):d=min(d,v*v)
            border=x in (0,31) or y in (0,31)
            h=(x*13+y*17+x*y*2)%23
            r=0 if border else (h-11)*6
            c=moss if border or h>1 else base
            if d<392+r:c=bark
            if d<296+r:c=russet
            if d<177+r:c=copper if border or h%4 else leaf
            draw.point((x,y),fill=c)
    for j in range(12 if i else 2):
        x=3+(j*7+i*3)%26
        y=3+(j*9+j*j+i*13)%26
        if x<4 or y<4 or x>27 or y>27:continue
        if cell.getpixel((x,y))[:3] in ((70,98,68),(48,67,56)):
            draw.line((x-1,y+1,x+1,y-1),fill=lightgreen)
        else:
            s=1 if j%2 else -1
            draw.polygon([(x-2*s,y+2),(x-2*s,y-1),(x+2*s,y-2),(x+s,y+1)],fill=[red,leaf,gold][j%3])
            draw.line((x-2*s,y+2,x,y),fill=russet)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["leafroad."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["moss","tile","terrain",name],
        theme=["woodland","autumn"], file=f"portable/leafroad/{name}.png",
        preview=f"portable/leafroad/{name}.png", version="0.1.0", style="pixel-art",
        source="source/leafroad.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"leafroad.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Leafroad   /   Autumn trails     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"leafroad-v0.1.0-contact-sheet.png")

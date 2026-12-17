"""Draw sixteen mazeglen tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/mazeglen")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["parterre","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    lawn,grass,shade,soil,dark,deep,mid,bright,tip,rose,gold="#94b349","#809e41","#698032","#bb8551","#143c31","#215036","#377138","#639b39","#b3d64b","#df5261","#ffe181"
    for y in range(32):
        for x in range(32):
            u,v=abs(2*x-31),abs(2*y-31)
            d=max(u,v,u+v-11) if i else 70
            if i&1 and y<16 or i&4 and y>=16:d=min(u,d)
            if i&2 and x>=16 or i&8 and x<16:d=min(v,d)
            border=x in (0,31) or y in (0,31)
            h=(x*5+y*7+x*y)%19
            c=lawn if border or h>2 else grass
            if d<=21:c=shade
            if d<=17:c=dark
            if d<=13:
                c=deep if border or h<10 else mid
            if d<=9:
                c=bright if border or h<12 else mid if h<16 else tip
            if d<=3:c=mid if h%3==2 and not border else bright
            cell.putpixel((x,y),(int(c[1:3],16),int(c[3:5],16),int(c[5:7],16),255))
    if i==0:
        for x,y in [(8,9),(22,20)]:
            draw.line((x-2,y-2,x,y),fill=shade)
            draw.line((x,y,x+2,y-3),fill=bright)
            draw.point((x+2,y-4),fill=gold)
    else:
        for x,y in [(12,14),(19,17),(15,20)]:
            draw.rectangle((x-1,y-1,x+1,y+1),fill=rose)
            draw.point((x,y),fill=gold)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["mazeglen."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["parterre","tile","terrain",name],
        theme=["garden","fantasy"], file=f"portable/mazeglen/{name}.png",
        preview=f"portable/mazeglen/{name}.png", version="0.1.0", style="pixel-art",
        source="source/mazeglen.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"mazeglen.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Mazeglen   /   Palace hedges     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"mazeglen-v0.1.0-contact-sheet.png")

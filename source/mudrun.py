"""Draw sixteen mudrun tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/mudrun")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["silt","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    earth,sand,mud,edge,foam,sea,deep,light,grass="#99593c","#b47b4e","#804831","#583735","#8ab899","#33706c","#295460","#55968a","#adb055"
    for y in range(32):
        for x in range(32):
            border=x in (0,31) or y in (0,31)
            u,v=abs(2*x-31),abs(2*y-31)
            dist=u*u+v*v if i else 9999
            if i&1 and y<16 or i&4 and y>=16:dist=min(dist,u*u)
            if i&2 and x>=16 or i&8 and x<16:dist=min(dist,v*v)
            phase=(x//3*5+y//4*7+i)%7
            if not border:dist+=18*(phase-3)
            c=earth
            if not border and ((x+y//3)%11<3 and y%5==1):c=sand
            if dist<528:c=mud
            if dist<419:c=edge
            if dist<341:c=foam
            if dist<265:c=sea
            if dist<116:c=deep
            if not border and dist<179 and (x//4+3*y+i)%13==0:c=light
            draw.point((x,y),fill=c)
    for j in range(3):
        x,y=[(3,4),(27,27),(4,27),(27,4)][(j+i)%4]
        draw.line((x-2,y,x+2,y),fill=mud)
        draw.line((x,y,x-1,y-2),fill=grass)
        draw.line((x+1,y,x+2,y-3),fill=grass)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["mudrun."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["silt","tile","terrain",name],
        theme=["shore","estuary"], file=f"portable/mudrun/{name}.png",
        preview=f"portable/mudrun/{name}.png", version="0.1.0", style="pixel-art",
        source="source/mudrun.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"mudrun.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Mudrun   /   Tidal channels     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"mudrun-v0.1.0-contact-sheet.png")

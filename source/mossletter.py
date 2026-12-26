"""Draw sixteen mossletter tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/mossletter")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["clover","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    moss,lime,petal,sand,rose,cream="#237150","#75b650","#ffe2ac","#d79264","#f97085","#fffbd1"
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

            c=moss
            if inside and ((x+2*y)%7<3 or seed<18):c=lime
            if d<=13:
                c=sand
                if inside and (x+3*(y//5))%7<6 and y%5!=0:c=petal
            elif d<=17:c=lime
            draw.point((x,y),fill=c)
    for x,y in [(5,5),(26,26),(5,25)]:
        for k,j in [(0,2),(0,-2),(2,0),(-2,0)]:
            draw.ellipse((x+k-1,y+j-1,x+k+1,y+j+1),fill=rose)
        draw.rectangle((x-1,y-1,x+1,y+1),fill=cream)
    if i.bit_count()!=2 and i:
        draw.rectangle((10,12,21,19),fill=cream,outline=sand)
        draw.line([(10,12),(15,16),(21,12)],fill=rose)
        draw.rectangle((14,15,17,17),fill=rose)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["mossletter."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["clover","tile","path",name],
        theme=["fairy","path"], file=f"portable/mossletter/{name}.png",
        preview=f"portable/mossletter/{name}.png", version="0.1.0", style="pixel-art",
        source="source/mossletter.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"mossletter.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Fairy Post Garden Path Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"mossletter-v0.1.0-contact-sheet.png")

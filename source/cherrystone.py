"""Draw sixteen cherrystone tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/cherrystone")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["moss","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    grass,leaf,rock,base,stone,light,pink,petal="#386349","#85ad62","#52536c","#343051","#868699","#bfbbb7","#ed7088","#ffb0c0"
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

            c=leaf if inside and seed<22 else grass
            if d<=17:c=base
            if d<=15:c=rock
            along=y if i==5 or (i!=10 and u<v) else x
            if d<=13 and along%8!=0 and along!=31:
                c=stone if inside else rock
                if along%8==1:c=light
            draw.point((x,y),fill=c)
    if i and i!=10:
        draw.ellipse((7,7,24,24),fill=base)
        draw.ellipse((8,8,23,22),fill=light)
        draw.ellipse((9,10,22,22),fill=stone)
    if i and i not in (10,5):
        for x,y in [(16,12),(20,15),(18,19),(14,19),(12,15)]:
            draw.ellipse((x-2,y-2,x+2,y+2),fill=petal)
        draw.rectangle((14,14,17,17),fill=pink)
    for x,y in ((4,5),(26,3),(24,27),(5,25)):
        draw.line((x,y,x+2,y-1),fill=pink,width=2)
        draw.point((x+2,y-1),fill=petal)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["cherrystone."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["moss","tile","path",name],
        theme=["cherry","path"], file=f"portable/cherrystone/{name}.png",
        preview=f"portable/cherrystone/{name}.png", version="0.1.0", style="pixel-art",
        source="source/cherrystone.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"cherrystone.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Cherry Garden Stepping Stone Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"cherrystone-v0.1.0-contact-sheet.png")

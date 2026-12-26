"""Draw sixteen coachyard tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/coachyard")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["straw","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    hay,reed,earth,nut,oak,gilt="#d69451","#ffda86","#bb6a3c","#642837","#9f4831","#ffc476"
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

            c=hay
            if inside and seed<15:c=reed if seed<9 else earth
            if d<=9:c=nut
            if d<=7:c=oak
            if d==5:c=gilt
            if d<=1:c=earth
            draw.point((x,y),fill=c)
    if i:
        draw.rectangle((9,9,22,22),fill=nut)
        draw.rectangle((10,10,21,20),fill=oak,outline=gilt)
        if i==10:
            draw.polygon([(12,13),(16,16),(19,13),(19,18),(12,18)],fill=reed)
        elif i==5:
            draw.rectangle((14,11,17,19),fill=nut)
            draw.ellipse((14,13,17,16),fill=reed)
        else:
            draw.arc((12,11,19,18),0,180,fill=gilt,width=2)
            for x in (12,18):draw.rectangle((x,12,x+1,15),fill=gilt)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["coachyard."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["straw","tile","fence",name],
        theme=["stable","fence"], file=f"portable/coachyard/{name}.png",
        preview=f"portable/coachyard/{name}.png", version="0.1.0", style="pixel-art",
        source="source/coachyard.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"coachyard.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Stable Yard Fence Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"coachyard-v0.1.0-contact-sheet.png")

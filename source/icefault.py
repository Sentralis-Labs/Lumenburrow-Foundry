"""Draw sixteen icefault tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/icefault")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["snow","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    snow,sky,ice,rim,water,trench="#d0f5ff","#b9e0f4","#93cde5","#66b8dc","#307bc2","#233e87"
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

            c=snow
            if inside and (seed<7 or (x+2*y)%19<2):c=sky
            if i:
                along=y if u<v else x
                skew=(0,1,2,3,1,-1,-2,-2,-1,0,2,1,1,0,0,0)[min(along,31-along)]
                if d<=17:c=ice
                if d<=13:c=rim
                if d<=11 and (max(u,v)<=11 or (north_south if u<v else east_west)):
                    h=abs((x if u<v else y)-15.5-skew)
                    c=trench if h<=1.5 else water if h<=3.5 else sky
            draw.point((x,y),fill=c)
    if i==10:
        draw.polygon([(12,12),(17,8),(22,14),(18,19),(11,17)],fill=snow,outline=ice)
    elif i==5:
        draw.line((10,9,6,16,8,17,4,24),fill=rim,width=2)
    elif i:
        draw.polygon([(10,13),(16,9),(21,14),(19,20),(14,22),(10,18)],fill=trench)
        draw.line((12,15,15,13,18,14),fill=water)
        draw.line((13,17,16,18),fill=ice)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["icefault."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["snow","tile","fracture",name],
        theme=["polar","fracture"], file=f"portable/icefault/{name}.png",
        preview=f"portable/icefault/{name}.png", version="0.1.0", style="pixel-art",
        source="source/icefault.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"icefault.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Polar Ice Fracture Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"icefault-v0.1.0-contact-sheet.png")

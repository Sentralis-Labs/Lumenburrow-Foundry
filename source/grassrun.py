"""Draw sixteen grassrun tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/grassrun")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["grass","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    sod,leaf,deep,dirt,stone,oak,clay,white="#549647","#98bd51","#32633c","#ebbe73","#ffdb95","#b46533","#cc8b47","#fff2c1"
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

            c=sod
            if inside and seed<28:c=leaf if seed>10 else deep
            if d<=19:c=deep
            if d<=17:c=clay
            if d<=13:c=dirt
            if d<=11 and inside and seed<14:c=stone
            draw.point((x,y),fill=c)
    def track(x,y):
        draw.polygon([(x-3,y-1),(x-1,y),(x,y-3),(x+1,y),(x+3,y-1),(x,y+3)],fill=oak)
    if i==5:
        track(14,11)
        track(18,20)
    elif i==10:
        draw.line((8,20,21,13),fill=oak,width=2)
        draw.polygon([(11,17),(18,9),(24,9),(22,15),(12,19)],fill=white)
        draw.line((11,18,21,12),fill=clay)
    elif i:
        track(16,16)
    else:
        for x,y in [(6,12),(19,7),(24,23)]:
            draw.ellipse((x-2,y-2,x+2,y+2),fill=white)
            draw.point((x,y),fill=clay)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["grassrun."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["grass","tile","trail",name],
        theme=["goose","trail"], file=f"portable/grassrun/{name}.png",
        preview=f"portable/grassrun/{name}.png", version="0.1.0", style="pixel-art",
        source="source/grassrun.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"grassrun.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Goose Meadow Trail Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"grassrun-v0.1.0-contact-sheet.png")

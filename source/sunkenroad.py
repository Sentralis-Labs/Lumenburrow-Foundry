"""Draw sixteen sunkenroad tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/sunkenroad")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["moss","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    moss,deep,leaf,cut,stone,gold,shadow,lime="#235543","#153739","#50894a","#243435","#899775","#ffd26d","#536862","#9fc153"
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
            if inside:
                if (x//3+y//2*7)%8<2:c=deep
                if seed<18:c=leaf
            if d<=23:
                c=cut
                if d<=19:
                    a=(x+4*(y//6%2))%9
                    b=y%6
                    c=shadow if b==5 or a==0 else stone
                    if b==0 or a==1:c=cut
                    if inside and d>=15 and seed<38:c=leaf
                    if not inside:c=stone
                elif inside and seed<39:c=deep
            draw.point((x,y),fill=c)
    for x,y in ((4,26),(26,5)):
        draw.polygon([(x-2,y-3),(x+2,y),(x+2,y+3),(x-1,y+1)],fill=lime)
        draw.line((x+3,y-2,x-1,y+2),fill=leaf,width=2)
    if i.bit_count() in (1,3,4):
        draw.polygon([(16,8),(24,16),(16,24),(8,16)],fill=deep,outline=cut)
        draw.polygon([(16,11),(21,16),(16,21),(11,16)],fill=gold)
        draw.rectangle((14,14,18,18),fill=moss)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["sunkenroad."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["moss","tile","paving",name],
        theme=["rainforest","paving"], file=f"portable/sunkenroad/{name}.png",
        preview=f"portable/sunkenroad/{name}.png", version="0.1.0", style="pixel-art",
        source="source/sunkenroad.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"sunkenroad.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Rainforest Ruin Path Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"sunkenroad-v0.1.0-contact-sheet.png")

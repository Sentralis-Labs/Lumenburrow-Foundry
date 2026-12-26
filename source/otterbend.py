"""Draw sixteen otterbend tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/otterbend")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["bank","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    grass,leaf,sand,rock,river,deep,foam,shade="#82ad5e","#659450","#e6ba75","#935834","#48b7b0","#318f9d","#bdf4da","#377d63"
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

            if i:
                d=round(((u if not north_south else 0)**2+(v if not east_west else 0)**2)**.5) if not (north_south or east_west) else d
                if inside and 4<x<27 and 4<y<27:d+=((x//4+2*(y//4))%3)-1
            c=grass
            if inside and (x*x+5*y*y+13*x*y)%71<7:c=leaf
            if d<=8:c=deep
            elif d<=13:c=river
            elif d<=15:c=foam
            elif d<=18:c=sand
            elif d<=20:c=rock
            elif d<=23:c=shade
            draw.point((x,y),fill=c)
    if i:
        for x,y in [(4,6),(24,24)]:
            draw.ellipse((x-2,y-1,x+2,y+2),fill=shade)
            draw.ellipse((x-1,y-2,x+2,y),fill="#adc297")
        draw.line((12,14,15,14),fill=river)
        draw.line((17,17,19,17),fill=foam)
    if i.bit_count()==1:
        draw.ellipse((11,11,20,20),fill=shade)
        draw.ellipse((11,10,20,18),fill=grass)
        draw.polygon([(16,15),(20,12),(21,16)],fill=river)
        draw.rectangle((13,11,15,13),fill="#ffdc93")
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["otterbend."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["bank","tile","creek",name],
        theme=["river","creek"], file=f"portable/otterbend/{name}.png",
        preview=f"portable/otterbend/{name}.png", version="0.1.0", style="pixel-art",
        source="source/otterbend.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"otterbend.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Otter Creek Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"otterbend-v0.1.0-contact-sheet.png")

"""Draw sixteen lambent tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/lambent")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["sky","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    night,star,mist,vapor,shine,dusk="#30265b","#ffdb73","#927cea","#c3c1ff","#effeff","#57469e"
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
            c=star if inside and seed==7 else night
            wave=(x if u<v else y)%8
            contour=d+(2 if inside and wave in (0,1,7) else 0)
            if contour<=23:
                c=dusk if contour>21 else mist if contour>17 else vapor if contour>11 else shine
                if inside and contour<15 and (x+2*y)%17==0:c=vapor
            draw.point((x,y),fill=c)
    if i:
        for x,y in [(6,6),(25,25),(6,25),(25,6)]:
            draw.ellipse((x-2,y-2,x+2,y+2),fill=mist)
            draw.line((x-1,y-1,x+1,y-1),fill=shine)
    if i.bit_count() in (1,4):
        draw.polygon([(15,8),(18,14),(24,16),(18,18),(16,24),(13,18),(8,16),(13,14)],fill="#e59a54")
        draw.polygon([(15,11),(18,16),(16,20),(13,16)],fill=star)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["lambent."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["sky","tile","cloud",name],
        theme=["sky whale","cloud"], file=f"portable/lambent/{name}.png",
        preview=f"portable/lambent/{name}.png", version="0.1.0", style="pixel-art",
        source="source/lambent.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"lambent.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Floating Cloud Trail Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"lambent-v0.1.0-contact-sheet.png")

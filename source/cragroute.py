"""Draw sixteen cragroute tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/cragroute")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["cairn","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    slate,shale,rock,sand,sun,moss="#343652","#555571","#9b8181","#d7ac87","#f8d490","#86b473"
    for y in range(32):
        for x in range(32):
            dx,dy=abs(x-15.5),abs(y-15.5)
            d=min(max(dx,dy)-1, (dx+dy)*.68)
            if (i&1 and y<16) or (i&4 and y>=16):
                d=min(d,dx)
            if (i&2 and x>=16) or (i&8 and x<16):
                d=min(d,dy)
            if d>10:
                continue
            c=slate if d>9 else shale if d>7 else rock if d>6 else sand
            if d<=6:
                if y<8 or y>23:
                    if y in (2,6,26,30):
                        c=rock
                    elif y in (1,5,25,29):
                        c=sun
                elif 2<x<29 and (x*3+y*7+i)%41==0:
                    c=sun
            elif 2<x<29 and 2<y<29:
                if d<=8 and (x+y*5)%9<3:
                    c=sun
                if d>8 and (x//3+y//2+i)%7==0:
                    c=moss
            draw.point((x,y),c)
    if i==0:
        for k in range(3):
            draw.rectangle((9+2*k,19-4*k,22-2*k,22-4*k),fill=shale)
            draw.rectangle((10+2*k,18-4*k,21-2*k,19-4*k),fill=sun)
    elif i.bit_count()==1:
        draw.polygon([(16,11),(20,16),(16,20),(12,16)],fill=rock)
        draw.rectangle((15,14,17,17),fill=sun)
    bounds = cell.getbbox()
    if not bounds or cell.getpixel((0,0))[3]:
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["cragroute."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["cairn","tile","terrain",name],
        theme=["alpine","mountain"], file=f"portable/cragroute/{name}.png",
        preview=f"portable/cragroute/{name}.png", version="0.1.0", style="pixel-art",
        source="source/cragroute.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="mountain and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"cragroute.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Cragroute   /   Mountain trails     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"cragroute-v0.1.0-contact-sheet.png")

"""Draw sixteen domewire tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/domewire")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["deck","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    plate,iron,rivet,core,copper,gold,glow="#425275","#242941","#7081a0","#141d30","#b75c42","#ecad59","#77e5cd"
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
            c=plate
            if inside:
                if x in (2,16,29) or y in (2,29):c=iron
                if x in (4,13,19,27) and y in (4,12,19,27):c=rivet
                if (x+y)%8==0 and abs(y-16)<4 and x%16 in range(4,12):c=iron
            if d<=15:c=core
            if d in (11,13):c=rivet
            if d in (5,7):c=copper
            if d==3:c=gold
            if d==1:c=glow
            if d<=7 and inside and (y if u<v else x)%6==4:c=iron
            draw.point((x,y),fill=c)
    if i:
        draw.ellipse((7,7,24,24),fill=core,outline=rivet,width=2)
        draw.ellipse((11,11,20,20),fill=glow,outline=copper,width=2)
        for x,y in ((15,9),(9,15),(21,15),(15,21)):draw.rectangle((x,y,x+1,y+1),fill=gold)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["domewire."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["deck","tile","cable",name],
        theme=["diving","cable"], file=f"portable/domewire/{name}.png",
        preview=f"portable/domewire/{name}.png", version="0.1.0", style="pixel-art",
        source="source/domewire.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"domewire.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Diving Station Cable Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"domewire-v0.1.0-contact-sheet.png")

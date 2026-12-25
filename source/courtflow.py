"""Draw sixteen courtflow tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/courtflow")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["basin","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    grout,clay,sand,cream,red,blue,pond,glint="#63443d","#bc6f46","#e3a566","#ffe19a","#9c4333","#153e57","#167c90","#7ddbc1"
    def tile(x,y,u,v,c):
        draw.rectangle((x,y,u,v),fill=c)
    def gem(x,y,r,c):
        draw.polygon([(x-r,y),(x,y-r),(x+r,y),(x,y+r)],c)
    tile(0,0,31,31,grout)
    for y in range(0,32,8):
        for x in range(0,32,8):
            tile(x+1,y+1,x+6,y+6,clay)
            tile(x+1,y+1,x+6,y+5,sand)
            tile(x+2,y+2,x+4,y+3,cream)
    # Port faces are fixed. Regions safely inside the tile carry individual features.
    for w,c in [(8,red),(7,cream),(5,blue),(4,pond)]:
        lo,hi=16-w,15+w
        tile(lo,lo,hi,hi,c)
        if i&1: tile(lo,0,hi,15,c)
        if i&2: tile(16,lo,31,hi,c)
        if i&4: tile(lo,16,hi,31,c)
        if i&8: tile(0,lo,15,hi,c)
    if i==0:
        tile(5,5,26,26,red)
        tile(6,6,25,25,cream)
        gem(15,15,12,red)
        tile(9,9,21,21,blue)
        gem(15,15,8,blue)
        gem(15,15,6,glint)
        gem(15,15,3,red)
        tile(14,14,16,16,cream)
    elif i==1:
        for x in (10,20):
            tile(x,17,x+2,25,blue)
            tile(x,20,x+2,21,sand)
        tile(12,20,19,25,clay)
        tile(13,20,18,22,red)
        tile(15,5,16,16,glint)
    elif i==2:
        draw.ellipse((4,7,21,24),fill=blue)
        draw.ellipse((6,9,19,22),fill=glint)
        tile(12,13,23,18,pond)
        gem(12,15,4,blue)
        gem(12,15,2,cream)
    elif i==4:
        for j in range(3):
            tile(7+j*2,6+j*3,24-j*2,9+j*3,red)
            tile(8+j*2,6+j*3,23-j*2,7+j*3,sand)
        tile(14,13,17,22,glint)
        tile(12,18,19,19,blue)
    elif i==8:
        for y in (9,19):
            tile(16,y,25,y+3,clay)
            tile(18,y,23,y+1,cream)
        for x in (13,16,19):
            tile(x,12,x+1,19,blue)
        tile(20,14,24,17,red)
    elif i in (3,6,9,12):
        x=9 if i&2 else 22
        y=22 if i&1 else 9
        if i==3:
            gem(x,y,7,red)
            gem(x,y,4,cream)
            gem(x,y,2,blue)
        if i==6:
            tile(6,5,13,12,blue)
            tile(8,6,11,12,glint)
            tile(8,9,19,11,blue)
        if i==9:
            for j in range(3):
                tile(15+j*3,17+j*3,25,18+j*3,clay)
                tile(24-j*3,14,25-j*3,18+j*3,red)
        if i==12:
            for u,v in ((20,7),(25,7),(25,12)):
                gem(u,v,3,red)
                gem(u,v,1,cream)
        tile(14,14,16,16,glint)
    elif i==5:
        for y in (7,13,19):
            tile(6,y,25,y+3,grout)
            tile(7,y,24,y+1,sand)
            for x in (9,21): tile(x,y,x+1,y+1,red)
    elif i==10:
        for x in (5,13,21):
            tile(x,13,x+4,14,glint)
            tile(x+3,17,x+6,18,glint)
    elif i==7:
        tile(9,12,17,19,blue)
        gem(12,15,5,cream)
        gem(12,15,3,red)
        tile(16,15,25,16,glint)
    elif i==11:
        for x in (9,15,21):
            tile(x,16,x+2,23,blue)
            tile(x,16,x+2,18,glint)
    elif i==13:
        for y in (6,12,18):
            tile(17,y,23,y+4,clay)
            tile(17,y,21,y+1,cream)
        tile(9,15,14,16,glint)
    elif i==14:
        tile(8,8,23,12,red)
        for x in (9,19):
            tile(x,9,x+3,15,blue)
            tile(x,9,x+3,10,cream)
        tile(14,12,17,22,glint)
    else:
        for r,c in [(9,cream),(8,blue),(6,pond),(3,glint)]:
            gem(15,15,r,c)
        tile(14,14,16,16,cream)
    if not i: signatures=set()
    variants={cell.rotate(angle).tobytes() for angle in (0,90,180,270)}
    assert signatures.isdisjoint(variants)
    signatures.update(variants)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["courtflow."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["basin","tile","terrain",name],
        theme=["interior","courtyard"], file=f"portable/courtflow/{name}.png",
        preview=f"portable/courtflow/{name}.png", version="0.1.0", style="pixel-art",
        source="source/courtflow.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"courtflow.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Caravanserai Courtyard Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"courtflow-v0.1.0-contact-sheet.png")

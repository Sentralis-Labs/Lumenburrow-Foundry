"""Draw sixteen cityjoin tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/cityjoin")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
labels="Plaza|North|East|NE bend|South|Vertical|SE bend|T east|West|NW bend|Horizontal|T north|SW bend|T west|T south|Crossing".split("|")
for i, name in enumerate(["plaza","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    base,pale,curb,road,line,paint,gold,sea,drain="#687486","#c1c5bf","#e4ded2","#384255","#646e81","#f8f3cc","#ffb448","#39a991","#273143"
    def tile(x,y,u,v,c):
        draw.rectangle((x,y,u,v),fill=c)
    tile(0,0,31,31,base)
    for x in range(0,32,8):
        for y in range(0,32,8):
            tile(x+1,y+1,x+6,y+6,pale)
    for r,c in [(11,curb),(10,drain),(9,road)]:
        lo=16-r
        hi=15+r
        if i:
            tile(lo,lo,hi,hi,c)
        if i&1: tile(lo,0,hi,15,c)
        if i&2: tile(16,lo,31,hi,c)
        if i&4: tile(lo,16,hi,31,c)
        if i&8: tile(0,lo,15,hi,c)
    def stripes(x,y,vertical):
        for j in range(5):
            if vertical: tile(x,y+j*3,x+4,y+j*3+1,paint)
            else: tile(x+j*3,y,x+j*3+1,y+4,paint)
    if i==0:
        tile(7,7,24,24,curb)
        tile(8,8,23,23,sea)
        for a,b in [(11,11),(18,12),(14,18)]:
            tile(a,b,a+2,b+2,gold)
    elif i in (1,2,4,8):
        if i==1:
            stripes(9,6,False)
            tile(10,20,21,21,gold)
        elif i==2:
            tile(11,9,12,22,paint)
            tile(14,9,16,11,sea)
            tile(14,20,16,22,sea)
        elif i==4:
            tile(9,9,22,10,gold)
            for j in range(4): tile(10+3*j,13,11+3*j,15,line)
        else:
            stripes(6,9,True)
            tile(18,10,20,21,sea)
            tile(21,10,22,21,paint)
    elif i in (3,6,9,12):
        x=21 if i&2 else 10
        y=10 if i&1 else 21
        a=1 if i&2 else -1
        b=-1 if i&1 else 1
        draw.line([(x-a*6,y+b*4),(x-a*6,y-b*3),(x-a*3,y-b*6),(x+a*4,y-b*6)],fill=gold,width=2)
        if i==3:
            for j in range(3): tile(8+2*j,19,8+2*j,22,line)
        if i==6: stripes(23,9,True)
        if i==9:
            tile(19,18,22,22,drain)
            tile(20,19,21,21,gold)
        if i==12: stripes(9,22,False)
    elif i==5:
        for j in (0,2): tile(15,3+j*10,16,7+j*10,gold)
        stripes(9,12,False)
        tile(8,3,9,28,sea)
    elif i==10:
        for j in (0,3): tile(2+j*8,15,5+j*8,16,paint)
        for x in (8,19): stripes(x,9,True)
    elif i==7:
        stripes(22,9,True)
        tile(8,13,15,18,drain)
        tile(9,14,14,17,gold)
    elif i==11:
        stripes(9,4,False)
        tile(10,19,21,21,sea)
        tile(12,19,19,19,paint)
    elif i==13:
        stripes(5,9,True)
        for x in range(14,24,4): tile(x,15,x+1,16,gold)
    elif i==14:
        stripes(9,22,False)
        tile(6,9,25,11,sea)
        tile(12,13,19,14,paint)
    else:
        for x in (3,24): stripes(x,9,True)
        for y in (3,24): stripes(9,y,False)
        tile(13,13,18,18,drain)
        tile(14,14,17,17,gold)
    if not i: signatures=set()
    variants={cell.rotate(angle).tobytes() for angle in (0,90,180,270)}
    assert signatures.isdisjoint(variants)
    signatures.update(variants)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["cityjoin."+name] = dict(
        name=labels[i], description=f"Street tile {labels[i]}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["city","road","tile",name],
        theme=["modern","urban"], file=f"portable/cityjoin/{name}.png",
        preview=f"portable/cityjoin/{name}.png", version="0.1.0", style="pixel-art",
        source="source/cityjoin.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"cityjoin.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"City Crossing Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),labels[i],fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"cityjoin-v0.1.0-contact-sheet.png")

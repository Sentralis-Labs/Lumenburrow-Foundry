"""Draw sixteen hearthcap sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/hearthcap")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["tavern","booth","bar","stool","keeper","sign","lamp","roast","mill","store","pie","kettle","bundle","canopy","broom","cordial"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    bark,root,amber,oat,wine,cap,moss,grass="#542938","#703c38","#c8874b","#fce493","#77283b","#de5639","#528255","#9fbb51"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def crown(x,y,r):
        oval(x-r,y,2*r+1,r+2,wine)
        oval(x-r+1,y,2*r-1,r,cap)
        oval(x-r+2,y+r-2,2*r-3,4,amber)
        for a,b in [(0,2),(-r//2,4),(r//2,4)]:rect(x+a-1,y+b,3,2,oat)
    def nut(x,y):
        oval(x-4,y,9,10,amber)
        rect(x-2,y+4,2,3,gold)
        oval(x-5,y-2,11,6,bark)
        rect(x,y-4,2,3,wood)
    if name=="tavern":
        oval(6,10,20,18,amber)
        rect(7,18,18,10,amber)
        oval(11,16,10,13,bark)
        rect(11,23,10,5,bark)
        rect(18,22,2,2,oat)
        crown(16,3,13)
    elif name=="booth":
        oval(5,8,22,19,root)
        oval(9,11,14,15,bark)
        for s in [-1,1]:
            line([(16+8*s,13),(16+9*s,23),(16+12*s,27)],amber,3)
        rect(8,21,16,4,wine)
        rect(10,20,5,2,moss)
        rect(16,18,6,4,grass)
    elif name=="bar":
        rect(4,14,24,14,root)
        for x in range(6,27,5):rect(x,17,3,10,amber)
        rect(3,12,26,4,bark)
        rect(9,7,6,5,oat)
        rect(18,6,5,6,moss)
        rect(19,3,3,3,grass)
    elif name=="stool":
        oval(9,22,14,6,root)
        rect(13,15,6,11,amber)
        crown(16,8,9)
    elif name=="keeper":
        rect(10,24,5,4,bark)
        rect(17,24,5,4,bark)
        oval(8,14,16,12,moss)
        rect(13,17,8,8,oat)
        oval(10,8,12,9,amber)
        crown(15,3,8)
        rect(17,13,2,2,ink)
        rect(20,17,6,3,wood)
        rect(23,13,5,6,gold)
        rect(23,13,5,2,oat)
    elif name=="sign":
        rect(6,4,3,24,root)
        rect(4,6,24,3,amber)
        for x in [14,23]:rect(x,9,2,6,bark)
        oval(11,12,17,13,root)
        rect(18,18,3,5,oat)
        oval(14,14,11,6,cap)
    elif name=="lamp":
        line([(9,27),(9,10),(13,6),(21,6),(21,14)],root,3)
        oval(15,12,12,11,gold)
        oval(18,14,6,8,oat)
        rect(15,11,12,3,moss)
        rect(6,25,8,3,amber)
    elif name=="roast":
        oval(3,18,26,10,root)
        oval(4,16,24,8,grass)
        nut(11,12)
        nut(21,10)
    elif name=="mill":
        oval(6,18,20,10,root)
        rect(6,13,20,10,root)
        oval(5,9,22,9,amber)
        oval(8,10,16,5,bark)
        rect(14,6,4,8,gold)
        rect(14,6,12,3,root)
        rect(23,3,4,5,cap)
        rect(10,20,12,4,ink)
    elif name=="store":
        for x in [4,25]:rect(x,6,3,22,root)
        rect(4,5,24,3,amber)
        nut(11,13)
        nut(21,14)
        rect(5,20,22,5,wood)
        rect(5,20,22,2,gold)
    elif name=="pie":
        oval(3,17,26,11,bark)
        oval(5,11,22,14,amber)
        oval(6,9,20,13,oat)
        oval(8,11,16,9,wine)
        for x in [10,14,18]:
            line([(x,10),(x+3,20)],gold)
    elif name=="kettle":
        line([(7,20),(10,7),(21,7),(24,21)],amber)
        oval(7,12,18,16,teal)
        line([(10,20),(5,17),(4,13)],teal,4)
        rect(8,12,16,3,moss)
        rect(12,17,3,5,oat)
        rect(13,10,6,2,amber)
    elif name=="bundle":
        for j in range(3):
            x=8+8*j
            rect(x,6,2,13+3*(j%2),amber)
            for y in (11,16,20):
                oval(x-3,y+j%2*3,8,5,wood)
                rect(x-2,y+j%2*3,4,2,oat)
        rect(5,5,23,3,bark)
    elif name=="canopy":
        rect(6,14,3,14,root)
        rect(23,14,3,14,root)
        crown(16,3,13)
        line([(7,16),(11,20),(16,18),(20,20),(24,16)],moss)
        rect(15,18,3,6,gold)
    elif name=="broom":
        line([(11,21),(22,4)],root,3)
        poly([(10,15),(16,19),(13,27),(4,24)],amber)
        line([(12,21),(8,25)],oat)
        line([(9,16),(16,20)],cap)
    else:
        oval(7,12,18,16,grass)
        oval(10,13,12,13,moss)
        rect(13,6,6,12,moss)
        rect(12,6,8,3,grass)
        rect(14,4,4,3,amber)
        rect(11,18,10,6,oat)
        rect(15,19,3,4,wine)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["hearthcap."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["mushroom","pantry","inn",name],
        theme=["fantasy","woodland"], file=f"portable/hearthcap/{name}.png",
        preview=f"portable/hearthcap/{name}.png", version="0.1.0", style="pixel-art",
        source="source/hearthcap.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"hearthcap.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Hearthcap   /   Woodland inn     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"hearthcap-v0.1.0-contact-sheet.png")

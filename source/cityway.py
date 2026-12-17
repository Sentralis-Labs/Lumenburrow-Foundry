"""Draw sixteen cityway glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/cityway")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["tickets","train","transfer","bus","access","lift","stairs","locker","clock","info","taxi","bike","cafe","wifi","exit","schedule"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    blue,navy,white,mint,amber="#13728b","#183054","#f1fbef","#6ae3c4","#ffbe4e"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w)
    draw.rounded_rectangle((2,2,29,29),radius=5,fill=navy)
    draw.rounded_rectangle((4,4,27,27),radius=4,fill=blue)
    c=white
    if name=="tickets":
        rect(7,10,18,12,c)
        for x in (6,23):
            oval(x,14,3,4,blue)
        for y in (10,14,18):
            rect(18,y,2,3,blue)
        rect(10,13,6,2,navy);rect(10,17,4,2,navy)
    elif name=="train":
        rect(9,7,14,14,c);rect(11,10,10,5,navy)
        for x in (11,19):
            rect(x,17,2,2,amber)
        line([(12,21),(9,24)],c);line([(19,21),(22,24)],c)
    elif name=="transfer":
        for y,s in ((11,1),(20,-1)):
            rect(8,y-1,16,3,c)
            x=16+8*s
            poly([(x,y),(x-s*6,y+5),(x-s*6,y-5)],c)
    elif name=="bus":
        rect(7,10,18,11,c);rect(9,12,14,5,navy)
        for x in (10,15,20):
            rect(x,12,1,5,c)
        for x in (9,19):
            oval(x,19,4,5,mint)
    elif name=="access":
        draw.arc((7,13,19,25),10,280,fill=c,width=2)
        oval(11,6,5,5,c);line([(13,11),(15,17),(20,17),(23,23),(25,22)],c,3);rect(15,12,6,2,c)
    elif name=="lift":
        draw.rectangle((8,7,23,24),outline=c,width=2)
        for x,y,s in ((12,12,1),(19,19,-1)):
            line([(x,y),(x,y+s*7)],mint)
            poly([(x,y-s),(x-2,y+s*2),(x+2,y+s*2)],mint)
    elif name=="stairs":
        line([(7,23),(11,23),(11,18),(16,18),(16,13),(21,13),(21,8),(25,8)],c,2)
    elif name=="locker":
        rect(8,8,16,16,c);rect(10,10,12,12,navy)
        rect(11,15,10,6,amber);rect(13,12,6,4,amber);rect(15,13,2,2,navy)
    elif name=="clock":
        oval(7,7,18,18,c);oval(9,9,14,14,navy)
        line([(15,10),(15,16),(20,18)],amber)
    elif name=="info":
        oval(13,7,5,5,mint)
        rect(12,14,6,3,c);rect(14,15,4,8,c);rect(11,22,10,3,c)
    elif name=="taxi":
        rect(7,15,18,6,c)
        poly([(8,16),(11,10),(20,10),(23,16)],c)
        rect(12,11,8,4,navy);rect(14,7,4,3,amber)
        for x in (9,19):
            rect(x,20,4,4,mint)
    elif name=="bike":
        for x in (7,17):
            draw.ellipse((x,15,x+8,23),outline=c,width=2)
        line([(11,19),(14,13),(20,13),(16,19),(11,19)],mint)
        line([(21,18),(19,9),(23,9)],amber)
        rect(11,10,5,2,c)
    elif name=="cafe":
        draw.ellipse((17,12,25,20),outline=c,width=2)
        rect(8,12,13,9,c);rect(7,23,17,2,mint)
        for x in (11,16):
            line([(x,10),(x+1,8),(x,6)],amber)
    elif name=="wifi":
        for r in (5,9,13):
            draw.arc((16-r,22-r,16+r,22+r),222,318,fill=c,width=2)
        oval(14,20,4,4,amber)
    elif name=="exit":
        rect(9,7,11,18,c);rect(11,9,9,14,navy)
        rect(14,15,10,3,mint)
        poly([(19,11),(25,16),(19,21)],mint)
    else:
        rect(7,9,18,15,c);rect(9,11,14,11,navy)
        for y in (12,16,20):
            rect(10,y,3,1,amber);rect(15,y,6,1,mint)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["cityway."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["transit","sign","services",name],
        theme=["urban","modern"], file=f"portable/cityway/{name}.png",
        preview=f"portable/cityway/{name}.png", version="0.1.0", style="pixel-art",
        source="source/cityway.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"cityway.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Cityway   /   Station signs     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"cityway-v0.1.0-contact-sheet.png")

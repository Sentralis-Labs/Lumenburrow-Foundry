"""Draw sixteen hourspring glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/hourspring")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["alarm","pocket","mantel","cuckoo","mainspring","balance","pendulum","hands","loupe","oiler","key","tweezers","pinvise","bell","barrel","regulator"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    brass,steel,ice,navy,rose="#e38435","#7382a0","#bddeec","#29243e","#ff6560"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def disk(x,y,r,c):
        oval(x-r,y-r,r*2+1,r*2+1,c)
    def rim(x,y,r,c):
        disk(x,y,r,navy);disk(x,y,r-1,c)
    def dial(x,y,r):
        rim(x,y,r,brass);disk(x,y,r-2,light)
        for s in (-1,1):
            rect(x-1,y+s*(r-3),3,1,wood);rect(x+s*(r-3),y-1,1,3,wood)
        line([(x-3,y-2),(x,y),(x+3,y-4)],navy)
        disk(x,y,1,rose)
    if name=="alarm":
        for x in (4,17):
            oval(x,4,11,9,navy);oval(x+1,5,9,6,rose)
        line([(8,27),(16,15),(24,27)],navy,3)
        dial(16,16,10);rect(14,3,5,2,steel)
    elif name=="pocket":
        rim(16,6,4,gold);disk(16,6,1,navy)
        dial(16,18,10)
        line([(9,11),(14,9),(18,9)],gold)
    elif name=="mantel":
        rect(4,22,24,5,navy);rect(5,23,22,2,brass)
        rect(6,12,20,11,wood);disk(16,13,10,wood)
        dial(16,13,8)
        for x in (7,24):
            rect(x,15,2,7,gold)
    elif name=="cuckoo":
        rect(9,10,15,12,wood)
        for x,y in ((11,25),(21,27)):
            rect(x,20,1,y-20,navy);disk(x,y,2,gold)
        poly([(3,12),(16,2),(28,12)],navy)
        line([(5,12),(16,4),(27,12)],brass)
        rim(16,14,5,light);line([(16,11),(16,14),(19,14)],navy,1)
        rect(15,7,3,2,rose)
    elif name=="mainspring":
        points=[(27,6),(27,26),(4,26),(4,5),(23,5),(23,21),(9,21),(9,10),(18,10),(18,16),(14,16)]
        line(points,navy,3);line(points,ice,2)
    elif name=="balance":
        rim(16,16,12,gold);disk(16,16,8,navy)
        for p in [(16,6),(7,20),(25,20)]:
            line([p,(16,16)],brass,3);disk(*p,2,light)
        rim(16,16,4,steel);disk(16,16,1,rose)
    elif name=="pendulum":
        rect(13,4,6,19,navy);rect(15,4,2,19,gold)
        rect(10,3,12,4,brass)
        rim(16,21,8,brass);disk(15,20,5,gold);rect(12,17,4,2,light)
    elif name=="hands":
        for p in [[(10,6),(8,24)],[(22,6),(19,24)]]:
            x,y=p[0]
            line(p,navy,3);rim(*p[1],4,gold);disk(*p[1],1,navy)
            if x==10:
                poly([(x,3),(x-4,10),(x+4,10)],steel)
            else:
                rim(x,8,4,rose)
    elif name=="loupe":
        line([(17,17),(27,27)],navy,6);line([(18,18),(26,26)],brass,3)
        rim(13,13,10,steel);disk(13,13,7,teal);disk(12,12,5,sky)
        rect(9,9,4,2,light)
    elif name=="oiler":
        poly([(7,18),(4,4),(7,4),(14,18)],steel)
        rect(14,9,4,9,brass);rect(12,7,8,3,navy)
        rim(16,21,8,rose);rect(7,25,18,3,navy);rect(12,17,5,2,light)
        poly([(24,6),(20,12),(24,15),(28,12)],sky)
    elif name=="key":
        for x in (10,22):
            rim(x,10,7,brass);disk(x,10,3,navy)
        rect(13,9,7,18,brass);rect(14,11,2,15,light);rect(12,22,9,6,gold)
        rect(15,25,3,3,navy)
    elif name=="tweezers":
        for x in (6,26):
            path=[(16,4),(x,18),(x,22),(16+(x-16)//2,27)]
            line(path,navy,4);line(path,ice,2)
        rim(16,6,3,brass)
    elif name=="pinvise":
        line([(4,27),(26,5)],navy,3)
        line([(10,21),(18,13)],steel,6)
        line([(16,15),(24,7)],brass,8)
        line([(15,14),(22,7)],gold)
        rim(24,7,4,steel);rect(22,5,3,2,ice)
    elif name=="bell":
        rim(16,7,4,brass);rim(16,24,4,steel)
        disk(16,15,9,gold);rect(7,15,19,7,gold)
        rect(4,21,24,4,wood);rect(5,21,22,2,brass)
        line([(10,16),(11,12),(14,10)],light)
    elif name=="barrel":
        oval(5,14,22,13,navy);rect(5,11,22,9,wood)
        for x in range(6,26,4):
            rect(x,13,2,9,brass)
        oval(5,6,22,12,gold);oval(9,8,14,7,wood)
        rect(14,3,4,10,steel);rect(14,3,2,8,ice)
    elif name=="regulator":
        rim(16,16,12,steel);disk(16,16,9,navy)
        for x in range(10,24,3):
            rect(x,9,1,4,light)
        line([(12,23),(20,8)],rose,3)
        rim(16,16,3,gold)
        rect(5,15,4,2,light);rect(23,15,4,2,light);rect(24,14,2,4,light)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["hourspring."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["inventory","clockwork","tools",name],
        theme=["fantasy","workshop"], file=f"portable/hourspring/{name}.png",
        preview=f"portable/hourspring/{name}.png", version="0.1.0", style="pixel-art",
        source="source/hourspring.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"hourspring.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Hourspring   /   Clockmaking     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"hourspring-v0.1.0-contact-sheet.png")

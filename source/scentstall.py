"""Draw sixteen scentstall sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/scentstall")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["resin","coil","sticks","censer","mold","press","wrapping","vendor","scales","ash","drawer","cone","scoop","rack","paper","jar"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,oak,cedar,sand,cream,gold,red,rose,jade,mint,ash="#251732","#532634","#a55236","#e39759","#ffedbc","#ffbb33","#a32c44","#f0634d","#126161","#5ac1a3","#948399"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def spiral(x,y):
        line([(x-7,y+7),(x-10,y+3),(x-10,y-4),(x-5,y-9),(x+4,y-9),(x+9,y-4),(x+9,y+4),(x+5,y+8),(x-1,y+8),(x-5,y+4),(x-5,y-2),(x-2,y-5),(x+2,y-5),(x+5,y-2),(x+5,y+2),(x+2,y+4),(x,y+2)],gold)
    if name=="resin":
        for x,y,c in [(13,8,gold),(5,15,rose),(16,17,sand)]:
            poly([(x,y+4),(x+5,y-2),(x+10,y+3),(x+8,y+10),(x+1,y+9)],c)
            rect(x+3,y+2,3,3,cream)
            rect(x+2,y+8,6,2,cedar)
    elif name=="coil":
        oval(3,3,26,25,jade)
        spiral(16,16)
    elif name=="sticks":
        for i in range(6):
            line([(12+i,26),(5+i*4,4+i%3)],sand if i%2 else cedar)
        rect(10,16,11,9,red)
        rect(10,18,11,2,gold)
    elif name=="censer":
        line([(7,18),(16,4),(25,18)],sand)
        oval(6,14,20,14,jade)
        poly([(5,20),(16,11),(26,20)],gold)
        rect(14,10,4,4,cedar)
        rect(11,22,10,2,mint)
    elif name=="mold":
        rect(4,21,24,7,oak)
        for x in (8,16,24):
            poly([(x-4,21),(x,7),(x+3,21)],gold)
            rect(x-1,13,2,6,cream)
        rect(6,24,20,2,cedar)
    elif name=="press":
        rect(3,23,24,5,oak)
        rect(7,12,15,9,ash)
        rect(8,13,13,2,cream)
        for x in (5,21):rect(x,10,3,14,cedar)
        line([(23,16),(27,16),(27,5),(21,5)],gold)
    elif name=="wrapping":
        poly([(4,19),(15,9),(28,16),(17,27)],sand)
        line([(9,15),(22,22)],red,3)
        line([(11,23),(21,13)],jade,3)
        oval(13,14,6,6,gold)
    elif name=="vendor":
        rect(9,16,14,12,jade)
        oval(9,6,14,13,sand)
        for x in (12,18):rect(x,13,2,2,ink)
        oval(7,3,18,9,red)
        rect(9,8,14,3,rose)
        rect(15,6,3,5,gold)
        line([(10,18),(21,25)],mint,3)
        rect(18,20,9,6,cedar)
    elif name=="scales":
        rect(7,25,18,3,oak)
        rect(14,4,4,22,cedar)
        rect(5,8,22,3,oak)
        oval(13,6,6,6,gold)
        for x in (7,24):
            line([(x-4,20),(x,10),(x+4,20)],sand,1)
            poly([(x-5,19),(x+5,19),(x+2,23),(x-2,23)],gold)
    elif name=="ash":
        for x in (7,16,25):
            line([(16,20),(x,6)],red)
            rect(x-1,4,3,3,gold)
        oval(4,15,24,10,jade)
        oval(5,14,22,6,ash)
        rect(10,24,12,4,oak)
        rect(7,21,18,2,mint)
    elif name=="drawer":
        rect(4,7,24,21,oak)
        for y in (9,15,21):
            rect(6,y,20,5,cedar)
            rect(14,y+1,4,2,gold)
        rect(3,5,26,3,jade)
    elif name=="cone":
        oval(4,20,24,8,oak)
        poly([(9,23),(16,11),(22,23)],cedar)
        rect(14,11,4,3,rose)
        line([(16,10),(20,7),(15,4)],ash)
    elif name=="scoop":
        line([(13,19),(26,5)],cedar,5)
        oval(4,14,14,14,gold)
        oval(6,16,10,9,oak)
        for x in (8,11,14):rect(x,20-x%3,2,3,sand)
    elif name=="rack":
        for x in (5,24):rect(x,5,3,23,oak)
        for y in (7,14,21):
            rect(4,y,24,3,cedar)
            for x in (9,13,17,21):rect(x,y-2,2,2,gold)
    elif name=="paper":
        rect(6,8,18,20,cedar)
        rect(7,8,16,20,cream)
        rect(4,5,23,7,red)
        rect(5,6,21,2,rose)
        rect(11,16,8,7,jade)
        rect(14,17,2,5,gold)
        rect(7,26,16,2,sand)
    else:
        oval(7,11,18,17,jade)
        rect(11,8,10,6,jade)
        rect(10,7,12,3,gold)
        rect(12,4,8,3,oak)
        rect(8,18,16,4,mint)
        oval(13,16,6,8,gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["scentstall."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["incense","merchant","craft",name],
        theme=["medieval","market"], file=f"portable/scentstall/{name}.png",
        preview=f"portable/scentstall/{name}.png", version="0.1.0", style="pixel-art",
        source="source/scentstall.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"scentstall.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Scentstall   /   Incense market     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"scentstall-v0.1.0-contact-sheet.png")

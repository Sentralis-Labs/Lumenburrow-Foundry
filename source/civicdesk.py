"""Draw sixteen civicdesk glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/civicdesk")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["petition","signet","map","roll","permit","ballot","ledger","decree","inkwell","keys","notice","deed","box","ribbon","abacus","letter"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    violet,blue,paper,shade,rose,ruby,bronze,accent = "#372239","#305473","#ffe7af","#c1835f","#e34f4d","#922d42","#e49339","#46b5ad"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w)
    def page(x,y,w,h):
        rect(x,y,w,h,violet);rect(x+2,y+2,w-4,h-4,paper)
        rect(x+2,y+h-4,w-4,2,shade)
    def seal(x,y):
        oval(x-4,y-4,9,9,ruby);oval(x-3,y-4,7,7,rose);rect(x-1,y-2,3,3,paper)
    if name=="petition":
        page(7,3,18,25)
        for j in range(4):
            rect(11,8+j*3,10-j,1,bronze)
        line([(11,22),(14,18),(15,22),(19,19)],blue)
    elif name=="signet":
        oval(8,3,16,12,violet);oval(10,4,12,8,rose)
        rect(12,11,8,10,bronze)
        rect(5,19,22,9,violet);rect(7,20,18,5,bronze);rect(9,21,10,1,paper)
    elif name=="map":
        for x,y in [(4,8),(12,5),(20,8)]:
            rect(x,y,8,19,shade if x==12 else paper)
        line([(5,11),(12,15),(16,10),(26,16)],blue)
        line([(18,19),(22,23)],ruby);line([(22,19),(18,23)],ruby)
    elif name=="roll":
        line([(8,24),(23,8)],violet,12)
        line([(8,23),(22,8)],paper,9)
        oval(3,18,10,10,shade);oval(6,20,6,6,violet)
        line([(11,11),(20,20)],rose,4)
    elif name=="permit":
        page(4,5,24,18);rect(8,9,13,2,blue);rect(8,13,9,2,shade)
        rect(17,20,6,8,ruby);seal(20,18)
    elif name=="ballot":
        rect(4,12,24,16,violet);rect(6,16,20,10,blue)
        rect(9,18,14,6,accent);rect(8,12,16,2,shade)
        poly([(9,12),(5,6),(19,2),(24,12)],blue)
        poly([(10,12),(7,7),(18,3),(22,12)],paper)
        line([(12,8),(15,9),(17,6)],ruby)
    elif name=="ledger":
        rect(6,4,20,24,violet);rect(8,6,17,19,blue)
        rect(11,6,2,19,accent);rect(14,10,9,6,paper);rect(9,23,16,3,shade)
        rect(17,23,4,6,rose)
    elif name=="decree":
        page(7,6,18,20)
        for y in (4,23):
            rect(4,y,24,4,bronze);rect(6,y,19,1,paper)
        for y in (11,14,17):
            rect(11,y,10,1,violet)
        seal(22,21)
    elif name=="inkwell":
        rect(5,17,16,11,violet);rect(7,18,12,7,blue)
        rect(8,14,10,4,accent)
        poly([(12,18),(18,6),(27,3),(24,12)],paper)
        line([(12,20),(23,7)],bronze,1)
    elif name=="keys":
        for x in (8,18):
            rect(x,13,4,14,bronze);rect(x,23,9,4,bronze)
            oval(x-4,5,12,12,gold);oval(x-1,8,6,6,violet)
        rect(11,8,10,3,blue)
    elif name=="notice":
        rect(6,4,20,23,shade);rect(8,6,16,18,wood)
        rect(10,8,8,10,paper);rect(15,12,7,9,light)
        rect(12,9,3,2,rose);rect(17,13,3,2,ruby)
    elif name=="deed":
        page(4,4,24,23);rect(11,14,10,8,shade)
        poly([(8,14),(16,7),(24,14)],ruby);rect(15,16,3,6,blue)
        seal(23,23)
    elif name=="box":
        rect(4,9,24,18,violet);rect(6,12,20,13,wood)
        rect(3,7,26,6,shade);rect(12,14,8,7,bronze)
        rect(15,16,2,4,violet);rect(9,5,14,3,paper)
    elif name=="ribbon":
        for x in (10,17):
            rect(x,14,5,14,ruby)
        oval(7,3,18,18,bronze);oval(10,6,12,12,gold)
        poly([(16,6),(20,13),(16,17),(12,12)],light)
    elif name=="abacus":
        rect(4,5,24,22,wood);rect(7,8,18,16,violet)
        for y in (10,15,20):
            rect(7,y,18,1,shade)
            for j in range(3):
                rect(8+(y//5+j)%4*4,y-1,3,4,accent if j else gold)
    else:
        rect(3,7,26,19,violet);rect(4,8,24,17,shade)
        poly([(4,24),(16,14),(27,24)],paper)
        poly([(4,8),(16,19),(27,8)],paper);seal(16,17)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["civicdesk."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["office","inventory","civic",name],
        theme=["medieval","town"], file=f"portable/civicdesk/{name}.png",
        preview=f"portable/civicdesk/{name}.png", version="0.1.0", style="pixel-art",
        source="source/civicdesk.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"civicdesk.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Civicdesk   /   Town hall     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"civicdesk-v0.1.0-contact-sheet.png")

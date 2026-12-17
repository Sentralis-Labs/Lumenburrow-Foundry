"""Draw sixteen burrgold sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/burrgold")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["grove","shoot","burr","split","nuts","leaves","rake","basket","loft","bed","grader","roaster","flour","cart","cone","gatherer"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    dark,bark,nut,rust,honey,straw,leaf,olive,lime,coal,steel,brick="#422436","#63302e","#9a4832","#c76232","#ed9644","#ffda8a","#405336","#81843a","#b1bf57","#2b2838","#707684","#a0392c"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def chest(x,y):
        poly([(x-4,y),(x-1,y-4),(x,y-6),(x+4,y),(x+3,y+4),(x-3,y+4)],nut)
        rect(x-2,y-1,2,3,honey)
        rect(x-3,y+3,7,2,straw)
    def canopy(x,y,w,c):
        oval(x-w,y-w+2,2*w,2*w-2,c)
        oval(x-w+2,y-w+2,w,w,lime)
    if name=="grove":
        poly([(9,27),(13,18),(12,8),(19,8),(18,19),(24,27)],bark)
        line([(16,20),(24,12)],bark,3)
        canopy(10,14,8,leaf)
        canopy(23,13,7,leaf)
        canopy(16,10,8,olive)
        for x,y in [(9,14),(21,16),(17,11)]:oval(x-1,y,4,4,honey)
    elif name=="shoot":
        line([(15,27),(15,16),(18,6)],bark)
        for x,y in [(6,8),(23,5),(7,17),(24,15)]:
            poly([(16,y+6),(x,y+7),(x-2,y),(x+4,y+1)],lime if x>16 else olive)
    elif name=="burr":
        oval(6,8,21,18,leaf)
        for x,y in [(5,9),(12,5),(21,6),(27,11),(28,20),(22,26),(10,27),(4,22),(3,17)]:
            poly([(x,y),(12,13),(19,20)],olive)
        for x,y in [(8,12),(15,9),(20,14),(13,17),(17,21)]:
            poly([(x,y-4),(x+4,y+3),(x-1,y+2)],lime)
    elif name=="split":
        poly([(3,12),(12,19),(16,7),(20,19),(28,9),(25,25),(17,28),(7,24)],olive)
        chest(12,16)
        chest(21,15)
        poly([(4,18),(16,24),(27,19),(21,27),(10,27)],leaf)
    elif name=="nuts":
        for x,y in [(8,21),(14,13),(23,19),(17,23)]:chest(x,y)
    elif name=="leaves":
        for x,y in [(4,16),(7,8),(15,4),(25,6),(28,15),(27,23)]:
            poly([(16,24),(x-2,y+4),(x,y),(x+1,y+6)],honey if x%2 else rust)
        line([(13,27),(20,16)],bark)
    elif name=="rake":
        line([(16,4),(16,22)],nut,3)
        rect(10,4,13,3,bark)
        for x in range(6,28,3):rect(x,20,2,8,steel)
        rect(4,18,25,4,nut)
    elif name=="basket":
        oval(6,6,20,19,bark)
        oval(9,9,14,14,(0,0,0,0))
        chest(11,15)
        chest(20,16)
        rect(6,17,20,11,nut)
        for y in (18,22,26):rect(6,y,20,2,honey)
    elif name=="loft":
        for x in [6,23]:
            rect(x,10,3,18,bark)
            rect(x-1,24,5,4,steel)
        for y in [11,15,19]:rect(6,y,20,3,nut)
        poly([(3,12),(16,3),(29,12)],brick)
        rect(11,23,10,5,coal)
        rect(14,23,4,3,honey)
    elif name=="bed":
        for x in (5,23):rect(x,17,4,11,bark)
        rect(4,9,24,12,nut)
        for x in range(6,27,4):rect(x,11,2,8,straw)
        for x,y in [(9,12),(15,13),(18,11),(21,15),(11,16)]:oval(x-2,y,5,4,bark)
        rect(4,19,24,3,rust)
    elif name=="grader":
        for i in range(6):
            x=9+i*3
            line([(x,7),(5+i*4,25)],steel)
        for x in (5,24):rect(x,8,3,20,nut)
        rect(6,6,21,3,bark)
        for x,y in [(11,14),(18,10),(17,21)]:oval(x-2,y,6,5,rust)
    elif name=="roaster":
        poly([(6,27),(9,16),(18,16),(21,27)],steel)
        rect(10,20,7,6,coal)
        rect(12,21,3,4,honey)
        oval(4,10,18,10,coal)
        rect(18,13,11,3,bark)
        for x,y in [(8,12),(14,11),(11,8),(15,14)]:oval(x-2,y,5,4,rust)
    elif name=="flour":
        oval(7,11,18,17,honey)
        poly([(9,5),(23,5),(18,13),(14,13)],straw)
        rect(11,10,10,3,bark)
        rect(12,17,9,7,straw)
        rect(15,18,3,4,nut)
    elif name=="cart":
        for x in [6,23]:rect(x,7,3,15,bark)
        for i in range(6):rect(4+i*4,5,4,6,brick if i%2 else straw)
        rect(5,16,22,6,nut)
        for x in [10,21]:
            oval(x-4,20,9,9,dark)
            oval(x-2,22,5,5,honey)
    elif name=="cone":
        poly([(8,12),(24,12),(16,28)],honey)
        for x,y in [(11,10),(17,9),(21,12)]:chest(x,y)
        line([(8,14),(16,19),(24,14)],straw,3)
    else:
        for x in (9,17):rect(x,19,5,9,bark)
        rect(9,13,13,10,leaf)
        oval(10,5,12,10,honey)
        rect(18,10,2,2,ink)
        oval(8,3,13,7,brick)
        rect(7,8,17,2,nut)
        rect(19,17,10,8,rust)
        line([(10,16),(16,19),(23,18)],straw,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["burrgold."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["chestnut","orchard","harvest",name],
        theme=["medieval","rural"], file=f"portable/burrgold/{name}.png",
        preview=f"portable/burrgold/{name}.png", version="0.1.0", style="pixel-art",
        source="source/burrgold.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"burrgold.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Burrgold   /   Chestnut harvest     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"burrgold-v0.1.0-contact-sheet.png")

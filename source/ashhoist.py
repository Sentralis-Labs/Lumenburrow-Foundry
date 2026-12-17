"""Draw sixteen ashhoist sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/ashhoist")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["merlon","scar","breach","shores","stage","pulley","sling","ladder","block","pile","mix","hod","rule","lime","banner","shelter"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    rock,ash,grey,chalk,earth,oak,wood,hemp,flag,rust,mortar="#403246","#71576a","#9c8280","#ddbf9a","#532f33","#905036","#b97242","#fac35a","#af3038","#e05a37","#f8dda9"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def brick(x,y,w=8,h=5):
        rect(x,y,w,h,rock)
        rect(x,y,w-1,h-1,grey)
        rect(x,y,w-1,1,chalk)
        rect(x+w-2,y+1,1,h-2,ash)
    def panel(h):
        for j in range(h):
            for i in range(3):brick(4+i*8,23-5*j)
    if name=="merlon":
        panel(3)
        for y in [8,3]:brick(10,y,12)
        brick(8,3,16,3)
    elif name=="scar":
        panel(4)
        line([(19,8),(13,14),(16,19),(11,26)],rock,3)
        for x,y in [(14,11),(12,20)]:
            rect(x-3,y,10,3,earth)
            rect(x-2,y,2,2,hemp)
            rect(x+4,y,2,2,hemp)
    elif name=="breach":
        for i in range(5):
            brick(3,23-5*i,8 if i<2 else 5)
        for i in range(3):brick(21,23-5*i,8)
        brick(12,24,7,4)
        brick(7,21,7,4)
    elif name=="shores":
        panel(4)
        for x in (8,19):
            rect(x,10,3,18,earth)
            line([(x,10),(x-5,26)],wood,3)
        rect(3,25,24,3,oak)
    elif name=="stage":
        for x in [6,23]:rect(x,5,3,23,earth)
        line([(8,26),(24,13)],oak)
        line([(24,26),(8,13)],wood)
        rect(4,7,23,2,wood)
        rect(3,12,26,4,oak)
        rect(3,12,26,1,hemp)
    elif name=="pulley":
        rect(5,4,3,24,oak)
        rect(4,3,23,3,wood)
        line([(7,16),(17,5)],earth)
        oval(17,4,8,8,rock)
        oval(19,6,4,4,hemp)
        rect(20,9,2,11,hemp)
        line([(21,19),(17,23),(21,26),(25,22)],ash)
    elif name=="sling":
        line([(6,18),(16,5),(26,18)],oak)
        brick(5,17,22,11)
        for x in [8,21]:rect(x,16,3,12,wood)
        oval(13,3,6,6,rock)
        rect(15,5,2,2,chalk)
    elif name=="ladder":
        for x in [8,19]:line([(x,27),(x+3,4)],earth,3)
        for j in range(5):rect(10-j//2,6+4*j,13,2,wood)
    elif name=="block":
        brick(4,15,24,13)
        poly([(4,15),(10,10),(27,10),(27,15)],chalk)
        line([(9,22),(13,19),(17,22)],ash)
    elif name=="pile":
        for x,y in [(4,23),(13,23),(21,23),(10,18),(17,17),(7,15),(15,12)]:
            poly([(x,y+4),(x+1,y),(x+5,y-1),(x+7,y+4)],ash)
            rect(x+2,y,4,2,grey)
    elif name=="mix":
        rect(6,14,20,14,oak)
        oval(5,10,22,9,wood)
        oval(7,12,18,5,mortar)
        rect(6,22,20,3,rock)
        line([(14,15),(20,4)],earth,3)
        rect(16,4,9,3,hemp)
    elif name=="hod":
        line([(10,26),(18,13)],earth,4)
        for j in range(3):brick(10,13-j*4,13,4)
        poly([(5,12),(15,20),(27,11),(27,17),(15,24),(5,16)],wood)
    elif name=="rule":
        line([(5,26),(16,6),(26,26)],oak,3)
        rect(4,25,24,3,earth)
        rect(8,17,16,2,wood)
        rect(15,7,1,14,hemp)
        poly([(15,18),(18,21),(15,24),(13,21)],rock)
    elif name=="lime":
        poly([(6,27),(5,17),(13,9),(11,6),(21,6),(19,10),(26,19),(24,27)],chalk)
        rect(12,9,9,3,oak)
        rect(9,18,13,4,flag)
        rect(5,25,20,3,grey)
    elif name=="banner":
        rect(6,4,3,24,earth)
        rect(5,4,23,3,wood)
        poly([(10,7),(25,7),(25,20),(18,25),(10,20)],flag)
        line([(14,18),(21,10)],hemp)
        rect(17,10,7,3,mortar)
    else:
        for x in [5,24]:rect(x,9,3,19,earth)
        for j in range(5):
            poly([(3+j*4,12),(7+j*4,5),(11+j*4,5),(7+j*4,12)],flag if j%2 else rust)
        brick(9,23,14,5)
        brick(11,18,11,5)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["ashhoist."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["castle","masonry","siege",name],
        theme=["medieval","fantasy"], file=f"portable/ashhoist/{name}.png",
        preview=f"portable/ashhoist/{name}.png", version="0.1.0", style="pixel-art",
        source="source/ashhoist.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"ashhoist.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Ashhoist   /   Castle repairs     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"ashhoist-v0.1.0-contact-sheet.png")

"""Draw sixteen writdesk sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/writdesk")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["judge","clerk","marshal","counsel","bench","stand","seat","rail","gavel","scales","registry","books","bundle","seal","clock","inkwell"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,plum,cherry,oak,trim,paper,green,navy,gray,skin="#201f31","#50304a","#843747","#bd6841","#dfa05a","#eadaba","#21625c","#314776","#83788b","#dc8758"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def panel(x,y,w,h):
        rect(x,y,w,h,cherry)
        rect(x+2,y+2,w-4,h-4,oak)
        rect(x-1,y,w+2,2,trim)
    def person(x,y,hair,face,suit):
        rect(x-5,22,4,6,navy)
        rect(x+1,22,4,6,navy)
        rect(x-6,13,13,10,suit)
        poly([(x-3,13),(x+3,13),(x,18)],paper)
        rect(x-4,y,9,14-y,face)
        rect(x-4,y-1,10,3,hair)
        rect(x-5,y,2,6,hair)
        for d in (-1,2):rect(x+d,y+4,1,2,ink)
    if name=="judge":
        person(16,6,gray,skin,plum)
        rect(9,18,15,7,cherry)
        rect(13,15,6,4,light)
        rect(8,8,3,7,gray)
        rect(21,8,3,7,gray)
    elif name=="clerk":
        person(13,6,plum,trim,green)
        oval(6,3,6,6,plum)
        rect(15,15,10,12,oak)
        rect(16,16,8,9,paper)
        for y in (18,20,22):rect(17,y,5,1,gray)
    elif name=="marshal":
        person(16,6,ink,oak,navy)
        rect(9,4,14,4,navy)
        rect(13,6,11,2,gray)
        rect(18,15,3,3,gold)
        rect(9,20,15,2,gray)
        rect(14,20,4,2,gold)
    elif name=="counsel":
        person(14,6,cherry,paper,plum)
        line([(19,19),(26,15),(26,10)],plum,3)
        rect(25,7,3,5,paper)
        rect(14,15,2,5,red)
    elif name=="bench":
        rect(8,6,16,12,cherry)
        rect(10,8,12,10,green)
        panel(4,14,24,14)
        rect(11,19,10,4,cherry)
        rect(13,20,6,2,gold)
    elif name=="stand":
        rect(10,8,12,13,green)
        line([(21,16),(21,9),(18,7)],gray)
        panel(7,16,18,12)
        for x in (10,15,20):rect(x,19,2,7,cherry)
    elif name=="seat":
        rect(8,6,16,15,cherry)
        rect(10,8,12,10,green)
        for x in (6,22):
            rect(x,16,4,12,oak)
            rect(x-1,15,6,2,trim)
        rect(9,19,14,4,green)
    elif name=="rail":
        for x in range(5,27,5):rect(x,14,3,14,cherry)
        rect(3,12,26,4,oak)
        rect(3,11,26,2,trim)
        rect(4,24,24,2,oak)
    elif name=="gavel":
        oval(4,21,20,7,cherry)
        oval(4,20,20,5,trim)
        line([(13,11),(27,18)],oak,3)
        line([(15,5),(9,16)],cherry,8)
        line([(12,9),(11,12)],gold,8)
    elif name=="scales":
        rect(14,4,3,23,oak)
        rect(9,25,14,3,trim)
        line([(6,11),(25,7)],trim)
        for x,y in [(7,11),(25,7)]:
            line([(x-4,y+9),(x,y),(x+4,y+9)],gray,1)
            poly([(x-4,y+8),(x+4,y+8),(x+2,y+11),(x-2,y+11)],gold)
    elif name=="registry":
        panel(7,4,18,24)
        for y in (8,15,22):
            rect(9,y,14,4,cherry)
            rect(14,y+1,4,2,trim)
    elif name=="books":
        for x,y,c in [(4,10,plum),(10,6,navy),(16,13,green),(22,8,cherry)]:
            rect(x,y,5,28-y,c)
            rect(x,y+3,5,2,gold)
            rect(x,24,5,1,trim)
    elif name=="bundle":
        for j in range(4):
            rect(6+j%2,24-j*4,20,4,oak)
            rect(7+j%2,24-j*4,18,3,paper)
        rect(13,12,4,16,cherry)
        rect(8,16,13,2,cherry)
    elif name=="seal":
        oval(9,4,14,10,plum)
        rect(13,11,6,11,oak)
        rect(7,20,18,6,cherry)
        rect(6,24,20,4,trim)
    elif name=="clock":
        rect(9,11,14,17,cherry)
        rect(12,12,8,14,plum)
        rect(15,14,2,11,gold)
        oval(13,20,6,6,trim)
        oval(7,3,18,16,oak)
        oval(9,5,14,12,paper)
        line([(16,7),(16,11),(20,13)],ink)
    else:
        rect(10,13,12,15,navy)
        rect(7,15,18,11,green)
        rect(10,16,6,2,sky)
        poly([(14,19),(20,6),(27,3),(25,10)],gray)
        line([(15,20),(24,7)],trim,1)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["writdesk."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["hearing","civic","court",name],
        theme=["modern","urban"], file=f"portable/writdesk/{name}.png",
        preview=f"portable/writdesk/{name}.png", version="0.1.0", style="pixel-art",
        source="source/writdesk.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"writdesk.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Writdesk   /   Municipal court     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"writdesk-v0.1.0-contact-sheet.png")

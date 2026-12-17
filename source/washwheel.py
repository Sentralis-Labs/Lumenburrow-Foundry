"""Draw sixteen washwheel sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/washwheel")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["spray","rinse","roller","brush","fans","signal","rails","sedan","vacuum","mats","scent","change","trolley","polisher","suds","attendant"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    night,steel,alloy,grey,silver,navy,blue,cyan,foam,green,orange="#1c213b","#35415e","#697f96","#a6bdd0","#d4e3e9","#214c89","#247ad4","#31b6db","#7bf1e2","#45c772","#fa7037"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def frame(c):
        for x in [4,25]:
            rect(x,6,3,22,navy)
            rect(x-1,24,5,4,steel)
            rect(x,12,3,9,blue)
        rect(3,5,26,6,c)
        rect(6,7,20,2,foam)
    def fan(x,y):
        oval(x-4,y-4,9,9,night)
        for a,b in [(2,2),(-2,2),(2,-2),(-2,-2)]:rect(x+a,y+b,2,2,alloy)
        rect(x-1,y-1,3,3,gold)
    if name=="spray":
        frame(blue)
        for x,s in [(7,1),(23,-1)]:
            for y in (12,17,22):
                line([(x,y),(x+6*s,y+3)],cyan)
                rect(x,y,2,2,gold)
    elif name=="rinse":
        frame(steel)
        for i in range(4):
            x=9+4*i
            rect(x,10,2,4,grey)
            rect(x,14,2,7+i%2*4,cyan)
            rect(x,23+i%2*3,2,2,blue)
    elif name=="roller":
        rect(12,4,9,23,steel)
        for i in range(6):
            y=8+i*3
            rect(7-i%2,y,18+2*(i%2),3,[navy,blue,cyan][i%3])
        rect(12,3,9,3,gold)
        rect(10,26,13,2,night)
    elif name=="brush":
        frame(navy)
        rect(5,15,22,3,steel)
        for i in range(5):rect(9+i*3,12,3,10,blue if i%2 else cyan)
        for x in [4,26]:rect(x,15,3,3,gold)
    elif name=="fans":
        frame(cyan)
        for x in [7,16,25]:fan(x,10)
        for x in (6,15,24):rect(x-2,15,6,3,alloy)
    elif name=="signal":
        rect(15,17,3,11,grey)
        rect(11,3,11,19,night)
        for i,c in enumerate((steel,steel,green)):oval(13,4+i*6,7,5,c)
        rect(11,25,11,3,steel)
    elif name=="rails":
        for a,b in [(5,11),(26,20)]:
            line([(a,27),(b,6)],steel,4)
            for i in range(4):rect(a+(i if a==5 else -i)*2-1,24-i*5,3,3,gold)
        line([(16,22),(16,14)],cyan)
        poly([(12,15),(16,8),(20,15)],cyan)
    elif name=="sedan":
        poly([(4,21),(9,8),(22,8),(28,21)],orange)
        poly([(8,16),(11,10),(21,10),(24,16)],navy)
        for x in (5,22):rect(x,22,5,6,night)
        rect(3,17,26,8,orange)
        rect(12,21,8,3,steel)
        for x in (5,22):rect(x,19,5,3,foam)
    elif name=="vacuum":
        for s in [-1,1]:
            line([(16,12),(16+s*10,5),(16+s*12,20),(16+s*10,24),(16+s*5,19)],alloy,3)
        rect(11,9,11,19,navy)
        oval(10,6,13,9,grey)
        rect(10,13,13,3,cyan)
        oval(14,17,5,5,gold)
    elif name=="mats":
        for x in (4,25):
            rect(x,8,3,20,alloy)
            rect(x-2,25,7,3,steel)
        rect(3,7,26,4,blue)
        for x in (7,17):
            rect(x,10,9,13,night)
            for y in (13,16,19):rect(x+1,y,7,1,alloy)
            rect(x+2,8,5,4,gold)
    elif name=="scent":
        rect(14,19,4,9,alloy)
        rect(4,6,24,16,navy)
        rect(3,5,26,3,cyan)
        for x,c in [(9,green),(16,gold),(23,orange)]:
            poly([(x-3,16),(x,9),(x+3,16)],c)
            rect(x-1,18,3,2,c)
    elif name=="change":
        rect(7,6,18,22,blue)
        rect(9,8,14,15,grey)
        rect(11,10,10,4,navy)
        rect(13,11,6,2,foam)
        for x in [12,18]:rect(x,15,3,3,orange)
        rect(11,19,10,3,night)
        rect(6,4,20,4,cyan)
    elif name=="trolley":
        for x in [7,22]:
            rect(x,10,3,15,steel)
            oval(x-1,22,6,6,night)
        for y in [12,17,22]:rect(6,y,21,3,blue)
        for x,c in [(11,cyan),(16,orange),(21,green)]:
            rect(x,7,4,5,c)
            rect(x+1,5,2,3,steel)
    elif name=="polisher":
        line([(6,17),(6,10),(14,9)],night,3)
        rect(10,9,17,8,blue)
        rect(7,14,11,8,navy)
        rect(4,21,18,4,steel)
        rect(4,25,18,3,gold)
    elif name=="suds":
        poly([(6,14),(26,14),(23,27),(9,27)],blue)
        rect(5,14,22,3,navy)
        for x,y in [(8,11),(14,8),(20,11),(25,6)]:
            oval(x-4,y-4,8,8,cyan)
            oval(x-3,y-3,5,5,foam)
    else:
        for x in [9,17]:rect(x,19,5,9,night)
        rect(9,12,13,11,navy)
        rect(9,19,13,2,cyan)
        oval(11,5,12,10,"#b96544")
        rect(18,10,2,2,ink)
        oval(9,3,14,7,blue)
        rect(9,7,18,3,cyan)
        line([(10,16),(16,20),(24,15)],orange,3)
        rect(22,12,7,5,gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["washwheel."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["car","wash","detailing",name],
        theme=["modern","urban"], file=f"portable/washwheel/{name}.png",
        preview=f"portable/washwheel/{name}.png", version="0.1.0", style="pixel-art",
        source="source/washwheel.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"washwheel.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Washwheel   /   Wash tunnel     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"washwheel-v0.1.0-contact-sheet.png")

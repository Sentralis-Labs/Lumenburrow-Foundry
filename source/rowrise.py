"""Draw sixteen rowrise sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/rowrise")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["clocksmith","tailor","grocer","cafe","binder","florist","chemist","music","baker","post","barber","fishmonger","potter","optician","candles","toys"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    navy,slate,plum,brown,rust,rose,honey,sand,ivory,lagoon,sea,sky,glass,leaf="#252344","#55577f","#783b61","#6b3934","#b45333","#e44d50","#ffa636","#db9959","#ffdf91","#125761","#1c9888","#92eece","#67aebf","#779c35"
    def stroke(p,c,w=1):
        draw.line(p,c,width=w)
    def tower(x,y,w,h,c):
        rect(x,y,w,h,navy)
        rect(x+1,y+1,w-2,h-2,c)
        rect(x+w-3,y+1,2,h-2,brown)
    def pane(x,y,w,h):
        rect(x,y,w,h,navy)
        rect(x+1,y+1,w-2,h-2,glass)
        rect(x+1,y+1,1,h-2,sky)
        rect(x,y+h,w,1,ivory)
    def awning(x,y,w,c):
        for j in range(0,w-1,3):
            q=c if j%2 else ivory
            rect(x+j,y,3,4,q)
            rect(x+j,y+3,3,1,brown if j%2 else sand)
    def roof(x,y,w,h,c):
        poly([(x-1,y+h),(x+2,y),(x+w-3,y),(x+w,y+h)],navy)
        poly([(x,y+h-1),(x+3,y+1),(x+w-4,y+1),(x+w-1,y+h-1)],c)
        rect(x+2,y,w-4,1,sand)
        for u in range(x+5,x+w-4,5):
            stroke([(u,y+2),(u-1,y+h-1)],navy)
    def door(x,y):
        rect(x,y,5,28-y,navy)
        rect(x+1,y+1,3,26-y,rust)
        rect(x+1,y+1,3,3,honey)
        rect(x+3,25,1,1,ivory)
    if name=="clocksmith":
        tower(8,10,16,18,sand);roof(7,5,18,7,slate)
        pane(10,18,6,6);door(17,17)
        oval(10,6,12,12,navy);oval(11,7,10,10,ivory)
        stroke([(15,8),(15,12),(18,13)],navy)
        rect(14,3,3,3,honey)
    elif name=="tailor":
        tower(6,13,19,15,rose);roof(5,8,21,6,plum)
        tower(14,4,7,9,sand);pane(15,6,5,5)
        door(8,18);pane(14,18,9,7)
        poly([(16,19),(20,19),(19,21),(21,24),(15,24),(17,21)],ivory)
        rect(4,14,23,3,navy)
        stroke([(7,16),(10,14),(13,16),(16,14),(19,16),(22,14)],sky)
    elif name=="grocer":
        tower(5,13,22,15,ivory);roof(4,7,24,7,lagoon)
        door(19,17);pane(7,17,10,6);awning(4,14,24,sea)
        rect(3,23,14,5,brown)
        for j in range(6):
            oval(4+2*j,21-j%2,3,4,[rose,honey,leaf][j//2])
        rect(4,25,12,1,sand)
    elif name=="cafe":
        tower(8,13,17,15,sand);roof(7,9,19,5,rust)
        pane(10,17,7,7);door(18,17);awning(6,13,21,rose)
        rect(11,5,8,6,ivory);rect(19,6,3,4,ivory);rect(19,7,2,2,brown)
        rect(12,5,6,1,brown);rect(14,2,1,2,sand)
        rect(4,22,9,2,sand);rect(8,24,1,4,rust)
    elif name=="binder":
        tower(7,11,16,17,rust);roof(6,5,18,7,slate)
        pane(9,13,5,5);pane(16,13,5,5);door(9,20)
        rect(15,20,11,8,brown)
        for j in range(5):rect(16+2*j,21+j%2,2,5-j%2,[sky,rose,honey,plum,sea][j])
        rect(8,18,15,2,honey)
    elif name=="florist":
        tower(6,16,20,12,sea)
        poly([(5,16),(10,8),(20,8),(27,16)],lagoon)
        for j in range(4):
            stroke([(10+3*j,9),(7+6*j,15)],sky,2)
        pane(8,18,9,7);door(18,18)
        for x,y,c in [(4,20,rose),(10,22,honey),(23,19,ivory)]:
            rect(x+1,y,2,27-y,leaf);oval(x-1,y-2,6,6,c);rect(x+1,y,2,2,rust)
            rect(x,25,4,3,brown)
    elif name=="chemist":
        tower(9,8,14,20,ivory);roof(8,3,16,6,lagoon)
        rect(8,10,16,6,sea);rect(15,9,3,8,ivory);rect(13,12,7,2,ivory)
        door(13,18);pane(19,18,5,6)
        rect(5,15,3,6,sky);oval(3,19,7,8,lagoon);oval(4,21,5,5,sea)
    elif name=="music":
        tower(6,12,19,16,plum);roof(5,7,21,6,slate)
        door(8,18);pane(15,18,8,6)
        rect(5,13,21,4,ivory)
        for x in [7,10,15,18,21]:rect(x,13,2,3,navy)
        oval(10,7,6,4,honey);rect(14,3,2,6,honey);rect(15,3,5,2,honey)
    elif name=="baker":
        tower(4,14,22,14,rust);roof(3,8,24,7,brown)
        tower(20,3,5,10,sand);rect(19,3,7,2,navy)
        oval(6,16,11,12,navy);rect(6,22,11,6,navy);door(19,18)
        for j in range(3):
            oval(7+3*j,19-j%2,3,7,honey)
        rect(5,24,13,2,sand)
    elif name=="post":
        tower(5,12,21,16,sand);roof(4,6,23,7,lagoon)
        rect(8,9,14,9,navy);rect(9,10,12,7,ivory)
        stroke([(9,10),(15,15),(20,10)],rust)
        door(10,19);pane(17,19,6,5)
        rect(23,20,5,8,rose);rect(24,22,3,2,navy)
    elif name=="barber":
        tower(7,12,16,16,glass);roof(6,6,18,6,slate)
        pane(9,15,7,10);door(17,16)
        rect(22,9,5,16,brown);rect(23,10,3,14,ivory)
        for y in (11,15,19):stroke([(23,y+2),(25,y)],rose,2)
        oval(22,6,5,5,honey)
    elif name=="fishmonger":
        tower(4,16,23,12,lagoon);roof(3,10,25,6,slate)
        pane(7,17,11,5);door(20,18)
        oval(8,6,13,7,glass);poly([(19,9),(24,5),(24,13)],sky)
        rect(10,8,2,2,navy);rect(4,22,15,6,brown)
        for j in range(3):oval(5+4*j,21,3,5,sky)
    elif name=="potter":
        tower(9,15,17,13,sand);roof(8,10,19,6,rust);door(18,17)
        rect(4,7,6,16,brown);rect(3,6,8,2,rust)
        oval(3,17,13,11,rust);rect(6,15,7,4,rose)
        rect(4,21,11,2,ivory);rect(5,24,9,1,navy)
    elif name=="optician":
        tower(6,9,20,19,sea);roof(5,4,22,6,slate)
        pane(8,18,6,7);pane(16,18,7,7)
        rect(4,11,24,2,honey)
        for x in [6,17]:
            oval(x,8,9,9,navy);oval(x+1,9,7,7,glass)
            stroke([(x+2,13),(x+5,10)],sky,2)
    elif name=="candles":
        tower(6,14,19,14,plum);roof(5,9,21,6,slate)
        for x in [9,15,21]:
            rect(x,8,3,6,ivory);oval(x,4,3,5,honey)
        door(9,18);pane(16,17,7,8)
        rect(17,20,2,4,honey);rect(20,18,2,6,ivory)
    else:
        tower(6,12,18,16,brown);roof(5,7,20,6,rose)
        pane(8,14,7,10);door(17,16)
        oval(15,3,7,7,brown);oval(20,5,7,7,brown)
        oval(17,7,8,7,honey);oval(18,8,6,5,rust);rect(19,8,1,2,navy);rect(22,8,1,2,navy);rect(20,11,2,1,navy)
        for x,y in [(5,22),(10,20),(15,23)]:
            rect(x,y,5,28-y,honey);rect(x+2,y,1,28-y,rose);rect(x,y+2,5,1,rose)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["rowrise."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["shop","building","map",name],
        theme=["urban","historic"], file=f"portable/rowrise/{name}.png",
        preview=f"portable/rowrise/{name}.png", version="0.1.0", style="pixel-art",
        source="source/rowrise.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"rowrise.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Rowrise   /   Mansard stores     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"rowrise-v0.1.0-contact-sheet.png")

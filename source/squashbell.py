"""Draw sixteen squashbell sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/squashbell")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["court","tin","side","entry","perch","marker","rack","stringer","warmer","grips","shoe","racquet","ball","serve","return","lunge"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    navy,inkblue,blue,silver,ivory,redline,clay,maple,pine,cyan,ice="#1a243d","#344365","#627ca1","#a0b5c8","#e4ebde","#d63f48","#b96943","#e99759","#135f70","#3da58f","#89e6c7"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def racquet(x,y,c):
        oval(x-4,y-5,9,11,c)
        oval(x-2,y-3,5,7,silver)
        rect(x,y-3,1,6,inkblue)
        rect(x-2,y,5,1,inkblue)
        rect(x-1,y+6,3,7,navy)
    if name=="court":
        rect(7,4,18,24,maple)
        rect(7,13,18,2,redline)
        rect(15,14,2,14,redline)
        for x in (7,18):draw.rectangle((x,14,x+6,20),outline=redline,width=2)
    elif name=="tin":
        rect(4,6,24,21,ivory)
        for y in (6,16,22):rect(4,y,24,2,redline)
        rect(4,24,24,4,blue)
        for x in range(6,28,4):rect(x,24,1,4,silver)
    elif name=="side":
        poly([(4,17),(28,5),(28,27),(4,27)],ivory)
        line([(4,17),(28,5)],redline,3)
        rect(4,25,25,3,blue)
    elif name=="entry":
        for x in (4,20):
            rect(x,10,9,18,silver)
            rect(x+3,10,2,18,inkblue)
        rect(4,8,25,4,navy)
        rect(4,7,25,2,redline)
    elif name=="perch":
        for x in (7,21):rect(x,11,3,17,inkblue)
        for y in range(14,27,4):rect(9,y,12,2,blue)
        rect(8,4,15,9,cyan)
        rect(5,9,22,4,navy)
    elif name=="marker":
        for x in (6,23):rect(x,17,3,11,blue)
        for x,c in [(4,redline),(16,pine)]:
            rect(x,7,12,15,c)
            draw.rectangle((x+3,9,x+8,19),outline=ivory,width=2)
        rect(7,13,6,2,ivory)
    elif name=="rack":
        for x in (6,24):rect(x,9,2,19,blue)
        for y in [15,23]:rect(4,y,25,3,pine)
        for x,c in [(8,redline),(16,cyan),(24,gold)]:racquet(x,10,c)
    elif name=="stringer":
        rect(14,15,5,13,blue)
        rect(8,24,17,4,navy)
        rect(4,14,24,5,pine)
        rect(6,7,13,7,inkblue)
        for y in (8,10,12):rect(6,y,13,1,silver)
        rect(22,5,2,10,blue)
        rect(19,4,8,3,redline)
    elif name=="warmer":
        rect(5,10,22,17,blue)
        rect(6,12,20,7,navy)
        for x in (7,14,20):
            oval(x,13,5,5,inkblue)
            rect(x+2,14,2,2,gold)
        rect(9,21,10,3,ice)
        rect(21,21,3,3,redline)
    elif name=="grips":
        for x,y,c in [(5,12,cyan),(13,7,redline),(21,14,gold)]:
            rect(x,y,7,27-y,c)
            oval(x,y-2,7,5,navy)
            rect(x+2,y,3,2,ivory)
            rect(x,23,7,2,pine)
    elif name=="shoe":
        poly([(4,24),(6,11),(11,11),(15,17),(27,20),(28,26),(6,26)],blue)
        rect(4,24,25,4,ivory)
        line([(7,17),(11,21),(21,21)],redline,3)
        for x in (13,17,21):rect(x,13+(x-11)//2,2,4,silver)
    elif name=="racquet":
        oval(8,3,16,17,pine)
        oval(10,5,12,13,ice)
        for x in (13,16,19):rect(x,6,1,11,blue)
        for y in (8,11,14):rect(11,y,10,1,blue)
        rect(14,19,4,9,redline)
    elif name=="ball":
        oval(6,8,20,20,navy)
        oval(8,9,14,14,inkblue)
        for x in (12,18):rect(x,13,3,3,gold)
    else:
        k=["serve","return","lunge"].index(name)
        x,y=[(11,5),(16,6),(17,10)][k]
        a,b=[(11,19),(13,18),(14,20)][k]
        line([[(7,26),(a,b),(16,26)],[(4,26),(a,b),(21,26)],[(4,26),(a,b),(22,20),(23,26)]][k],navy,4)
        line([(a,b),(x,y+7)],cyan if k!=1 else redline,7)
        oval(x-3,y,7,8,"#af603f")
        rect(x+1,y+3,2,2,navy)
        rect(x-3,y,7,3,inkblue)
        line([[(4,8),(x,y+8),(23,18)],[(6,17),(x,y+8),(24,18)],[(8,10),(x,y+7),(24,23)]][k],maple,3)
        racquet(24,[8,10,14][k],redline if k!=1 else cyan)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["squashbell."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["sport","squash","court",name],
        theme=["modern","urban"], file=f"portable/squashbell/{name}.png",
        preview=f"portable/squashbell/{name}.png", version="0.1.0", style="pixel-art",
        source="source/squashbell.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"squashbell.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Squashbell   /   Racquet hall     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"squashbell-v0.1.0-contact-sheet.png")

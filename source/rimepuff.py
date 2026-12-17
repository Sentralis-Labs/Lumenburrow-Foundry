"""Draw sixteen rimepuff sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/rimepuff")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
names=["drip","powder","vane","smoke"]
for index in range(16):
    name=names[index//4]
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ochre,clay,cocoa,milk,navy,fern,leaf,rose,umber,grey,white="#ffb044","#c56332","#74392d","#ffe6ae","#282438","#227160","#89bc52","#ef8175","#59323a","#8294ae","#dfe9dc"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def dot(x,y,r,c):
        oval(x-r,y-r,r*2+1,r*2+1,c)
    def eye(x,y):
        rect(x,y,3,3,navy);rect(x+1,y,1,1,white)
    f=index%4
    snow,ice,blue,steel,plum,ash,ember="#f2ffff","#bde6f9","#6aaadc","#567499","#443750","#b3bbd4","#f37149"
    if name=="drip":
        rect(4,5,24,5,wood)
        rect(4,8,24,2,plum)
        rect(3,4,26,3,snow)
        for x,h in [(8,15),(16,17),(23,12)]:
            poly([(x-3,7),(x+2,7),(x,h)],ice)
            rect(x-1,8,1,3,snow)
        rect(11,26,10,2,blue)
        if f==3:
            for x in (10,20):rect(x,23,2,2,ice)
            rect(13,25,6,2,snow)
        else:
            y=[17,19,23][f]
            oval(15,y,3,3,blue)
            rect(16,y,1,2,snow)
    elif name=="powder":
        poly([(3,27),(7,23),(13,24),(22,20),(28,27)],ice)
        rect(8,23,7,2,snow)
        for i in range(6):
            x=3+(i*7+f*6)%24
            y=9+(i*3+f)%11
            rect(x,y,3,2,steel)
            rect(x+1,y,2,1,snow)
        x=4+f*4
        line([(x,16),(x+6,16),(x+9,13),(x+7,10)],ice)
        rect(19-f*3,6,6,1,blue)
    elif name=="vane":
        rect(14,9,3,18,plum)
        rect(15,12,1,13,gold)
        rect(9,25,13,3,steel)
        rect(11,24,9,2,snow)
        dot(15,6,3,gold)
        a=[0,2,4,2][f]
        rect(4+a,11,22-2*a,2,wood)
        poly([(3+a,12),(9+a,7),(9+a,16)],ember)
        poly([(19-a,12),(26-a,7),(25-a,12),(26-a,17)],red)
        rect(19-a,11,6,2,snow)
        dot(15,12,2,gold)
        rect(7+f*4,18+f,2,2,ice)
    else:
        rect(9,18,13,10,wood)
        for i in range(2):
            rect(10,19+i*5,6,3,ember)
            rect(16,19+i*5,5,3,red)
        rect(7,16,17,4,plum);rect(7,15,17,3,snow)
        for j in range(3):
            t=j*4+f
            x=15+t//2+[0,2,1,-1][t%4]
            y=17-t
            dot(x,y,2+t//5,steel)
            dot(x-1,y-1,1+t//5,ash)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    if bounds[3]!=28:
        raise ValueError("Fixture baseline")
    if f!=3:
        continue
    offset=32*(index-3)
    strip=atlas.crop((offset,0,offset+128,32))
    if len({strip.crop((32*j,0,32*j+32,32)).tobytes() for j in range(4)})!=4:
        raise ValueError("Repeated light frame")
    strip.save(out / (name+".png"))
    records["rimepuff."+name] = dict(
        name=name.title(), description=f"Four-frame weather for {name}",
        region=[offset,0,128,32], animation=dict(frame_size=[32,32],frames=4,fps=8,loop=True), anchor=[16,28], dimensions_px=[128,32],
        category="sprite", subcategory=name, tags=["snow","fixture","weather",name],
        theme=["fantasy","winter"], file=f"portable/rimepuff/{name}.png",
        preview=f"portable/rimepuff/{name}.png", version="0.1.0", style="pixel-art",
        source="source/rimepuff.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"rimepuff.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Rimepuff   /   Lodge weather     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i in range(16):
    key='rimepuff.'+names[i//4]+' '+str(1+i%4)
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+57,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"rimepuff-v0.1.0-contact-sheet.png")

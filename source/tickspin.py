"""Draw sixteen tickspin sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/tickspin")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
names=["swing","bird","weights","alarm"]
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
    dial,brass,bark,bright,pine,lake,blood="#faefd0","#ce903f","#7f412b","#fcc852","#346569","#51a698","#c83534"
    def clockface(x,y,r):
        dot(x,y,r+1,brass)
        dot(x,y,r,dial)
        line([(x-2,y-2),(x,y),(x+2,y-2)],navy,1)
    if name=="swing":
        rect(8,4,16,24,bark);rect(10,13,12,13,navy)
        rect(6,3,20,3,brass)
        clockface(16,10,5)
        x=[12,16,20,16][f]
        y=[21,23,21,22][f]
        line([(16,16),(x,y)],brass,1)
        dot(x,y,2,bright)
    elif name=="bird":
        for x,y in [(12,25),(19,23)]:
            rect(x,16,1,y-16,brass);rect(x-1,y,3,28-y,bark)
        rect(7,10,18,11,bark)
        poly([(3,11),(15,2),(28,11)],blood)
        rect(12,7,8,6,navy)
        clockface(16,17,3)
        if f:
            x=[16,17,21,18][f]
            line([(14,11),(x,10)],bright)
            dot(x,10,2,bright)
            rect(x+1,9,1,1,ink)
            rect(x+2,11,2,1,red)
    elif name=="weights":
        rect(6,25,20,3,bark)
        for x in (9,22):rect(x,9,2,16,brass)
        rect(15,12,2,10,brass)
        clockface(16,9,5)
        for j in range(4):
            i=(j*2+f)%8
            x=16+[6,4,0,-4,-6,-4,0,4][i]
            y=21+[0,1,2,1,0,-1,-2,-1][i]
            line([(16,21),(x,y)],brass,1)
            dot(x,y,1,bright if j%2 else red)
    else:
        for x in (10,20):rect(x,23,3,5,pine)
        x=[16,15,16,17][f]
        dot(x,16,9,lake)
        for s in (-1,1):
            dot(x+s*6,8+s*[0,1,0,-1][f],3,blood)
            if f%2==0:
                rect(x+s*11,6+f,2,3,bright)
        clockface(x,16,6)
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
    records["tickspin."+name] = dict(
        name=name.title(), description=f"Four-frame motion for {name}",
        region=[offset,0,128,32], animation=dict(frame_size=[32,32],frames=4,fps=8,loop=True), anchor=[16,28], dimensions_px=[128,32],
        category="sprite", subcategory=name, tags=["clock","fixture","motion",name],
        theme=["fantasy","interior"], file=f"portable/tickspin/{name}.png",
        preview=f"portable/tickspin/{name}.png", version="0.1.0", style="pixel-art",
        source="source/tickspin.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"tickspin.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Tickspin   /   Clock shop     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i in range(16):
    key='tickspin.'+names[i//4]+' '+str(1+i%4)
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+57,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"tickspin-v0.1.0-contact-sheet.png")

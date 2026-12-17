"""Draw four Gearfield machine cycles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/gearfield")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
names=["mill","pump","rake","sorter"]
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
    from math import sin,cos,pi
    f=index%4
    phase=f*pi/2
    wobble=[0,2,0,-2][f]
    trail=[-2,0,2,0][f]
    if name=="mill":
        rect(7,25,18,3,umber)
        poly([(8,25),(12,11),(20,11),(23,25)],milk)
        poly([(8,13),(16,5),(24,13)],red)
        rect(14,21,4,6,cocoa)
        rect(11,17,2,2,teal)
        for j in range(4):
            a=phase/4+j*pi/2
            def sail(r,s):
                return (round(16+r*cos(a)-s*sin(a)),round(14+r*sin(a)+s*cos(a)))
            line([sail(0,0),sail(11,0)],umber,2)
            poly([sail(5,1),sail(11,1),sail(11,3),sail(5,3)],gold)
            line([sail(5,2),sail(10,2)],milk,1)
        dot(16,14,2,clay)
    elif name=="pump":
        rect(4,25,24,3,grey)
        rect(7,19,8,6,cocoa);rect(6,19,10,2,ochre)
        rect(16,12,6,13,teal)
        rect(10,13,8,3,fern);rect(10,14,3,3,teal)
        rect(17,7+wobble,3,7-wobble,grey)
        rect(15,11,8,2,sky);rect(15,23,8,2,fern)
        line([(14,8),(19,8+wobble),(27,8+wobble*2)],clay,3)
        dot(14,8,2,ochre)
        rect(11,16,1,2+f,sky)
        rect(9+trail,18+f%2,2,1,sky)
    elif name=="rake":
        rect(4,26,24,2,fern)
        for i in range(9):
            x=5+((3*i-f)%23)
            line([(x,25),(x-2,22+i%3)],gold,1)
        line([(5,18),(22,18),(27,11)],red,3)
        for x in (7,23):
            dot(x,22,3,navy);dot(x,22,1,grey)
        for j in range(6):
            a=phase/6+j*pi/3
            x,y=round(15+10*cos(a)),round(15+10*sin(a))
            line([(15,15),(x,y)],clay,2)
            line([(x,y),(round(x-3*sin(a)),round(y+3*cos(a)))],milk,2)
        dot(15,15,3,red);dot(15,15,1,gold)
    else:
        for x in (7,22):
            rect(x,12,3,16,umber)
        rect(9,23,14,4,cocoa);rect(11,22,10,2,ochre)
        poly([(6,5),(25,5),(19,12),(12,12)],teal)
        rect(5,4,22,2,sky)
        for j in range(6):
            rect(10+2*j+trail,12+(f+j*3)%10,1,2,gold)
        rect(6+wobble,15,19,3,clay)
        for j in range(5):rect(8+wobble+j*3,16,2,1,navy)
        dot(23,16,4,red);dot(23+trail,16+wobble,1,milk)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    if bounds[3]!=28:
        raise ValueError("Machine baseline")
    if f!=3:
        continue
    offset=32*(index-3)
    strip=atlas.crop((offset,0,offset+128,32))
    if len({strip.crop((32*j,0,32*j+32,32)).tobytes() for j in range(4)})!=4:
        raise ValueError("Repeated machine frame")
    strip.save(out / (name+".png"))
    records["gearfield."+name] = dict(
        name=name.title(), description=f"Four-frame cycle for {name}",
        region=[offset,0,128,32], animation=dict(frame_size=[32,32],frames=4,fps=8,loop=True), anchor=[16,28], dimensions_px=[128,32],
        category="sprite", subcategory=name, tags=["farm","machine","cycle",name],
        theme=["fantasy","rural"], file=f"portable/gearfield/{name}.png",
        preview=f"portable/gearfield/{name}.png", version="0.1.0", style="pixel-art",
        source="source/gearfield.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"gearfield.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Gearfield   /   Farm machines     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i in range(16):
    key='gearfield.'+names[i//4]+' '+str(1+i%4)
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+57,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"gearfield-v0.1.0-contact-sheet.png")

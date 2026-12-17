"""Draw sixteen sluicedrop sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/sluicedrop")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
names=["runoff","grate","outlet","rat"]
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
    jade,mist,slate,iron,rust,mud="#177169","#9af5d7","#464059","#302c40","#a95a37","#806256"
    if name=="runoff":
        rect(5,5,22,7,rust);rect(7,6,18,6,iron)
        rect(10,9,12,17,jade);rect(14,9,7,16,teal)
        for i in range(3):
            y=10+(i*5+4*f)%14
            rect(11+i*4,y,2,3,mist)
        oval(5,23,22,5,jade)
        for j in range(4):
            dot(7+5*j,24-(f+j)%3,1+(f+j)%2,mist)
    elif name=="grate":
        oval(3,16,26,12,iron);oval(4,16,24,9,grey)
        oval(6,17,20,7,jade)
        for x in [8,13,18,23]:rect(x,17,2,7,slate)
        for i in range(2):
            t=(f+i*2)%4
            x=10+i*10
            y=19-4*t
            if t==3:
                for dx,dy in [(-3,1),(0,-3),(3,1)]:rect(x+dx,y+dy,2,2,mist)
            else:
                dot(x,y,t+2,teal);dot(x,y,t+1,jade);rect(x-1,y-t,2,2,mist)
    elif name=="outlet":
        import math
        rect(7,18,18,10,slate)
        dot(16,15,12,iron);dot(16,15,10,rust);dot(16,15,8,jade)
        for i in range(3):
            a=math.pi*(2*i/3+f/6)
            x=16+round(7*math.cos(a))
            y=15+round(7*math.sin(a))
            line([(16,15),(x,y)],ochre,3)
            dot(x,y,2,clay)
        dot(16,15,3,iron);dot(16,15,1,milk)
        for x in [9,21]:rect(x,25,2,2,grey)
    else:
        t=[0,-1,-2,-1][f]
        line([(10,22),(5,22+t),(4,18+f),(6,16+f)],rose)
        for x in (12,19):rect(x,24,4,4,navy);rect(x,26,4,2,rose)
        oval(8,14,15,12,slate)
        oval(10,14,12,8,grey)
        dot(21,19-t,5,mud)
        dot(18,14-t,3,slate)
        dot(18,14-t,2,rose)
        poly([(21,18-t),(28,21-t),(22,23-t)],mud)
        rect(22,18-t,2,2,navy)
        rect(27,21-t,2,2,rose)
        rect(25,26,3,2,ochre)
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
    records["sluicedrop."+name] = dict(
        name=name.title(), description=f"Four-frame motion for {name}",
        region=[offset,0,128,32], animation=dict(frame_size=[32,32],frames=4,fps=8,loop=True), anchor=[16,28], dimensions_px=[128,32],
        category="sprite", subcategory=name, tags=["drain","fixture","motion",name],
        theme=["fantasy","dungeon"], file=f"portable/sluicedrop/{name}.png",
        preview=f"portable/sluicedrop/{name}.png", version="0.1.0", style="pixel-art",
        source="source/sluicedrop.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"sluicedrop.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Sluicedrop   /   Undercity     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i in range(16):
    key='sluicedrop.'+names[i//4]+' '+str(1+i%4)
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+57,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"sluicedrop-v0.1.0-contact-sheet.png")

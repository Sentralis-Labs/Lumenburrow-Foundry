"""Draw sixteen poolhiss sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/poolhiss")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
names=["steam","vent","ripple","spout"]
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
    mist,foam,sea,deep,copper,rock,calcite="#b5ecdf","#e7fff9","#33b79f","#125c65","#bb7752","#704551","#ffc786"
    if name=="steam":
        oval(3,18,26,10,rock)
        oval(3,17,26,9,copper)
        oval(5,18,22,7,deep)
        oval(6,18,20,5,sea)
        for i in range(3):
            x=9+6*i
            for j in range(4):
                k=(f+j+i)%4
                u=x+[0,2,0,-1][k]
                oval(u-2,17-4*j,4,5,mist if j<3 else foam)
            rect(x-2,21+(f+i)%2,4,1,foam)
    elif name=="vent":
        poly([(3,27),(9,17),(10,12),(21,12),(23,21),(28,27)],rock)
        poly([(5,26),(11,15),(14,14),(12,23)],copper)
        oval(8,11,15,6,calcite)
        oval(10,12,11,4,deep)
        h=[4,8,11,7][f]
        poly([(12,14),(14,15-h),(18,16-h),(19,14)],sea)
        rect(15,15-h,2,h-1,foam)
        for i in [-1,1]:
            dot(16+i*(4+f),11-h//2+f,1,mist)
    elif name=="ripple":
        oval(3,19,26,9,deep)
        oval(4,18,24,8,sea)
        w=4+f*5
        draw.ellipse((16-w//2,21-f,16+w//2,22+f),outline=foam)
        rect(7,22,3,1,mist)
        if f<3:dot(16,16+f*2,2-f//2,foam)
        else:rect(14,21,4,2,deep)
    else:
        poly([(3,4),(27,4),(25,9),(21,10),(18,14),(13,13),(10,9),(3,8)],rock)
        poly([(7,5),(23,5),(16,13)],copper)
        rect(14,6,4,7,sea)
        rect(14,8,1,5,mist)
        oval(6,24,20,4,deep)
        rect(9,25,14,1,sea)
        if f<3:
            y=[13,16,21][f]
            oval(14,y,4,4,sea)
            rect(15,y,1,2,foam)
        else:
            rect(12,24,8,2,foam)
            for x in [10,21]:rect(x,21,2,2,mist)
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
    records["poolhiss."+name] = dict(
        name=name.title(), description=f"Four-frame motion for {name}",
        region=[offset,0,128,32], animation=dict(frame_size=[32,32],frames=4,fps=8,loop=True), anchor=[16,28], dimensions_px=[128,32],
        category="sprite", subcategory=name, tags=["spring","fixture","motion",name],
        theme=["fantasy","cavern"], file=f"portable/poolhiss/{name}.png",
        preview=f"portable/poolhiss/{name}.png", version="0.1.0", style="pixel-art",
        source="source/poolhiss.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"poolhiss.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Poolhiss   /   Thermal cavern     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i in range(16):
    key='poolhiss.'+names[i//4]+' '+str(1+i%4)
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+57,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"poolhiss-v0.1.0-contact-sheet.png")

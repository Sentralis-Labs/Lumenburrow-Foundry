"""Draw sixteen quaybeat sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/quaybeat")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
names=["vendor","caller","porter","mender"]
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
    # Fixed ground plane, varied stances and separate tool arcs.
    f=index%4
    j=index//4
    y=[0,1,2,1][f]
    x=[0,1,0,-1][f]
    skin=[milk,ochre,clay,rose][j]
    shirt=[teal,red,grey,fern][j]
    if j==2:
        # Step through, then swap the planted boot.
        for k in (-1,1):
            foot=12+k*[5,0,-5,0][f]
            h=26-(2 if k==[0,1,0,-1][f] else 0)
            line([(11+k,19+y),(13+k*(2+y),23),(foot,h)],navy if k==1 else cocoa,3)
            rect(foot-1,h,6,2,wood)
    elif j==3:
        rect(4,20,12,8,wood);rect(5,22,9,2,ochre)
        line([(10,19),(18,21),(17,26)],navy,4);rect(15,25,7,3,cocoa)
    else:
        for k in (-1,1):
            line([(11+2*k,19),(11+4*k,26)],navy,4)
            rect(9+k*4,25,6,3,wood)
    poly([(5,21),(7+x,12+y),(14+x,12+y),(17,21)],shirt)
    rect(6,20,10,2,navy)
    oval(6+x,6+y,11,10,skin)
    if j==0:
        rect(5+x,5+y,12,4,white);rect(4+x,8+y,15,2,teal)
        rect(6+x,10+y,3,5,grey);rect(9+x,13+y,8,3,grey)
        rect(10,16,6,6,white)
        u=[22,23,24,23][f]
        v=[10,12,15,13][f]
        line([(u-4,v+7),(u,v),(u+4,v+7)],grey,1)
        oval(u-5,v+6,10,4,teal)
        rect(u-3,v+6,6,2,sky);rect(u+1,v+6,1,1,ink)
        rect(u-5,v+9,11,2,gold)
        hand=(u,v)
    elif j==1:
        rect(5+x,4+y,11,6,navy);rect(3+x,8+y,16,2,wood)
        rect(5+x,6+y,11,2,gold);rect(6+x,9+y,3,6,cocoa)
        rect(9,15,4,5,light);rect(10,15,2,4,red)
        u=[20,23,24,21][f];v=[12,8,11,16][f]
        b=[19,24,26,24][f]
        line([(u,v),(b,v+4)],cocoa)
        poly([(b-2,v+2),(b+1,v+2),(b+3,v+7),(b-4,v+7)],gold)
        rect(b-4,v+7,8,2,clay);rect(b-1,v+9,2,1,gold)
        hand=(u,v)
    elif j==2:
        oval(5+x,3+y,11,8,red);rect(4+x,8+y,14,2,rose)
        rect(5+x,10+y,4,4,cocoa)
        rect(15,11+y,13,11,wood)
        for k in range(3):
            rect(16+k*4,12+y,3,8,ochre)
        rect(14,11+y,15,2,cocoa);rect(14,19+y,15,2,cocoa)
        line([(15,12+y),(26,20+y)],clay)
        hand=(17,19+y)
    else:
        dot(7+x,9+y,4,cocoa);dot(5+x,14+y,2,umber)
        rect(6+x,6+y,10,4,teal);rect(9+x,6+y,5,2,sky)
        for k in range(3):
            line([(19+k*4,16),(22+k*3,26)],teal,1)
            line([(19,18+k*3),(27,16+k*3)],sky,1)
        u=[22,18,14,17][f];v=[17,15,13,17][f]
        line([(25,20),(u,v)],white,1)
        rect(u-1,v-3,3,6,gold)
        hand=(u,v+1)
    eye(13+x,10+y)
    line([(8+x,16+y),(12+x,18+y),hand],shirt,3)
    dot(*hand,2,skin)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    if bounds[3]!=28:
        raise ValueError("Floating feet")
    if f!=3:
        continue
    offset=32*(index-3)
    strip=atlas.crop((offset,0,offset+128,32))
    if len({strip.crop((32*j,0,32*j+32,32)).tobytes() for j in range(4)})!=4:
        raise ValueError("Repeated work pose")
    strip.save(out / (name+".png"))
    records["quaybeat."+name] = dict(
        name=name.title(), description=f"Four-frame harbor loop for {name}",
        region=[offset,0,128,32], animation=dict(frame_size=[32,32],frames=4,fps=8,loop=True), anchor=[16,28], dimensions_px=[128,32],
        category="sprite", subcategory=name, tags=["worker","character","work",name],
        theme=["fantasy","harbor"], file=f"portable/quaybeat/{name}.png",
        preview=f"portable/quaybeat/{name}.png", version="0.1.0", style="pixel-art",
        source="source/quaybeat.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"quaybeat.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Quaybeat   /   Harbor jobs     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i in range(16):
    key='quaybeat.'+names[i//4]+' '+str(1+i%4)
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+57,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"quaybeat-v0.1.0-contact-sheet.png")

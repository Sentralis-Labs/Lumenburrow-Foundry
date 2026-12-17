"""Draw sixteen fieldbeat sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/fieldbeat")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
names=["raker","picker","grower","binder"]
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
    # Grounded stance with shoulder and tool movement.
    f=index%4
    j=index//4
    y=[0,1,2,1][f]
    x=[0,1,2,0][f]
    shirt=[fern,rose,grey,clay][j]
    skin=[milk,clay,ochre,milk][j]
    for side in (-1,1):
        line([(12+side*2+x,19+y),(13+x+side*3,23),(12+side*4,26)],navy,3)
        rect(10+side*4,26,6,2,cocoa)
    poly([(7+x,21+y),(8+x,13+y),(16+x,13+y),(18+x,21+y)],shirt)
    rect(9+x,20+y,8,2,umber)
    oval(8+x,6+y,10,10,skin)
    eye(14+x,10+y)
    if j==0:
        rect(6+x,5+y,11,4,ochre);rect(3+x,8+y,18,2,milk)
        rect(7+x,10+y,3,4,cocoa)
    if j==1:
        dot(8+x,6+y,3,umber);rect(7+x,6+y,11,3,cocoa)
        rect(7+x,9+y,4,5,umber);rect(11+x,6+y,5,2,rose)
    if j==2:
        oval(5+x,4+y,10,5,navy);rect(7+x,8+y,3,6,navy);rect(7+x,6+y,12,3,leaf)
        rect(10+x,13+y,8,3,cocoa)
    if j==3:
        rect(6+x,5+y,11,5,umber);rect(6+x,8+y,14,2,rose)
        rect(6+x,9+y,4,7,clay)
    if j==0:
        # Rake draws in, then lifts for the return.
        u=[26,23,20,23][f];v=[25,25,25,21][f]
        line([(9+x,12+y),(u,v)],wood)
        rect(u-3,v,7,2,grey)
        for k in (-3,0,3):
            rect(u+k,v+1,1,1,navy)
        hand=(17+x,17+y)
    elif j==1:
        # Gather the fruit from a high branch toward the basket.
        u=[23,25,22,20][f];v=[10,8,13,17][f]
        rect(18,19,10,7,wood);rect(17,19,12,2,ochre)
        rect(19,22,8,1,clay)
        dot(u,v,3,red);rect(u,v-4,3,2,leaf)
        hand=(u-2,v+2)
    elif j==2:
        # Water falls in an arc from the tipped can.
        v=[15,16,18,17][f]
        rect(16+x,v,8,7,teal);rect(16+x,v+2,8,2,sky)
        line([(20+x,v+5),(26,v-2+y*2)],teal,3)
        if f:
            rect(27,v+2+y,2,2,sky);rect(26,23+f,2,2,sky)
        hand=(17+x,v)
    else:
        # Shake a sheaf.
        u=[23,25,24,21][f]
        for k in (-3,0,3):
            line([(22,24),(u+k,8+y)],ochre)
            oval(u+k-1,5+y,3,6,gold)
        rect(19,16+y,7,3,red)
        hand=(21,17+y)
    line([(10+x,16+y),(14+x,18+y),hand],shirt,3)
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
    records["fieldbeat."+name] = dict(
        name=name.title(), description=f"Four-frame harvest loop for {name}",
        region=[offset,0,128,32], animation=dict(frame_size=[32,32],frames=4,fps=8,loop=True), anchor=[16,28], dimensions_px=[128,32],
        category="sprite", subcategory=name, tags=["worker","character","work",name],
        theme=["fantasy","farm"], file=f"portable/fieldbeat/{name}.png",
        preview=f"portable/fieldbeat/{name}.png", version="0.1.0", style="pixel-art",
        source="source/fieldbeat.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"fieldbeat.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Fieldbeat   /   Harvest jobs     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i in range(16):
    key='fieldbeat.'+names[i//4]+' '+str(1+i%4)
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+57,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"fieldbeat-v0.1.0-contact-sheet.png")

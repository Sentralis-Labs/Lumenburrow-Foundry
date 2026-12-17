"""Draw sixteen hoprise sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/hoprise")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
names=["hops","barley","clover","peas"]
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
    pine,peat,sprout,ripe,cream="#2f5442","#784435","#a5cd5a","#eff27c","#fff8ce"
    oval(6,23,20,5,peat)
    rect(10,24,5,2,clay)
    if name=="hops":
        rect(14,4,3,22,clay)
        rect(10,4,12,3,umber)
        for j in range(1+2*f):
            x=16+(-1)**j*3
            y=23-3*j
            line([(32-x,y+2),(x,y)],pine)
            oval(x-3,y-2,7,4,leaf)
            if f==3 and j in (1,2,4,5):
                oval(x-2,y+1,5,6,ripe)
                rect(x-1,y+3,2,1,ochre)
    elif name=="barley":
        for j in range(-2,3):
            x=16+j*(2+f//2)
            y=20-4*f+abs(j)*2
            line([(16+j,25),(x,y)],pine if f<3 else clay)
            if f<2:
                line([(x,y+2),(x+j,y-1)],leaf)
            else:
                for t in range(3):
                    rect(x-1,y+2*t,3,2,ochre if f==3 else leaf)
                    rect(x-1+t%2,y+2*t,1,1,milk)
                rect(x,y-4,1,4,clay)
    elif name=="clover":
        for j in range(1+f*2):
            x=16+[-1,5,-6,1,9,-9,3][j]
            y=23-4*f+[0,3,2,6,7,6,-3][j]
            line([(16,25),(x,y)],pine)
            for a,b in [(-2,0),(2,0),(0,-2)]:dot(x+a,y+b,2,fern if j%2 else leaf)
            if f==3 and j in [1,2,6]:
                dot(x,y-2,3,red);dot(x-1,y-3,2,rose)
    else:
        for x in [8,23]:rect(x,6,2,20,umber)
        for y in (8,14,20):rect(8,y,16,1,clay)
        for j in range(1+f*2):
            x=13+6*(j%2)
            y=23-3*j
            line([(32-x,y+2),(x,y)],fern)
            oval(x-3,y-2,7,4,pine)
            if f==2:dot(x,y,1,rose)
            if f==3 and j>0:
                line([(x,y),(x+2,y+4)],leaf,3)
                rect(x,y,1,3,sprout)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    if bounds[3]!=28:
        raise ValueError("Plant baseline")
    if f!=3:
        continue
    offset=32*(index-3)
    strip=atlas.crop((offset,0,offset+128,32))
    if len({strip.crop((32*j,0,32*j+32,32)).tobytes() for j in range(4)})!=4:
        raise ValueError("Repeated growth stage")
    strip.save(out / (name+".png"))
    records["hoprise."+name] = dict(
        name=name.title(), description=f"Four-stage growth for {name}",
        region=[offset,0,128,32], animation=dict(frame_size=[32,32],frames=4,fps=2,loop=False), anchor=[16,28], dimensions_px=[128,32],
        category="sprite", subcategory=name, tags=["garden","plant","grow",name],
        theme=["medieval","rural"], file=f"portable/hoprise/{name}.png",
        preview=f"portable/hoprise/{name}.png", version="0.1.0", style="pixel-art",
        source="source/hoprise.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"hoprise.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Hoprise   /   Growth stages     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i in range(16):
    key='hoprise.'+names[i//4]+' '+str(1+i%4)
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+57,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"hoprise-v0.1.0-contact-sheet.png")

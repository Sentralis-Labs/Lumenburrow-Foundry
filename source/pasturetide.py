"""Draw sixteen pasturetide sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pasturetide")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
names=["cow","sheep","hen","goose"]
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
    # Ground contact is fixed while heads and tails change pose.
    f=index%4
    j=index//4
    y=(0,3,7,4)[f]
    x=(0,2,2,1)[f]
    t=(0,1,0,-1)[f]
    if j in [0,1]:
        for a in [7,10,16,19]:
            rect(a,19,2,8,clay if j==0 else umber)
            rect(a,26,3,2,navy)
    if j==0:
        line([(7,14),(4,17+t),(4+t,21+t)],cocoa)
        dot(4+t,21+t,1,umber)
        oval(5,10,17,13,milk)
        oval(6,12,7,7,umber);rect(15,11,4,4,cocoa)
        line([(17,15),(21+x,13+y)],milk,5)
        oval(18+x,8+y,8,10,clay)
        rect(18+x,15+y,9,4,rose)
        rect(23+x,16+y,2,1,cocoa)
        rect(19+x,6+y,2,4,white);rect(24+x,6+y,2,4,white)
        rect(15+x,9+y,5,3,umber);eye(22+x,11+y)
    elif j==1:
        dot(5,14+t,3,grey)
        for a,b in [(8,14),(11,11),(16,12),(19,15),(9,18),(15,18)]:
            dot(a,b,5,grey);dot(a,b,4,white)
        oval(7,18,12,4,grey)
        oval(18+x,10+y,8,10,umber)
        oval(16+x,8+y,10,5,grey)
        rect(15+x,13+y,5,2,grey);rect(21+x,13+y,4,4,ochre);eye(22+x,13+y)
    elif j==2:
        for a in (12,17):
            rect(a,20,2,7,ochre);rect(a,26,4,2,clay)
        poly([(3,9+t),(10,14),(13,21),(6,19)],fern)
        oval(7,12,15,11,clay)
        oval(8,14+t,10,6,ochre)
        line([(17,16),(22+x,12+y)],milk,6)
        dot(21+x,12+y,4,milk)
        rect(19+x,6+y,5,4,red);dot(21+x,6+y,1,red)
        eye(21+x,10+y)
        poly([(24+x,12+y),(27+x,13+y+y//2),(24+x,15+y)],ochre)
    else:
        for a in (12,18):
            rect(a,20,2,7,clay);rect(a,26,5,2,ochre)
        poly([(3,11+t),(11,16),(11,21),(5,19)],grey)
        oval(6,13,16,10,white);oval(7,15,10,5,grey)
        line([(18,17),(17+x,10+y),(22+x,8+2*y)],white,4)
        dot(21+x,8+2*y,3,white);eye(21+x,7+2*y)
        rect(24+x,9+2*y,4,3,ochre)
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
    records["pasturetide."+name] = dict(
        name=name.title(), description=f"Four-frame feeding loop for {name}",
        region=[offset,0,128,32], animation=dict(frame_size=[32,32],frames=4,fps=8,loop=True), anchor=[16,28], dimensions_px=[128,32],
        category="sprite", subcategory=name, tags=["animal","character","feed",name],
        theme=["fantasy","farm"], file=f"portable/pasturetide/{name}.png",
        preview=f"portable/pasturetide/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pasturetide.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"pasturetide.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Pasturetide   /   Pasture loops     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i in range(16):
    key='pasturetide.'+names[i//4]+' '+str(1+i%4)
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+57,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pasturetide-v0.1.0-contact-sheet.png")

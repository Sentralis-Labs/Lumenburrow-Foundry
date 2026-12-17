"""Draw sixteen ridgepost sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/ridgepost")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
names=["porter","scout","scribe","medic"]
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
    # Opposing arm swing, alternating foot contact and carried loads.
    f=index%4
    y=[0,-1,0,-1][f]
    stride=[3,0,-3,0][f]
    arm=[-3,1,3,-1][f]
    coat=[clay,fern,grey,rose][index//4]
    face=[milk,ochre,clay,milk][index//4]
    def leg(near):
        x=15+(1 if near else -1)
        d=stride if near else -stride
        lift=3 if f==(3 if near else 1) else 0
        line([(x,20+y),(x+d//2+lift,23+y),(x+d,26-lift)],navy if not near else cocoa,3)
        rect(x+d-1,26-lift,5,2,umber if near else navy)
    leg(False)
    line([(17,16+y),(21-arm,21+y)],navy,3)
    if name=="porter":
        rect(4,8+y,10,15,cocoa);rect(5,9+y,8,12,ochre)
        rect(8,8+y,2,15,clay);rect(4,14+y,10,2,clay)
        rect(6,6+y,7,3,grey)
        rect(12,13+y,9,10,coat)
    elif name=="scout":
        poly([(15,12+y),(3,19+y+f%2),(8,24+y),(19,21+y)],fern)
        poly([(14,13+y),(5,21+y),(11,19+y)],leaf)
        rect(11,12+y,10,11,coat)
        rect(16,17+y,6,5,cocoa);rect(18,18+y,2,2,ochre)
    elif name=="scribe":
        rect(7,11+y,8,12,umber)
        for j in range(3):
            rect(6+j*3,7+y+j,3,12,milk)
            rect(6+j*3,12+y,3,2,clay)
        poly([(13,12+y),(20,13+y),(23,23+y),(10,23+y)],grey)
        rect(11,21+y,11,2,navy)
    else:
        rect(6,12+y,9,10,fern);rect(8,10+y,5,3,white)
        rect(7,14+y,4,5,white);rect(8,13+y,2,2,ochre);rect(8,17+y,3,2,teal)
        rect(12,12+y,9,12,rose)
        rect(13,18+y,8,2,milk)
    leg(True)
    oval(13,6+y,11,10,face);rect(22,11+y,3,2,face)
    eye(20,10+y)
    if name=="porter":
        oval(12,4+y,12,7,clay);rect(12,8+y,15,2,ochre)
        rect(12,9+y,4,5,cocoa)
    elif name=="scout":
        poly([(10,9+y),(14,4+y),(21,4+y),(25,9+y)],leaf)
        rect(11,8+y,6,7,fern);line([(14,6+y),(9,5+y)],rose)
    elif name=="scribe":
        rect(12,6+y,6,9,navy);rect(10,7+y,17,3,navy)
        rect(14,4+y,9,4,grey);rect(16,5+y,4,2,gold)
    else:
        oval(12,5+y,12,6,white);rect(11,8+y,14,2,rose)
        rect(16,4+y,4,4,white);rect(17,5+y,2,2,rose)
        rect(12,10+y,4,5,cocoa)
    rect(13,14+y,10,2,ochre if name!="porter" else leaf)
    line([(15,16+y),(16+arm,20+y)],coat,3)
    dot(17+arm,21+y,1,face)
    if name=="scout":
        line([(21-arm,21+y),(24-arm,18+y)],navy,2)
        line([(24-arm,16+y),(24-arm,26)],cocoa)
        dot(24-arm,18+y,1,face)
        dot(24-arm,16+y,1,ochre)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError((name, f, bounds))
    atlas.paste(cell,(32*index,0))
    if bounds[3]!=28:
        raise ValueError("Floating feet")
    if f!=3:
        continue
    offset=32*(index-3)
    strip=atlas.crop((offset,0,offset+128,32))
    if len({strip.crop((32*j,0,32*j+32,32)).tobytes() for j in range(4)})!=4:
        raise ValueError("Repeated gait phase")
    strip.save(out / (name+".png"))
    records["ridgepost."+name] = dict(
        name=name.title(), description=f"Four-frame walk for {name}",
        region=[offset,0,128,32], animation=dict(frame_size=[32,32],frames=4,fps=8,loop=True), anchor=[16,28], dimensions_px=[128,32],
        category="sprite", subcategory=name, tags=["courier","character","walk",name],
        theme=["fantasy","mountain"], file=f"portable/ridgepost/{name}.png",
        preview=f"portable/ridgepost/{name}.png", version="0.1.0", style="pixel-art",
        source="source/ridgepost.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"ridgepost.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Ridgepost   /   Mountain couriers     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i in range(16):
    key='ridgepost.'+names[i//4]+' '+str(1+i%4)
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+57,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"ridgepost-v0.1.0-contact-sheet.png")

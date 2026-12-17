"""Draw sixteen pawamble sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pawamble")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
names=["hazel","bristle","thistle","pip"]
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
    # Far feet lead the near feet by half a cycle.
    f=index%4
    y=[0,-1,0,-1][f]
    swing=[2,0,-2,0][f]
    def foot(x,tone,near):
        d=swing if near else -swing
        lift=2 if f==(3 if near else 1) else 0
        line([(x,20+y),(x+d,26-lift)],tone,3)
        rect(x+d-1,26-lift,5,2,tone)
    foot(16,umber,False)
    if name=="hazel":
        oval(3,5+y+swing,10,14,clay)
        dot(8,9+y+swing,4,ochre)
        line([(8,10+y+swing),(6,15+y),(12,21+y)],clay,4)
        oval(9,13+y,14,12,clay);oval(15,15+y,8,9,milk)
        poly([(14,14+y),(15,5+y),(20,12+y)],clay)
        oval(14,9+y,13,11,ochre);oval(20,15+y,8,5,milk)
        rect(26,15+y,3,2,navy);eye(21,11+y)
        foot(16,clay,True)
        dot(22-swing,21+y,3,cocoa);rect(19-swing,18+y,6,2,ochre)
    elif name=="bristle":
        oval(6,11+y,19,14,umber)
        for j in range(5):
            x=3+j*3
            poly([(x,11+y-j%2*3),(x+8,14+y),(x+5,21+y)],cocoa if j%2 else clay)
        oval(14,13+y,13,12,umber);poly([(22,15+y),(29,21+y),(20,24+y)],umber)
        oval(15,14+y,11,10,milk);poly([(22,16+y),(28,21+y),(20,23+y)],milk)
        rect(26,19+y,3,3,navy);eye(20,16+y)
        dot(16,15+y,2,rose);foot(13,clay,True)
        line([(9,12+y),(11+swing,6+y)],fern)
        oval(9+swing,5+y,7,4,leaf)
    elif name=="thistle":
        dot(7,21+y,4,white)
        oval(8,13+y,15,12,grey);oval(13,16+y,10,8,white)
        for x in (13,20):
            line([(x+2,14+y),(x+swing,5+y)],grey,5)
            line([(x+2,11+y),(x+swing,5+y)],rose,2)
        oval(14,10+y,13,11,grey);oval(18,16+y,10,5,white)
        rect(26,16+y,3,2,rose);eye(21,12+y);foot(16,grey,True)
        line([(16,20+y),(22-swing,22+y)],milk,3)
    elif name=="pip":
        line([(11,21+y),(6,24+y),(4,20+swing),(6,17+swing)],rose)
        oval(9,14+y,15,11,fern)
        dot(15,11+y,6,grey);dot(15,11+y,4,rose)
        oval(14,12+y,12,9,grey);poly([(23,13+y),(29,18+y),(20,20+y)],grey)
        eye(21,13+y);rect(27,17+y,2,2,navy)
        foot(16,grey,True)
        rect(14,19+y,9,3,ochre);line([(17,21+y),(9-swing,18+y)],ochre)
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
        raise ValueError("Repeated gait phase")
    strip.save(out / (name+".png"))
    records["pawamble."+name] = dict(
        name=name.title(), description=f"Four-frame walk for {name}",
        region=[offset,0,128,32], animation=dict(frame_size=[32,32],frames=4,fps=8,loop=True), anchor=[16,28], dimensions_px=[128,32],
        category="sprite", subcategory=name, tags=["woodland","character","walk",name],
        theme=["fantasy","forest"], file=f"portable/pawamble/{name}.png",
        preview=f"portable/pawamble/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pawamble.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"pawamble.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Pawamble   /   Woodland walks     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i in range(16):
    key='pawamble.'+names[i//4]+' '+str(1+i%4)
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+57,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pawamble-v0.1.0-contact-sheet.png")

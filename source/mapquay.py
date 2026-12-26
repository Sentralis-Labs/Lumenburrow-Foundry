"""Draw sixteen mapquay sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/mapquay")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["globe","arch","compass","window","quay","roof","parapet","draft","scrolls","astrolabe","binding","lamp","chart","divider","quill","tide"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,soil,wood,cream,sun,pink,red,berry,sage,moss,teal,plum="#452130","#6e3741","#b66845","#ffe8b8","#ffb834","#ff9696","#e84455","#941c4b","#95b545","#438660","#2a5856","#894168"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    jade,navy,glass,slate,lime,paper,brass="#286364","#292240","#5364ae","#756679","#70d4b3","#ffe9b5","#e3a75a"
    def sphere(f):
        rect(14,16,4,10,wood);rect(8,25,16,3,soil)
        oval(5,3,22,21,brass);oval(7,5,18,17,glass)
        for k in range(8):
            x=(2*k+2*f)%16+8
            y=9+((k*7)%9)
            if (x-15)**2+(y-13)**2<57:rect(x,y,2,2,paper if k%3 else lime)
        rect(6,13,20,1,brass);rect(9+f*2,10 if f in (0,7) else 8,1,7 if f in (0,7) else 11,lime)
    def frame():
        for u in (4,24):rect(u,4,4,23,slate);rect(u-1,22,6,6,navy)
        rect(3,3,26,4,navy)
    def desk():
        for u in (6,22):rect(u,15,4,12,soil)
        rect(4,12,24,6,navy);rect(3,12,26,2,brass)
    def dial(u,v,r):
        oval(u-r,v-r,2*r+1,2*r+1,brass);oval(u-r+2,v-r+2,2*r-3,2*r-3,navy)
        line([(u-r+2,v),(u+r-2,v)],paper,1);line([(u,v-r+2),(u,v+r-2)],paper,1)
        line([(u-3,v+3),(u+3,v-3)],brass)
    if name=="globe":sphere(0)
    elif name=="arch":
        frame();line([(7,16),(10,10),(16,5),(22,10),(25,16)],slate,3);oval(13,4,6,6,brass)
    elif name=="compass":
        frame();rect(8,6,16,21,jade);dial(16,15,9)
    elif name=="window":
        frame()
        for j in range(3):
            u=9+5*j;v=8+3*abs(j-1)
            poly([(u,v+3),(u+2,v),(u+4,v+3),(u+4,24),(u,24)],glass if j!=1 else jade)
            rect(u+2,v+4,1,8,brass)
    elif name=="quay":
        rect(4,5,24,22,navy)
        for v in range(6,24,5):
            for u in (5,11,17,23):rect(u,v,5,4,slate)
        rect(4,25,24,2,brass)
    elif name=="roof":
        for j in range(7):rect(4,8+j*3,24,3,jade if j%2 else teal)
        rect(4,6,24,3,brass)
        for u in (5,24):rect(u,3,3,7,navy)
    elif name=="parapet":
        for u in range(5,27,5):rect(u,11,3,13,slate);oval(u-1,16,5,6,navy)
        rect(4,10,25,4,slate);rect(4,23,25,4,navy)
        for u in (5,25):rect(u,5,3,6,jade)
    elif name=="draft":
        desk();rect(7,6,18,10,paper)
        for u in (5,23):rect(u,5,4,13,wood)
        line([(10,13),(13,9),(16,12),(20,8)],jade)
    elif name=="scrolls":
        rect(5,4,22,24,navy)
        for j in range(3):
            for k in range(3):oval(7+j*6,6+k*7,6,6,paper);oval(9+j*6,8+k*7,3,3,soil)
    elif name=="astrolabe":
        rect(13,15,6,12,wood);dial(16,12,10)
        line([(9,19),(23,5)],red)
    elif name=="binding":
        desk()
        for j in range(3):rect(6,6+3*j,12,3,jade if j%2 else glass);rect(9,6+3*j,8,1,paper)
        oval(20,8,6,6,navy)
    elif name=="lamp":
        line([(8,27),(8,8),(21,5),(21,10)],brass,3);rect(3,25,11,3,navy)
        rect(16,10,10,11,paper)
        for v in (9,19):rect(15,v,12,4,jade)
    elif name=="chart":
        rect(4,4,24,24,brass);rect(5,5,22,22,paper);line([(5,16),(12,12),(14,19),(21,17),(27,23)],glass,3);oval(18,7,6,6,brass)
    elif name=="divider":
        line([(6,26),(16,7),(26,26)],brass,3);rect(9,17,14,2,slate);oval(12,3,8,8,navy)
    elif name=="quill":
        oval(5,17,12,10,navy);poly([(10,22),(15,7),(27,4),(23,14)],lime);line([(9,23),(24,7)],jade)
    else:
        rect(3,18,26,5,glass)
        for j in range(3):poly([(4+j*8,18),(8+j*8,11),(12+j*8,18)],glass)
        rect(4,24,24,2,teal)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["mapquay."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["canal","cartographer","gothic",name],
        theme=["canal","cartographer"], file=f"portable/mapquay/{name}.png",
        preview=f"portable/mapquay/{name}.png", version="0.1.0", style="pixel-art",
        source="source/mapquay.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




charting=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    sphere(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'globe.png').tobytes()
    unique.add(cell.tobytes())
    charting.paste(cell,(32*frame,0))
assert len(unique)==8
charting.save(out/"charting.png")
records["mapquay.globe"]["animations"]={"sphere":dict(file="portable/mapquay/charting.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"mapquay.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Canal Map House Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"mapquay-v0.1.0-contact-sheet.png")

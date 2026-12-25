"""Draw sixteen wagloop sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/wagloop")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["dog","tunnel","weave","ribbon","hoop","bowl","whistle","clock","jump","bone","ball","leash","flag","shade","paw","trophy"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,soil,wood,cream,sun,pink,red,berry,sage,moss,teal,plum="#212548","#303e82","#b66845","#ffe8b8","#ffb834","#81ccef","#ef572d","#941c4b","#95b545","#438660","#2a5856","#894168"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    def run(f):
        y=15+[0,1,0,-1,-2,-1,0,1][f]
        for x,k in [(10,0),(19,4)]:
            for back in (1,0):
                j=(k+f+2*back)%8
                dx=[-5,-4,-2,2,5,4,1,-2][j]
                h=[0,0,0,1,2,4,4,2][j]
                c=ink if back else wood
                line([(x,y+2),(x+dx//2,y+6),(x+dx,26-h)],c,3)
                rect(x+dx,25-h,4,2,c)
        line([(10,y+1),(5,y-2),(4,y-5+f%3)],wood,3)
        oval(7,y-2,16,9,wood)
        rect(16,y,6,5,cream)
        oval(17,y-8,10,10,wood)
        rect(24,y-4,5,4,cream)
        rect(27,y-4,2,2,ink)
        rect(23,y-6,2,2,ink)
        line([(19,y-7),(14,y-8+f%4)],ink,4)
        rect(17,y,7,2,red)
    if name=="dog": run(0)
    elif name=="tunnel":
        oval(6,5,22,21,soil)
        oval(4,8,20,19,pink)
        oval(5,10,17,17,sun)
        oval(7,12,13,15,ink)
        rect(4,23,21,4,ink)
    elif name=="weave":
        for x in (6,14,22):
            rect(x,5,3,21,soil)
            for y in (8,15): rect(x,y,3,4,red)
        rect(4,24,24,3,pink)
    elif name=="ribbon":
        for x in (10,18): rect(x,15,5,13,soil)
        oval(7,4,18,18,pink)
        oval(10,7,12,12,sun)
        rect(15,9,3,8,cream)
    elif name=="hoop":
        for x in (5,24): rect(x,5,3,23,soil)
        rect(5,5,22,3,ink)
        oval(7,8,18,18,red)
        oval(10,11,12,12,sun)
        oval(11,12,10,10,soil)
    elif name=="bowl":
        oval(4,10,24,15,red)
        rect(5,15,22,8,red)
        oval(4,7,24,12,soil)
        oval(6,9,20,8,pink)
        rect(10,10,7,2,cream)
    elif name=="whistle":
        oval(4,11,15,15,soil)
        oval(7,14,8,8,pink)
        line([(14,16),(25,8)],soil,7)
        rect(21,6,4,4,red)
    elif name=="clock":
        rect(13,4,7,5,red)
        oval(5,7,22,21,ink)
        oval(8,10,16,15,cream)
        line([(16,12),(16,18),(22,14)],red)
    elif name=="jump":
        for x in (5,24): rect(x,6,3,22,soil)
        for i in range(4): rect(7,12+3*i,18,3,red if i%2 else sun)
    elif name=="bone":
        for x,y in ((6,18),(11,23),(20,6),(25,11)): oval(x-3,y-3,7,7,wood)
        line([(8,21),(22,9)],wood,7)
        line([(9,20),(22,9)],cream,4)
    elif name=="ball":
        oval(5,5,22,22,moss)
        oval(6,5,20,18,sage)
        draw.arc((1,5,13,26),270,90,cream,2)
        draw.arc((20,6,33,27),90,270,cream,2)
    elif name=="leash":
        oval(6,4,13,15,red)
        oval(9,7,7,9,ink)
        line([(12,17),(19,25),(25,20),(23,13)],soil,3)
        rect(21,9,5,5,sun)
    elif name=="flag":
        rect(6,4,3,24,soil)
        for j in range(3):
            for i in range(4): rect(9+i*4,5+j*4,4,4,ink if (i+j)%2 else cream)
    elif name=="shade":
        for x in (6,23): rect(x,13,3,14,ink)
        draw.polygon([(3,15),(16,4),(28,15)],soil)
        draw.polygon([(10,15),(16,4),(21,15)],pink)
        rect(4,14,24,4,red)
    elif name=="paw":
        for x,y in [(5,12),(11,7),(18,7),(24,12)]: oval(x-2,y-3,6,7,soil)
        oval(8,15,16,12,soil)
        oval(11,16,10,7,pink)
    else:
        rect(6,20,21,6,soil)
        rect(14,11,5,11,sun)
        oval(5,6,23,9,wood)
        rect(9,5,15,10,sun)
        oval(10,8,13,10,sun)
        rect(12,7,3,7,cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["wagloop."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["dog","agility","sport",name],
        theme=["sport","park"], file=f"portable/wagloop/{name}.png",
        preview=f"portable/wagloop/{name}.png", version="0.1.0", style="pixel-art",
        source="source/wagloop.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




stride=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    run(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'dog.png').tobytes()
    unique.add(cell.tobytes())
    stride.paste(cell,(32*frame,0))
assert len(unique)==8
stride.save(out/"stride.png")
records["wagloop.dog"]["animations"]={"run":dict(file="portable/wagloop/stride.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"wagloop.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Dog Agility Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"wagloop-v0.1.0-contact-sheet.png")

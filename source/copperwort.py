"""Draw sixteen copperwort sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/copperwort")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["flask","gate","inlay","bench","niche","hearth","vault","still","spinner","lens","balance","mortar","tower","crystal","quicksilver","grimoire"]):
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
    brass,stone,glass,slate,ruby,shade="#e29b51","#887b91","#40dac3","#4e4866","#ca3458","#352645"
    def flask(f):
        rect(12,8,8,11,glass)
        oval(6,14,20,15,glass)
        oval(8,16,16,11,teal)
        rect(10,7,12,3,brass)
        for j in range(3):
            t=(f+3*j)%8
            oval(10+j*4,18-2*t,3,3,cream if t<3 else ruby)
    def base():
        rect(6,24,20,4,slate);rect(8,22,16,3,brass)
    def posts():
        for x in (4,23):
            rect(x,10,5,17,slate)
            for y in (10,24):rect(x-1,y,7,3,stone)
    if name=="flask":flask(0)
    elif name=="gate":
        posts()
        line([(6,11),(16,4),(25,11)],stone,4)
        oval(13,3,6,6,brass)
    elif name=="inlay":
        rect(4,4,24,24,slate)
        line([(7,11),(16,24),(25,11),(7,11)],glass)
        line([(7,20),(16,6),(25,20),(7,20)],brass)
    elif name=="bench":
        for x in (5,24):rect(x,5,4,22,stone)
        rect(3,4,26,4,slate);rect(3,16,26,4,slate)
        for x in (9,18):rect(x,17,5,2,glass)
    elif name=="niche":
        posts()
        rect(6,5,20,21,shade)
        for y in (5,12,19,25):rect(5,y,22,3,stone)
    elif name=="hearth":
        posts()
        poly([(5,15),(12,6),(12,3),(20,3),(20,6),(27,15)],stone)
        rect(4,14,24,3,slate)
        for x in (10,15,20):rect(x,20,3,6,ruby)
    elif name=="vault":
        posts()
        for x in (5,26):line([(x,13),(16,4),(31-x,13)],stone,3)
        line([(4,7),(27,7)],brass)
        rect(14,4,4,14,slate)
    elif name=="still":
        base()
        oval(4,11,14,13,teal)
        rect(9,6,5,9,brass)
        line([(11,6),(23,11),(23,17)],brass)
        oval(19,16,9,8,glass)
    elif name=="spinner":
        base()
        rect(13,10,6,13,stone)
        for x in (5,13,21):
            rect(x,7,5,12,glass if x!=13 else ruby)
            rect(x-1,6,7,3,brass)
        rect(4,12,24,3,slate)
    elif name=="lens":
        base()
        oval(5,3,22,20,brass);oval(7,5,18,16,teal)
        line([(10,15),(17,8)],glass)
    elif name=="balance":
        base()
        rect(14,4,4,19,brass);rect(6,7,20,3,wood)
        for x in (6,25):
            rect(x,9,2,9,brass)
            oval(x-3,15,8,5,stone)
    elif name=="mortar":
        base()
        line([(16,15),(24,5)],brass,5)
        oval(5,12,22,12,slate)
        oval(5,11,22,7,ruby)
    elif name=="tower":
        base()
        for j,c in enumerate((glass,teal,ruby)):
            oval(9,4+j*6,14,7,c)
            rect(7,9+j*6,18,2,brass)
        for x in (7,23):rect(x,4,2,19,stone)
    elif name=="crystal":
        poly([(16,3),(25,14),(16,28),(7,14)],teal)
        poly([(16,3),(16,28),(7,14)],glass)
    elif name=="quicksilver":
        poly([(15,3),(24,18),(7,18)],stone)
        oval(7,12,18,16,stone);oval(10,16,5,7,cream)
    else:
        rect(6,4,20,24,ruby);rect(7,4,4,24,brass)
        poly([(18,8),(23,16),(18,24),(13,16)],glass)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["copperwort."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["alchemy","laboratory","cellar",name],
        theme=["alchemy","laboratory"], file=f"portable/copperwort/{name}.png",
        preview=f"portable/copperwort/{name}.png", version="0.1.0", style="pixel-art",
        source="source/copperwort.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




bubbling=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    flask(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'flask.png').tobytes()
    unique.add(cell.tobytes())
    bubbling.paste(cell,(32*frame,0))
assert len(unique)==8
bubbling.save(out/"bubbling.png")
records["copperwort.flask"]["animations"]={"flask":dict(file="portable/copperwort/bubbling.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"copperwort.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Alchemist Cellar Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"copperwort-v0.1.0-contact-sheet.png")

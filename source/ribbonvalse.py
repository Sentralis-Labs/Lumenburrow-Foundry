"""Draw sixteen ribbonvalse sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/ribbonvalse")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["dancer","curtain","glass","altar","parquet","mosaic","rail","fan","crescent","rose","raven","duke","jester","mask","ribbon","invitation"]):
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
    velvet,ruby,gilt,moon,deep,glass,stone="#652344","#ce4057","#ffc974","#c8eaf3","#22203c","#5372a5","#6c5770"
    def guest(u,v,c,d):
        oval(u-5,v-8,11,10,gilt)
        rect(u-6,v-6,13,4,d);rect(u-4,v-5,2,2,deep);rect(u+3,v-5,2,2,deep)
        rect(u-3,v+1,7,7,c);rect(u-4,v+6,9,2,gilt)
    def sway(f):
        x=[0,1,2,1,0,-1,-2,-1][f]
        y=[-2,-1,0,1,2,1,0,-1][f]
        u=16+x
        poly([(u-3,16),(u+3,16),(u+9-y,26),(u-10-y,26)],velvet)
        poly([(u,16),(u+4,16),(u+5-y,24),(u-5-y,24)],ruby)
        line([(u-10,16-y),(u,12),(u+8,8+y)],gilt)
        guest(u,11,ruby,velvet)
        line([(u+8,8+y),(u+10,6+y)],moon)
    if name=="dancer":sway(0)
    elif name in ("curtain","glass","altar"):
        for x in (4,24):rect(x,6,4,21,stone);rect(x,23,4,2,gilt)
        rect(4,4,24,4,deep);rect(3,3,26,2,gilt)
        if name=="curtain":
            for s in (-1,1):
                poly([(16,6),(16+12*s,6),(16+9*s,18),(16+12*s,26),(16+6*s,26),(16+8*s,15)],ruby)
            oval(13,4,6,6,gilt)
        elif name=="glass":
            rect(9,8,14,18,gilt);rect(10,9,12,16,glass);line([(12,19),(19,12)],moon)
        else:
            rect(9,21,14,5,stone)
            for k in (-1,0,1):
                h=12+abs(k)*3
                rect(15+k*5,h,2,22-h,gilt);oval(14+k*5,h-4,4,5,ruby)
    elif name=="parquet":
        for j in range(4):
            for k in range(4):
                u,v=4+j*6,4+k*6
                rect(u,v,6,6,velvet);rect(u,v,5 if (k+j)%2 else 2,2 if (k+j)%2 else 5,wood)
    elif name=="mosaic":
        rect(4,4,24,24,deep);oval(6,6,20,20,gilt);oval(8,8,16,16,teal)
        poly([(16,7),(24,16),(16,24),(7,16)],gilt)
    elif name=="rail":
        for u in range(5,27,5):rect(u,10,2,14,stone);oval(u-1,14,4,5,glass)
        rect(3,7,26,4,gilt);rect(3,23,26,4,stone)
    elif name=="fan":
        poly([(5,26),(14,11),(20,19)],gilt)
        poly([(5,4),(14,13),(23,4),(29,11),(14,23),(2,11)],ruby)
        for u in range(5,29,6):line([(14,22),(u,9)],gilt,1)
    elif name=="crescent":
        poly([(4,26),(16,13),(28,26)],glass);guest(16,13,glass,teal)
        for u in (9,21):rect(u,2,3,7,moon)
    elif name=="rose":
        poly([(3,27),(16,14),(23,27)],velvet);guest(14,13,velvet,ruby)
        oval(17,3,8,7,ruby);rect(20,5,3,3,gilt)
    elif name=="raven":
        poly([(4,8),(16,16),(28,8),(23,26),(10,26)],glass);guest(16,12,deep,stone)
        poly([(13,9),(19,9),(16,17)],deep)
    elif name=="duke":
        rect(8,17,16,10,teal);guest(16,16,teal,velvet);rect(10,3,12,7,deep);rect(6,8,20,3,ruby)
    elif name=="jester":
        rect(10,19,13,8,glass);guest(16,15,glass,ruby)
        for u in (5,26):line([(16,9),(u,5)],glass,4);oval(u-2,4,5,5,gilt)
    elif name=="mask":
        poly([(3,7),(16,13),(28,7),(25,20),(16,24),(7,20)],velvet)
        for u in (6,18):oval(u,13,8,6,gilt);oval(u+1,15,6,3,deep)
    elif name=="ribbon":
        poly([(4,5),(28,16),(25,4),(6,16)],ruby)
        line([(7,26),(16,11),(22,24)],velvet,4);oval(12,8,8,8,gilt)
    else:
        rect(4,7,24,17,gilt);rect(6,9,20,13,cream)
        line([(5,9),(16,17),(26,9)],wood);oval(13,13,7,7,ruby)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["ribbonvalse."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["gothic","dance","masquerade",name],
        theme=["gothic","dance"], file=f"portable/ribbonvalse/{name}.png",
        preview=f"portable/ribbonvalse/{name}.png", version="0.1.0", style="pixel-art",
        source="source/ribbonvalse.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




waltzing=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    sway(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'dancer.png').tobytes()
    unique.add(cell.tobytes())
    waltzing.paste(cell,(32*frame,0))
assert len(unique)==8
waltzing.save(out/"waltzing.png")
records["ribbonvalse.dancer"]["animations"]={"sway":dict(file="portable/ribbonvalse/waltzing.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"ribbonvalse.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Masquerade Ball Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"ribbonvalse-v0.1.0-contact-sheet.png")

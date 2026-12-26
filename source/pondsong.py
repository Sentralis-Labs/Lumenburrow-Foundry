"""Draw sixteen pondsong sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pondsong")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["frog","toad","treefrog","newt","salamander","axolotl","willow","reeds","shelter","lily","lamps","nest","spawn","tadpole","firefly","ripple"]):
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
    pine,lime,glow,coral,indigo,iris,blue="#155454","#99c944","#85f5d6","#e5606b","#292953","#8273b0","#338482"
    def froghead(c,d):
        oval(5,7,22,15,c)
        for u in (5,19):
            oval(u,5,8,9,c);oval(u+1,6,6,7,d);rect(u+3,7,2,5,indigo)
            oval(u-2,17,11,8,c)
        rect(8,15,16,2,pine)
        for u in (5,21):rect(u,24,6,2,c)
    def sing(f):
        r=(1,3,5,7,8,6,4,2)[f]
        froghead(lime,sun)
        oval(11-r//2,16,10+r,6+r,glow)
        rect(14,18,4,2,cream)
    def longtail(c,b):
        line([(15,16),(19,24),(26,24),(27,20)],c,4)
        for u in (6,19):
            rect(u,12,6,3,c)
            rect(u,19,6,3,c)
        oval(10,7,10,16,c)
        oval(7,4,16,9,c)
        for u in (10,18):rect(u,6,3,3,b)
    def bank():
        oval(3,19,26,10,indigo)
        oval(3,16,26,10,pine)
    if name=="frog":sing(0)
    elif name=="toad":
        froghead(iris,lime)
        for u in (10,15,20):rect(u,11,2,2,indigo)
        rect(11,17,10,5,blue)
    elif name=="treefrog":
        froghead(blue,coral)
        for u in (8,21):rect(u,17,3,6,glow)
    elif name=="newt":
        longtail(iris,glow)
        for v in (12,17):rect(14,v,3,3,sun)
    elif name=="salamander":
        longtail(indigo,sun)
        for u in (11,17):rect(u,12,2,9,sun)
    elif name=="axolotl":
        longtail(glow,indigo)
        for u in (4,22):
            for v in (4,7,10):rect(u,v,5,2,coral)
    elif name=="willow":
        bank()
        rect(14,10,4,14,indigo)
        oval(4,3,24,12,blue)
        for j in range(6):rect(4+j*4,10,3,7+3*(j%2),pine if j%2 else teal)
    elif name=="reeds":
        bank()
        for j in range(4):
            rect(8+5*j,9,2,13,lime)
            oval(7+5*j,4+3*(j%2),4,9,sun)
    elif name=="shelter":
        bank()
        for u in (6,21):rect(u,10,5,11,iris)
        oval(3,5,26,10,blue)
        for u in (6,15,21):rect(u,6,4,3,lime)
    elif name=="lily":
        oval(3,12,26,15,pine)
        for u in (6,12,18):oval(u,9-4*(u==12),8,11,coral)
        oval(13,13,7,7,sun)
    elif name=="lamps":
        bank()
        for u,v in ((11,5),(23,8)):
            rect(u,v,3,22-v,iris)
            rect(u-6,v,8,2,indigo)
            oval(u-7,v+2,6,8,glow)
    elif name=="nest":
        bank()
        for u,v in ((4,16),(8,11),(14,10),(20,11),(23,16),(17,21),(9,21)):oval(u,v,6,5,iris)
    elif name=="spawn":
        for u,v in ((5,9),(13,5),(18,12),(10,17)):
            oval(u,v,10,10,glow);oval(u+2,v+2,6,6,indigo)
    elif name=="tadpole":
        line([(6,22),(17,24),(22,18),(22,9)],indigo,4)
        oval(13,4,15,16,indigo);rect(21,8,4,4,glow)
    elif name=="firefly":
        for u in (4,16):oval(u,6,12,11,blue)
        oval(11,11,10,15,indigo);oval(11,16,10,11,sun)
    else:
        oval(4,9,24,15,blue)
        oval(7,11,18,10,glow)
        oval(11,13,10,6,pine)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["pondsong."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["fen","willow","frog",name],
        theme=["fen","willow"], file=f"portable/pondsong/{name}.png",
        preview=f"portable/pondsong/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pondsong.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




calling=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    sing(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'frog.png').tobytes()
    unique.add(cell.tobytes())
    calling.paste(cell,(32*frame,0))
assert len(unique)==8
calling.save(out/"calling.png")
records["pondsong.frog"]["animations"]={"sing":dict(file="portable/pondsong/calling.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"pondsong.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Moonlit Willow Fen Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pondsong-v0.1.0-contact-sheet.png")

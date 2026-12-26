"""Draw sixteen pinknest sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pinknest")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["flamingo","chick","nest","egg","feather","bill","track","wing","brine","shrimp","lavender","rush","glasswort","mud","ripple","sunset"]):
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
    coral,salmon,blush,maroon,shell,dune,mud,pond,reed,jet="#ec475d","#ff827c","#ffb9aa","#a42953","#fffadb","#ebb978","#995344","#247a90","#54b186","#1e2038"
    def stride(f):
        from math import sin,cos,pi
        a=f*pi/4
        x,y=round(4*cos(a)),round(2*sin(a))
        for s in (-1,1):
            u,v=12+s*x,26+min(0,s*y)
            line([(12,17),(11+s*x//2,21),(u,v),(u+4,v)],maroon if s==1 else coral,1)
        oval(5,12,14,8,salmon);oval(6,13,9,4,coral)
        line([(17,15),(20,12),(17,8),(20,6+y)],salmon,3)
        oval(18,5+y,6,5,blush);rect(21,6+y,2,2,jet)
        rect(24,8+y,3,2,dune);rect(26,9+y,2,3,jet)
    if name=="flamingo":stride(0)
    elif name=="chick":
        oval(5,12,18,11,mud);oval(6,11,16,10,shell);oval(13,6,11,10,dune)
        rect(19,9,2,2,jet);rect(22,12,5,3,jet)
        for u in (10,16):rect(u,22,3,4,maroon)
    elif name in ("nest","egg"):
        if name=="nest":
            poly([(4,26),(9,12),(23,12),(28,26)],mud)
            oval(8,9,16,8,dune);oval(11,5,10,10,shell);rect(7,21,8,2,dune)
        else:
            oval(7,4,18,24,mud);oval(8,5,16,21,shell)
            for u,v in ((11,16),(18,10),(16,21)):oval(u,v,3,3,dune)
    elif name=="feather":
        poly([(7,24),(10,11),(25,4),(22,18)],coral)
        line([(6,26),(21,9)],maroon)
        rect(14,18,7,2,blush)
    elif name=="bill":
        poly([(4,6),(18,7),(27,15),(19,26),(14,17),(4,16)],salmon)
        poly([(17,16),(27,15),(19,26)],jet)
    elif name=="track":
        for u,v in ((11,10),(21,21)):
            for dx in (-5,0,5):line([(u,v+5),(u+dx,v-4)],mud,3)
    elif name=="wing":
        for j,c in enumerate((jet,maroon,coral,salmon)):
            poly([(7,23),(11,12),(23-j*4,4+j),(26-j*4,14+j)],c)
    elif name=="brine":
        oval(3,9,26,16,mud);oval(5,9,22,13,coral);oval(8,11,12,7,blush)
    elif name=="shrimp":
        for j in range(6):oval(6+j*3,6+(j-2)**2,10-j,10-j,salmon if j%2 else coral)
        oval(8,11,5,5,jet);rect(18,19,8,5,maroon)
    elif name in ("lavender","rush","glasswort"):
        for j in range(3):
            u,v=8+j*7,11-j*2
            rect(u,v,2,26-v,reed)
            if name=="lavender":oval(u-3,v-4,8,8,maroon);rect(u,v-2,3,3,blush)
            elif name=="rush":rect(u-1,v-3,4,10,mud)
            else:
                for k in range(3):oval(u-3,v+5*k,8,6,reed if k%2 else pond)
    elif name=="mud":
        for u,v in ((5,16),(12,7),(15,18)):
            oval(u,v,12,9,mud);rect(u+3,v+1,6,2,dune)
    elif name=="ripple":
        for j in range(3):line([(4,9+j*6),(12,6+j*6),(20,10+j*6),(27,8+j*6)],pond,3)
    else:
        oval(7,5,18,18,coral);rect(4,17,24,4,pond);rect(6,23,19,2,maroon)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["pinknest."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["lagoon","flamingo","birds",name],
        theme=["lagoon","flamingo"], file=f"portable/pinknest/{name}.png",
        preview=f"portable/pinknest/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pinknest.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




wading=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    stride(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'flamingo.png').tobytes()
    unique.add(cell.tobytes())
    wading.paste(cell,(32*frame,0))
assert len(unique)==8
wading.save(out/"wading.png")
records["pinknest.flamingo"]["animations"]={"stride":dict(file="portable/pinknest/wading.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"pinknest.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Flamingo Lagoon Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pinknest-v0.1.0-contact-sheet.png")

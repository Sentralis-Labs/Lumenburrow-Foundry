"""Draw sixteen glintspin sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/glintspin")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["mirrorball","racer","glider","marshal","carver","sprinter","balancer","skate","pads","helmet","rail","gate","target","arrow","meter","speaker"]):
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
    midnight,inkblue,purple,lavender,ice,cyan,neon="#181032","#2e2552","#59419c","#b295e4","#b7fcff","#1dbaca","#ec4080"
    def spinball(f):
        rect(15,2,2,7,midnight)
        oval(4,5,24,24,inkblue)
        for j,w in enumerate([3,5,7,7,7,5,3]):
            for i in range(w):
                c=[cyan,ice,lavender,purple,neon,lavender,cyan,inkblue][(i+j+f)%8]
                rect(17-w*3//2+i*3-2,7+j*3,2,2,c)
        x=9+f*2
        y=[13,11,10,9,9,10,11,13][f]
        rect(x-2,y,5,1,cream)
        rect(x,y-2,1,5,cream)
    if name=="mirrorball": spinball(0)
    elif name in ("racer","glider","marshal","carver","sprinter","balancer"):
        k=["racer","glider","marshal","carver","sprinter","balancer"].index(name)
        x,y=[(14,8),(16,7),(15,8),(11,10),(16,13),(13,8)][k]
        hue=[neon,purple,cyan,red,inkblue,sun][k]
        skin=[wood,soil,cream,wood,soil,pink][k]
        for s in (-1,1):
            foot=[(6,21),(8,21),(7,19),(12,24),(7,22),(10,24)][k][s>0]
            z=25-(6 if (s<0 and k==0 or s>0 and k==5) else 0)
            line([(x+2*s,y+9),(foot,z)],midnight,3)
            rect(foot-3,z-2,7,4,cyan)
            for w in (-2,2): rect(foot+w,z+2,2,2,neon)
            ax,ay=[[(5,7),(24,14)],[(4,11),(27,11)],[(7,19),(23,5)],[(4,20),(21,8)],[(7,17),(25,17)],[(4,8),(25,6)]][k][s>0]
            line([(x+s*2,y+5),(ax,ay)],hue,3)
            oval(ax-1,ay-1,3,4,neon if k>=3 else cream)
        rect(x-4,y+3,9,8,hue)
        rect(x-4,y+8,9,2,ice)
        oval(x-5,y-4,11,10,skin)
        oval(x-5,y-5,11,5,hue)
        for dx in (-2,2): rect(x+dx,y+1,1,2,midnight)
        if k==0: rect(x-5,y,11,2,ice)
        if k==1:
            for dx in (-6,5): rect(x+dx,y,3,4,sun)
        if k==3: rect(x-1,y-7,3,4,neon)
        if k==5:
            for dx in (-6,3): oval(x+dx,y-6,4,5,purple)
    elif name=="skate":
        rect(6,4,12,17,neon)
        rect(5,15,21,7,purple)
        rect(6,6,12,3,ice)
        rect(5,20,22,3,midnight)
        for i in (11,14): rect(12,i,7,2,sun)
        for x in (6,19): oval(x,22,7,7,cyan)
    elif name=="pads":
        for x,y,c in ((4,4,purple),(16,9,neon)):
            rect(x,y,12,18,midnight)
            rect(x+1,y+2,10,3,lavender)
            oval(x+1,y+6,10,10,c)
            rect(x+4,y+8,4,3,ice)
    elif name=="helmet":
        oval(4,4,24,22,neon)
        rect(4,14,24,7,midnight)
        rect(6,15,20,3,cyan)
        for x in (9,14,19): rect(x,9,3,3,inkblue)
        rect(8,22,5,6,purple)
    elif name=="rail":
        rect(3,9,26,15,purple)
        for x in (5,23): rect(x,6,4,21,midnight)
        rect(3,10,26,3,neon)
        rect(3,16,26,2,cyan)
    elif name=="gate":
        for x in (4,22):
            rect(x,6,6,22,inkblue)
            rect(x+1,4,4,5,sun)
            for y in (12,17,22): rect(x+2,y,2,3,cyan)
        rect(10,25,12,2,neon)
    elif name=="target":
        for i,c in enumerate((inkblue,cyan,purple,neon,sun)): oval(3+2*i,3+2*i,26-i*4,26-i*4,c)
    elif name=="arrow":
        for j,c in ((5,cyan),(15,neon)): line([(6,j+9),(16,j),(26,j+9)],c,5)
    elif name=="meter":
        rect(3,5,26,22,midnight)
        for i,h in enumerate((3,5,2,4,6,3)):
            for j in range(h): rect(5+i*4,23-j*3,3,2,[cyan,ice,lavender,neon,red,sun][j])
    else:
        rect(6,4,20,24,inkblue)
        oval(11,5,10,8,cyan)
        oval(8,12,16,15,purple)
        oval(12,15,8,8,neon)
        oval(14,17,4,4,ice)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["glintspin."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["roller","disco","skating",name],
        theme=["roller","disco"], file=f"portable/glintspin/{name}.png",
        preview=f"portable/glintspin/{name}.png", version="0.1.0", style="pixel-art",
        source="source/glintspin.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




spin=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    spinball(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'mirrorball.png').tobytes()
    unique.add(cell.tobytes())
    spin.paste(cell,(32*frame,0))
assert len(unique)==8
spin.save(out/"spin.png")
records["glintspin.mirrorball"]["animations"]={"spinball":dict(file="portable/glintspin/spin.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"glintspin.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Roller Disco Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"glintspin-v0.1.0-contact-sheet.png")

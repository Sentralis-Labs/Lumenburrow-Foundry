"""Draw sixteen foamfall sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/foamfall")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
current=Image.new('RGBA',(256,512))
for index, name in enumerate(["falls","cascade","spray","ripple","plume","whirlpool","rain","stream","rapid","reeds","lily","drift","eddy","foam","spring","mist"]):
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
    def animate(f):
        from math import pi,sin,cos
        deep,sea,cyan,foam,rock,mist,leaf,sand="#234075","#137b9b","#39cdd3","#e2ffff","#463552","#92ceee","#449758","#dbab6a"
        a=f*pi/4
        u=round(2*sin(a))
        v=round(2*cos(a))
        def ring(x,y,r,c):
            draw.ellipse((x-r,y-r//2,x+r,y+r//2),outline=c,width=2)
        def wave(y,c):
            for x in range(4,28):
                rect(x,y+round(1.65*sin(x*pi/8+a)),1,3,c)
        def drops(n,y):
            for j in range(n):
                m=(f+j*3)%8
                x=5+(j*5+2)%21
                rect(x,y+round(.42*(m-4)**2),2,3,foam if j%2 else cyan)
        if name=="falls":
            rect(6,4,20,22,sea)
            for i in range(4):
                x=7+i*5
                rect(x,4,3,21,cyan)
                rect(x,4+(i*5+2*f)%16,2,6,foam)
            wave(24,foam)
        elif name=="cascade":
            for i in range(3):
                x,y=4+i*6,6+i*6
                rect(x,y,10,9,deep)
                rect(x,y,10,3,cyan)
                rect(x+7,y,4,8,sea)
                rect(x+8,y+(i+f)%8,2,3,foam)
        elif name=="spray":
            for j in range(7):
                t=(f+j*3)%8
                x=16+round((j-3)*(1+t*.43))
                y=6+round((t-4)**2*1.22)
                oval(x-1,y-1,3,4,cyan if j%2 else sea)
            wave(24,sea)
        elif name=="ripple":
            for j,c in enumerate((deep,cyan,sea)):
                ring(16,17,3+(f+j*4)%11,c)
            oval(14,15+u,4,3,foam)
        elif name=="plume":
            oval(4,19,24,9,sea)
            poly([(8,23),(15+v,5+u),(23,23)],cyan)
            line([(11,21),(15+v,7+u),(17,21)],foam)
            drops(3,10)
        elif name=="whirlpool":
            oval(3,6,26,21,deep)
            for j in range(3):
                t=a+j*pi*2/3
                line([(16+round((2+k)*cos(t+.14*k)),16+round((2+k)*sin(t+.14*k)*.72)) for k in range(11)],(foam,sea,cyan)[j])
        elif name=="rain":
            for j in range(6):
                x=5+4*j
                y=3+(f*3+j*11)%19
                line([(x,y),(x-2,y+5)],cyan if j%2 else deep)
            ring(15,24,4+f,sea)
        elif name=="stream":
            for j,c in enumerate((deep,sea,cyan,foam)):
                wave(9+j*4,c)
        elif name=="rapid":
            wave(12,sea)
            poly([(5,21),(9,10),(15,12),(19,21)],rock)
            poly([(16,20),(21,14),(25,21)],deep)
            wave(20,cyan)
            drops(4,9)
        elif name=="reeds":
            wave(22,sea)
            for x in (7,14,21):
                k=x+round(2*sin(a+x))
                line([(x,24),(k,8)],leaf)
                rect(k-1,5,3,7,wood)
            rect(5+f*2,24,5,2,cyan)
        elif name=="lily":
            ring(16,19,12,sea)
            oval(6+u,14+v,20,9,leaf)
            for s in (-1,1):
                poly([(16+u,17+v),(16+u+s*7,10+v),(16+u+s*5,18+v)],pink)
            oval(13+u,11+v,6,7,cream)
        elif name=="drift":
            wave(20,deep)
            line([(7+u,15+v),(24+u,17-v)],wood,5)
            line([(14+u,16),(19+u,10-v)],wood,3)
            wave(19,cyan)
        elif name=="eddy":
            ring(16,16,12,sea)
            oval(10,9,12,12,rock)
            x,y=round(16+11*cos(a)),round(16+6*sin(a))
            oval(x-2,y-2,5,5,sand)
        elif name=="foam":
            wave(21,sea)
            for i in range(6):
                t=(f+3*i)%8
                x=6+i*4
                y=20-round(8*sin(t*pi/8))
                r=1+t//3
                draw.ellipse((x-r,y-r,x+r,y+r),outline=cyan,width=2)
        elif name=="spring":
            for x in (5,14,22): oval(x-2,16,9,10,rock)
            ring(16,22,9,sea)
            for s in (-1,1):
                line([(16,21),(16+s*3,9+v),(16+s*7,7+u),(16+s*9,11)],cyan)
            rect(15,8+v,2,12,foam)
        else:
            for i in range(3):
                k=(i*3+f)%8
                x=7+6*i+round(2*sin(k*pi/4))
                y=20-2*k
                oval(x-3,y,9,7,mist)
                rect(x,y+1,5,2,foam)
            wave(24,sea)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["foamfall."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["water","river","effects",name],
        theme=["water","river"], file=f"portable/foamfall/{name}.png",
        preview=f"portable/foamfall/{name}.png", version="0.1.0", style="pixel-art",
        source="source/foamfall.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




    unique=set()
    for frame in range(8):
        cell=Image.new("RGBA",(32,32))
        draw=ImageDraw.Draw(cell)
        animate(frame)
        bounds=cell.getbbox()
        assert bounds and min(bounds[:2])>=1 and max(bounds[2:])<=31,(name,frame,bounds)
        if frame==0: assert cell.tobytes()==Image.open(out/(name+".png")).tobytes()
        unique.add(cell.tobytes())
        current.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["foamfall."+name]["animations"]={"current":dict(file="portable/foamfall/current.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
current.save(out/"current.png")
atlas.save(out/"atlas.png")
(out/"foamfall.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Waterfall and River Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"foamfall-v0.1.0-contact-sheet.png")

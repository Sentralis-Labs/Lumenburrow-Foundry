"""Draw sixteen batroost sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/batroost")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
flying=Image.new('RGBA',(256,512))
for index, name in enumerate(["fox","horseshoe","pipistrelle","longear","fruit","nectar","roost","dive","echo","colony","moth","cricket","glowworm","drip","guano","cavefish"]):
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
        from math import sin, cos, pi
        a=f*pi/4
        x,y=round(3*cos(a)),round(3*sin(a))
        def point(t,r,u=16,v=16):
            return (u+round(r*cos(t)),v+round(r*sin(t)))
        def disc(u,v,r,c):
            oval(u-r,v-r,2*r+1,2*r+1,c)
        def star(u,v,r,c,t=0,n=4):
            poly([point(t+j*pi/n,r if j%2==0 else max(1,r//2),u,v) for j in range(2*n)],c)
        plum,violet,fur,ear,pale,red,amber,reed,teal="#16132f","#744c9b","#ad7681","#f9ad94","#ffedb3","#f7315b","#f9994c","#62c788","#168d98"
        def eyes(u,v):
            for k in (-2,2):rect(u+k-1,v,2,2,pale)
        if index<4:
            for s in (-1,1):
                u=16+s*(10+x//2)
                v=9+index+y
                poly([(16,14),(u,v),(16+s*12,v+7),(16+s*8,v+5),(16+s*6,21+x),(16,17)],violet if index!=2 else fur)
                line([(16,15),(u,v),(16+s*12,v+6)],ear)
                if index==3:oval(14+s*4,4+x//2,4,11,ear)
                else:poly([(16+s*5,12),(16+s*5,6+y),(16,12)],plum)
            oval(11,10,11,13,plum)
            if index==0:disc(16,17,4,amber)
            if index==1:disc(16,17,3,ear);disc(16,18,2,plum)
            if index==2:rect(15,19,3,7,fur)
            eyes(16,12)
        elif index==4:
            for s in (-1,1):oval(13+s*7,8+y,6,12,plum)
            disc(16,11,6,fur);eyes(16,10)
            disc(16+x,20+y,5,red);rect(16+x,14+y,4,2,reed)
        elif index==5:
            for j in range(4):disc(*point(j*pi/2,4,20,21),3,red)
            disc(20,21,3,amber)
            oval(7+x,9+y,12,8,violet);eyes(13+x,11+y)
            line([(15+x,14+y),(20,19)],ear)
            poly([(5,5+y),(14,12),(7,16)],plum)
        elif index==6:
            rect(5,5,22,3,fur)
            poly([(15,7),(21+x,17),(14+x,23+y),(10+x,14)],violet)
            disc(15+x,20+y,5,plum);eyes(15+x,21+y)
        elif index==7:
            for s in (-1,1):
                poly([(16+x,18),(16+s*10,6+y),(16+s*8,18),(16+x,23)],violet)
            disc(16+x,21,5,plum);eyes(16+x,22)
        elif index==8:
            disc(9,16,6,fur);eyes(9,14)
            for j in range(3):
                u=16+(4*j+f)%10
                line([(u,8),(u+2,16),(u,24)],ear if j else red)
        elif index==9:
            for j in range(3):
                u,v=point(a+j*2*pi/3,7)
                line([(u-5,v-2),(u,v+2),(u+5,v-2)],fur if j==0 else violet,3)
                rect(u-1,v,3,4,plum)
        elif index==10:
            for s in (-1,1):
                disc(16+s*(6+x),12+y,4,pale);disc(16+s*5,19+y,4,amber)
            rect(15,9,3,15,plum)
        elif index==11:
            line([(6,23),(11+x,9+y),(15,18),(25,22)],reed,3)
            oval(8,14,17,7,teal);disc(22,14,4,reed);eyes(22,13)
        elif index==12:
            for j in range(6):
                disc(15+round(4*cos(a+j*.75)),6+3*j,3,teal)
            disc(15+round(4*cos(a+3.75)),22,5,teal);disc(15+round(4*cos(a+3.75))+x//2,22+y//2,2,pale)
        elif index==13:
            poly([(8,5),(24,5),(16,13)],violet)
            disc(16,13+f,3,teal)
            oval(6,24,20,4,teal)
        elif index==14:
            for u in (10,16,22):disc(u,22,5,fur)
            disc(14+x,17,4,plum);rect(15+x,6+f,3,3,ear)
        else:
            oval(7+x,10+y,17,12,teal);disc(19+x,15+y,2,red)
            poly([(6,11-y),(12+x,16+y),(6,21-y)],violet)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["batroost."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["bat","cave","wildlife",name],
        theme=["bat","cave"], file=f"portable/batroost/{name}.png",
        preview=f"portable/batroost/{name}.png", version="0.1.0", style="pixel-art",
        source="source/batroost.py", license="CC0-1.0", dependencies=[],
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
        flying.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["batroost."+name]["animations"]={"flying":dict(file="portable/batroost/flying.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
flying.save(out/"flying.png")
atlas.save(out/"atlas.png")
(out/"batroost.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",21)
pen.text((35,22),"Cavern Bat Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"batroost-v0.1.0-contact-sheet.png")

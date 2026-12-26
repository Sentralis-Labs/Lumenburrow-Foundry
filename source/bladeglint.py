"""Draw sixteen bladeglint sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/bladeglint")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
gliding=Image.new('RGBA',(256,512))
for index, name in enumerate(["spiral","twirl","arc","spray","sparkle","trail","leap","frost","glide","edge","lights","spin","snow","scratch","lutz","finale"]):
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
        frost,teal,blue,plum,rose,gilt,white="#b7ffff","#33c6cc","#2b68b2","#75459a","#ef487b","#ffb84d","#fff8dc"
        def streak(u,v,c):
            line([(u-6,v),(u+4,v),(u+6,v-2)],c,2)
        if index==0:
            for j in range(20):disc(*point(a+j*.53,j*.57),2,teal if j<10 else blue)
            star(*point(a+10,10),3,white)
        elif index==1:
            for k in range(3):
                u,v=point(a+2*pi*k/3,8)
                line([(16,16),(u,v)],plum,3)
                star(u,v,4,rose if k==1 else frost)
        elif index==2:
            line([point(a+j*.25,11) for j in range(15)],frost,3)
            star(*point(a,10),3,rose)
        elif index==3:
            streak(11+x,23,teal)
            for j in range(6):
                v=(f+j*3)%8
                rect(6+j*3,6+v*2,2,4,blue if j%2 else frost)
        elif index==4:
            for j in range(3):
                u,v=point(a+j*2.094,7)
                star(u,v,5,(rose,blue,teal)[j],a)
        elif index==5:
            for u in range(5,27):
                v=14+round(5*sin(a+.3*u))
                rect(u,v,1,2,blue);rect(u,v+4,1,2,teal)
        elif index==6:
            line([(6,22),(14+x,8+y),(26,20)],blue,2)
            star(14+x,9+y,5,rose,a)
            streak(20,23,plum)
        elif index==7:
            for j in range(6):
                t=j*pi/3+a
                line([(16,16),point(t,11)],blue,2)
                for s in (-1,1):line([point(t,6),point(t+.3*s,9)],teal)
            disc(*point(a,10),3,plum)
        elif index==8:
            for j in range(3):streak(14+round(4*cos(a+2*j)),9+6*j,(teal,rose,frost)[j])
        elif index==9:
            line([(6,11+y),(13+x,18),(26,14-y)],teal,4)
            star(13+x,18+y,5,white)
        elif index==10:
            for j in range(3):
                u=8+8*j
                poly([(u,6),(u-4+x//2,25),(u+4+x//2,25)],(rose,plum,blue)[j])
                disc(u,7+y,3,gilt)
        elif index==11:
            for j in range(3):
                u,v=16+(x,y,-x)[j],10+j*6
                oval(u-9,v-3,18,7,blue);oval(u-7,v-2,14,4,frost)
            star(16+x,15+y,6,rose)
        elif index==12:
            for j in range(6):star(6+j*4,6+(f*2+3*j)%19,3,blue if j%2 else teal)
        elif index==13:
            for j in range(3):
                line([(6,20+j*3),(13+x,9+j*3),(22+x,6+y+j*3)],blue if j else rose)
        elif index==14:
            for j in range(5):disc(*point(a+.37*j,9),1+j%4,teal if j!=3 else plum)
            streak(12+x,24,blue)
        else:
            for j in range(3):
                u,v=point(a+j*2*pi/3,9)
                line([(16,16),(u,v)],teal,2)
                star(u,v,4,rose if j==0 else blue,a)
            poly([(16,8),(21,16),(16,24),(11,16)],plum)
            star(16,16,5,frost)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["bladeglint."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["ice","rink","skating",name],
        theme=["ice","rink"], file=f"portable/bladeglint/{name}.png",
        preview=f"portable/bladeglint/{name}.png", version="0.1.0", style="pixel-art",
        source="source/bladeglint.py", license="CC0-1.0", dependencies=[],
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
        gliding.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["bladeglint."+name]["animations"]={"gliding":dict(file="portable/bladeglint/gliding.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
gliding.save(out/"gliding.png")
atlas.save(out/"atlas.png")
(out/"bladeglint.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",21)
pen.text((35,22),"Ice Skating Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"bladeglint-v0.1.0-contact-sheet.png")

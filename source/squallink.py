"""Draw sixteen squallink sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/squallink")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
forecast=Image.new('RGBA',(256,512))
for index, name in enumerate(["rain","hail","sleet","blizzard","thunder","gust","fog","sun","eclipse","frost","heat","flood","cyclone","avalanche","rainbow","warning"]):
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
        from math import sin,cos,pi
        a=f*pi/4
        x,y=round(3*cos(a)),round(3*sin(a))
        k,p,r="#16141e","#fff2cb","#bc3036"
        def cloud():
            oval(5,8,22,7,k);oval(9,4,11,10,k);oval(17,6,8,7,k)
            for u in (9,12,15):line([(u,12),(u+2,9)],p,1)
        def disc(u,v,d,c):
            oval(u-d,v-d,2*d+1,2*d+1,c)
        def pt(t,d):
            return (16+round(d*cos(t)),16+round(d*sin(t)))
        if index<4:
            cloud()
            for j in range(4):
                u,v=8+5*j,16+(f+3*j)%8
                if index==0:line([(u,v),(u-2,v+4)],k if j!=2 else r)
                if index==1:disc(u,v+1,2,r if j==1 else k)
                if index==2:
                    line([(u+2,v),(u,v+3)],k)
                    rect(u-2,v+4,2,2,r)
                if index==3:
                    u+=x//2
                    line([(u-2,v+2),(u+2,v+2)],k)
                    line([(u,v),(u,v+4)],r)
        elif index==4:
            cloud()
            poly([(14,13),(22,13),(17+x,18),(22,18),(12+x,28),(15,21),(10,21)],r)
            rect(10,7+y//2,6,2,p)
        elif index==5:
            for j in range(3):
                u,v=20+(x,y,-x)[j],7+7*j
                line([(4,v+2),(u,v+2),(u+3,v),(u+1,v-3),(u-2,v-2)],k if j!=1 else r)
        elif index==6:
            poly([(5,20),(13,5),(18,13),(22,8),(27,20)],k)
            for j in range(3):rect(7+(x,y,-x)[j],15+4*j,18,2,p if j<2 else r)
        elif index==7:
            for j in range(9):
                t=a+j*2*pi/9
                line([pt(t,8),pt(t,12)],r if j==0 else k)
            disc(16,16,6,r)
        elif index==8:
            disc(16,16,11,r);disc(16+x,16+y,8,k)
            disc(*pt(a+pi,9),1,p)
        elif index==9:
            for j in range(6):
                t=a+j*pi/3
                line([(16,16),pt(t,11)],k)
                disc(*pt(t,9),2,r if j==0 else k)
            disc(16,16,2,p)
        elif index==10:
            for j in range(3):
                u=8+8*j
                line([(u,26),(u+x,19),(u+y,12),(u,5)],r if j==1 else k,3)
        elif index==11:
            poly([(9,18),(9,10),(16,4),(23,10),(23,18)],k)
            rect(14,12,4,6,p)
            for j in range(3):
                line([(4,18+j*4),(11+x,16+j*4),(20+y,19+j*4),(27,17+j*4)],r if j==0 else k)
        elif index==12:
            for j in range(2):
                line([pt(a+j*pi+u*.23,3+u*.55) for u in range(17)],r if j else k,3)
        elif index==13:
            poly([(4,26),(12,4),(27,26)],k)
            for j in range(4):
                v=(f+2*j)%8
                disc(12+v*2,10+v*2,2,p if j else r)
        elif index==14:
            for j in range(3):
                rad=12-j*4
                line([(16+round(rad*cos(u*pi/20)),21-round(rad*sin(u*pi/20))) for u in range(21)],r if j==1 else k)
            disc(16+x,20+y,2,r)
        else:
            poly([(4,26),(16,5),(28,26)],k)
            rect(15,13,3,7,p);rect(15,21,3,3,r)
            disc(8+x,8+y,2,r)
        edge=[(u,v) for u in range(2,30) for v in range(2,30) if not cell.getpixel((u,v))[3] and any(cell.getpixel((u+i,v+j))[3] for i,j in ((1,0),(-1,0),(0,1),(0,-1)))]
        for u,v in edge:rect(u,v,1,1,p)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["squallink."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["ink","weather","alpine",name],
        theme=["ink","weather"], file=f"portable/squallink/{name}.png",
        preview=f"portable/squallink/{name}.png", version="0.1.0", style="pixel-art",
        source="source/squallink.py", license="CC0-1.0", dependencies=[],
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
        forecast.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["squallink."+name]["animations"]={"forecast":dict(file="portable/squallink/forecast.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
forecast.save(out/"forecast.png")
atlas.save(out/"atlas.png")
(out/"squallink.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",21)
pen.text((35,22),"Ink Mountain Storm Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"squallink-v0.1.0-contact-sheet.png")

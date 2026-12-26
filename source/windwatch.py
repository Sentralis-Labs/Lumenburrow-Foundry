"""Draw sixteen windwatch sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/windwatch")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
operating=Image.new('RGBA',(256,512))
for index, name in enumerate(["turbine","gust","swell","generator","beacon","battery","cable","warning","wrench","crane","anchor","lightning","meter","breaker","radar","buoy"]):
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
        dusk,ice,sea,mint,heat,flash,stop="#223652","#f4fbff","#2986b0","#54e5c6","#ff862f","#ffe66d","#e3393c"
        def waves(v):
            for u in range(4,28):
                h=v+round(2*sin(a+u*.48))
                rect(u,h,1,4,sea);rect(u,h,1,1,mint)
        if index==0:
            rect(14,13,4,14,ice);rect(12,23,8,5,heat)
            for k in range(3):
                t=a+k*2*pi/3
                poly([(16,13),point(t,10,16,13),point(t+.45,6,16,13)],ice)
            disc(16,13,3,sea)
        elif index==1:
            for j in range(3):
                u,v=16+(x,y,-x)[j],8+j*7
                line([(5,v),(u,v),(u+4,v-3),(u+6,v)],ice if j==0 else mint)
        elif index==2:
            for v in (9,15,21):waves(v)
        elif index==3:
            rect(5,7,22,18,dusk)
            for k in range(4):rect(8+k*4,10,2,12,sea)
            star(16,16,8,heat,a,5);disc(16,16,3,flash)
        elif index==4:
            poly([(8,26),(12,12),(20,12),(24,26)],ice)
            rect(11,17,11,4,stop)
            line([(16,12),point(a,9,16,12)],flash,4)
            disc(16,12,4,heat)
        elif index==5:
            rect(4,9,22,14,dusk);rect(26,13,3,6,ice)
            rect(6,11,18,10,sea);rect(6,11,2+f*2,10,mint)
        elif index==6:
            for u in range(4,28):
                v=13+round(5*sin(u*.34))
                rect(u,v,1,6,dusk);rect(u,v+1,1,2,heat)
                if (u-f*2)%16<4:rect(u,v+1,1,3,flash)
        elif index==7:
            poly([(16,4),(28,26),(4,26)],heat)
            rect(14,10+y,4,8,dusk);disc(16+x,22,2,dusk)
        elif index==8:
            line([(8+x,24+y),(20+x,12+y)],ice,5)
            disc(20+x,11+y,6,ice);rect(20+x,6+y,6,6,sea)
            disc(8+x,24+y,2,dusk)
        elif index==9:
            rect(7,7,4,20,heat);rect(5,6,21,4,flash)
            line([(22,9),(22,18+y),(19+x,20+y),(17+x,18+y)],ice)
            rect(4,25,11,3,dusk)
        elif index==10:
            line([(16,9),(16,23),(8+x,18+y)],ice,3)
            line([(16,23),(24+x,18-y)],ice,3);rect(10,12,13,3,ice)
            disc(16,8,4,heat);disc(16,8,2,dusk)
        elif index==11:
            oval(5,6,22,9,sea);disc(14,9,6,ice)
            poly([(14+x,11),(9+x,19+y),(16,19),(13,27),(24,15+y),(18,15),(21,11)],flash)
        elif index==12:
            disc(16,16,12,dusk);disc(16,16,10,ice)
            line([(16,16),point(pi+f*pi/7,9)],stop,3)
            disc(16,16,3,heat);rect(11,21,10,3,sea)
        elif index==13:
            rect(7,4,18,24,ice);rect(10,6,12,20,dusk)
            rect(11,7+f*2,10,5,mint if f<4 else heat)
        elif index==14:
            disc(16,16,12,sea);disc(16,16,10,dusk)
            for r in (4,8):disc(*point(.72*r,r),1,mint)
            poly([(16,16),point(a,10),point(a-.7,10)],mint)
        else:
            rect(14+x,8+y,3,12,dusk);disc(15+x,8+y,3,heat)
            oval(7+x,14+y,17,10,stop);rect(9+x,16+y,13,3,ice);waves(21)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["windwatch."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["wind","offshore","utility",name],
        theme=["wind","offshore"], file=f"portable/windwatch/{name}.png",
        preview=f"portable/windwatch/{name}.png", version="0.1.0", style="pixel-art",
        source="source/windwatch.py", license="CC0-1.0", dependencies=[],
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
        operating.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["windwatch."+name]["animations"]={"operating":dict(file="portable/windwatch/operating.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
operating.save(out/"operating.png")
atlas.save(out/"atlas.png")
(out/"windwatch.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Wind Farm Operations Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"windwatch-v0.1.0-contact-sheet.png")

"""Draw sixteen veillight sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/veillight")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
haunting=Image.new('RGBA',(256,512))
for index, name in enumerate(["candles","curtain","reflection","mist","ward","portrait","eclipse","vial","latch","chalice","seance","organ","gem","shutter","portal","phantom"]):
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
        ash,smoke,ruby,red,trim,moon,pale,ghost,night="#544168","#9479ab","#b12b53","#f74568","#e5a34c","#99ddc6","#fff3c6","#35b6ad","#261933"
        def panel():
            rect(6,4,20,24,trim);rect(8,6,16,20,night)
        if index==0:
            for j,u in enumerate((8,16,24)):
                v=10+j%2*3
                rect(u-2,v+2,5,12,trim)
                poly([(u-3,v+2),(u+(x,y,-x)[j],v-6),(u+3,v+2)],red)
                disc(u,v,2,pale)
        elif index==1:
            panel()
            for s in (-1,1):
                poly([(16+s*10,5),(16+s*(5+x),6),(16+s*(8+y),18),(16+s*4,26),(16+s*11,26)],ruby)
        elif index==2:
            disc(16,15,12,ash);disc(16,15,10,night)
            line([(10+x,18+y),(18+x,10+y)],moon,3)
            line([(14+x,20+y),(19+x,15+y)],ghost)
        elif index==3:
            for v in (9,15,21):
                for u in range(5,27):
                    h=v+round(3*sin(a+u*.38+v))
                    rect(u,h,1,3,ash);rect(u,h,1,1,smoke)
        elif index==4:
            disc(16,16,12,night)
            star(16,16,11,ruby,a,5);star(16,16,8,trim,-a,5)
        elif index==5:
            panel();oval(10,9,12,11,smoke)
            for u in (13,18):disc(u+x//2,14+y//2,1,red)
            poly([(9,24),(16,19),(23,24)],ruby)
        elif index==6:
            disc(16,16,11,red);disc(16+x,16+y,9,night)
            disc(*point(a+pi,10),2,trim)
        elif index==7:
            rect(13,6,7,11,ash);disc(16,19,9,ruby)
            rect(11,4,11,4,trim);disc(16+x,18+y,3,red)
        elif index==8:
            panel();disc(16,16,7,trim)
            line([(16,16),point(a,10)],ruby,4);disc(16,16,3,ash)
        elif index==9:
            rect(14,15,4,11,trim);rect(8,24,16,3,ash)
            oval(6,11,20,8,trim);oval(7,10,18,6,ruby)
            disc(15+x,8+y,3,red)
        elif index==10:
            oval(4,19,24,8,ash);disc(16+x,13+y,8,ghost)
            star(16+x,13+y,6,pale,a,5)
        elif index==11:
            for j in range(5):
                v=9+round(4*sin(a+j))
                rect(5+5*j,v,3,25-v,ash)
                rect(5+5*j,v,3,3,trim)
            rect(5,21,23,5,ruby)
        elif index==12:
            poly([(16,4),(25,16),(16,27),(7,16)],ruby)
            star(16+x,13+y,6,trim,a)
        elif index==13:
            panel()
            for j in range(4):
                rect(8,7+5*j,16,4,ruby)
                rect(8,7+5*j,16,1+(j+f)%3,ash)
            disc(16+x,17+y,3,trim)
        elif index==14:
            oval(6,4,20,24,night)
            for j in range(10):disc(*point(a*.5+.6*j,9),2,ghost if j%3 else moon)
            disc(16+x,16+y,3,moon)
        else:
            oval(8+x,7+y,16,17,ghost)
            for u in (10,15,20):disc(u+x,21+y,3,ghost)
            for u in (12,19):disc(u+x,14+y,2,night)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["veillight."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["vampire","gothic","magic",name],
        theme=["vampire","gothic"], file=f"portable/veillight/{name}.png",
        preview=f"portable/veillight/{name}.png", version="0.1.0", style="pixel-art",
        source="source/veillight.py", license="CC0-1.0", dependencies=[],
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
        haunting.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["veillight."+name]["animations"]={"haunting":dict(file="portable/veillight/haunting.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
haunting.save(out/"haunting.png")
atlas.save(out/"atlas.png")
(out/"veillight.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",21)
pen.text((35,22),"Vampire Manor Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"veillight-v0.1.0-contact-sheet.png")

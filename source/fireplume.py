"""Draw sixteen fireplume sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/fireplume")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
rising=Image.new('RGBA',(256,512))
for index, name in enumerate(["egg","crack","hatch","feather","wing","tail","halo","flare","claw","shield","comet","spiral","nova","ashes","ember","rebirth"]):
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
        soot,redhot,fire,ray,white,rose="#542445","#cc3045","#ff722f","#ffce44","#fffbb3","#ed4d78"
        def burn(u,v,r):
            disc(u,v,r,redhot);disc(u,v,r-1,fire);disc(u,v+1,r-2,ray)
        if index<=2:
            if index<2:
                oval(7+x,6+y,18,20,redhot);oval(9+x,7+y,14,17,fire)
                if index==1:line([(12+x,7+y),(16,13),(13+x,16),(20,20+y),(18,25+y)],white)
                else:star(16+x,16+y,6,ray,a,5)
            else:
                burn(16+x,11+y,6);disc(18+x,11+y,2,soot)
                poly([(20+x,13+y),(26+x,15+y),(20+x,16+y)],ray)
                poly([(6,15),(12,21),(15,16),(19,20),(26,16),(22,26),(10,26)],rose)
        elif index==3:
            poly([(7,25),(11+x,12+y),(24+x,5+y),(23,15),(18,20)],fire)
            line([(6,26),(22+x,8+y)],ray)
            for j in range(3):rect(14+3*j,20-3*j,5,2,redhot)
        elif index==4:
            for j in range(5):poly([(6,21),(24+x-j,6+y+j*4),(15,22)],(redhot,fire,ray,fire,rose)[j])
            burn(9,21,5)
        elif index==5:
            for j in range(3):
                for v in range(6,26):
                    u=10+j*6+round(4*sin(v*.31+a+j))
                    rect(u,v,1+v//7,1,(rose,fire,ray)[j])
        elif index==6:
            oval(4,10+y,24,11,ray);oval(7,12+y,18,7,redhot)
            star(16+x,15+y,6,white,a)
        elif index==7:
            star(16,16,12,fire,a,7);star(16,16,8,ray,-a,5);disc(16,16,4,white)
        elif index==8:
            for j in range(3):
                u=7+j*6
                poly([(u,26),(u+3+x,9+y),(u+8+x,6+y)],redhot)
                line([(u,24),(u+4+x,11+y)],ray)
        elif index==9:
            poly([(5,8),(16,4),(27,8),(24,21),(16,28),(8,21)],redhot)
            star(16,15,9,fire,a,5);burn(16+x,14+y,4)
        elif index==10:
            for j in range(10):
                disc(*point(a+.25*j,9),1+j//3,redhot if j<5 else fire)
            disc(*point(a+2.25,9),3,white)
        elif index==11:
            for j in range(28):disc(*point(a+j*.35,1+j*.38),2,ray if j<14 else rose)
        elif index==12:
            for j in range(7):star(*point(a+j*2*pi/7,10),3,ray)
            burn(16,16,5)
        elif index==13:
            for j in range(14):
                rect(5+j*7%21,5+(j*3+f*2)%18,3,3,rose if j%3==1 else soot)
            oval(6,23,20,4,redhot)
        elif index==14:
            poly([(6,19),(12+x,11),(15+x,5+y),(23,14+y),(26,21),(18,26)],redhot)
            burn(16,19,7);star(15+x,14+y,4,white)
        else:
            for s in (-1,1):
                poly([(16,16),(16+s*12,8+y),(16+s*10,17+x),(16,22)],fire)
                line([(16,18),(16+s*9,14+y)],ray)
            star(16,18,10,rose,a,5);burn(16,13,5)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["fireplume."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["phoenix","fire","magic",name],
        theme=["phoenix","fire"], file=f"portable/fireplume/{name}.png",
        preview=f"portable/fireplume/{name}.png", version="0.1.0", style="pixel-art",
        source="source/fireplume.py", license="CC0-1.0", dependencies=[],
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
        rising.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["fireplume."+name]["animations"]={"rising":dict(file="portable/fireplume/rising.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
rising.save(out/"rising.png")
atlas.save(out/"atlas.png")
(out/"fireplume.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",21)
pen.text((35,22),"Phoenix Rebirth Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"fireplume-v0.1.0-contact-sheet.png")

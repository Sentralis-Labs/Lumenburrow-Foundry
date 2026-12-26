"""Draw sixteen apiarydance sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/apiarydance")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
garden=Image.new('RGBA',(256,512))
for index, name in enumerate(["forage","hive","wreath","spinner","press","drip","wax","smoker","bloom","pollen","ladybug","sprout","sprinkler","windmill","snails","moth"]):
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
        deep,sky,ice,sea,foam,buoy,fir="#442337","#e99d38","#f8f1c1","#256551","#ffe093","#e05446","#8c4232"
        z=[0,1,3,5,7,6,4,2][f]
        def bee(u,v):
            oval(u-3,v-4-f%2,6,5,ice)
            oval(u-4,v-2,9,6,sun)
            rect(u-2,v-2,2,6,deep)
            rect(u+2,v,2,2,fir)
        def flower(u,v,r):
            for j in range(5):
                b=j*pi*.4
                oval(u-2+round(r*cos(b)),v-2+round(r*sin(b)),5,5,pink if j%2 else buoy)
            oval(u-2,v-2,5,5,sun)
        if index==0:
            rect(14,17,3,12,sea)
            flower(15,20,4)
            bee(16+2*x,10+y)
        elif index==1:
            for j in range(4):
                rect(10-2*j,8+j*5,12+4*j,5,sun if j%2 else sky)
            oval(13,20,6,9,deep)
            bee(8+z,8+y)
        elif index==2:
            draw.ellipse((6,6,26,26),outline=sea,width=2)
            for j in range(7):
                b=j*2*pi/7
                oval(13+round(10*cos(b)),13+round(10*sin(b)),6,6,sea if j%2 else sage)
            bee(16+x*3,16+y*3)
        elif index==3:
            oval(3,3,26,26,fir)
            oval(5,5,22,22,foam)
            for j in range(3):
                b=a+2*pi*j/3
                line([(16,16),(16+round(9*cos(b)),16+round(9*sin(b)))],sky if j else deep,4)
            oval(13,13,6,6,buoy)
        elif index==4:
            for u in (5,24):rect(u,6,3,21,fir)
            rect(4,4,24,3,soil)
            rect(9,18,14,9,wood)
            rect(14,7,4,3+z,deep)
            rect(8,10+z,16,4,sky)
        elif index==5:
            rect(4,5,24,5,wood)
            rect(7,8,18,4,sun)
            if f<7:oval(13,10+f*2,6,7,sun)
            else:oval(10,22,12,4,sun)
            oval(6-f//3,24,20+2*(f//3),5,sky)
        elif index==6:
            rect(11,14,10,13,foam)
            rect(15,10,2,6,deep)
            oval(11+x//2,5+y,9,9,buoy)
            oval(13,9+y//2,5,5,sun)
            rect(7,26,18,3,wood)
        elif index==7:
            rect(7,17,14,11,sea)
            poly([(7,17),(9,12),(23,13),(20,17)],fir)
            rect(20,19,6,7,wood)
            for j in range(3):
                t=(j*3+f)%8
                oval(18+round(3*sin(t)),12-t,4+t//3,4+t//3,"#77959a" if j else sage)
        elif index==8:
            line([(16,28),(16+x,14)],sea,3)
            line([(10,20),(16+x,16)],sea)
            oval(5,18,11,6,sage)
            flower(16+x,11+y,5)
        elif index==9:
            flower(16,17,5)
            for j in range(6):
                t=a+j*pi/3
                oval(15+round(11*cos(t)),15+round(11*sin(t)),3,3,sun if j else sky)
        elif index==10:
            oval(3,6,26,21,sea)
            line([(6,25),(25,9)],sage)
            oval(11+x,9+y,8,7,deep)
            oval(9+x,12+y,13,12,buoy)
            for u in (12,17):rect(u+x,16+y,2,3,deep)
        elif index==11:
            oval(5,22,22,6,soil)
            line([(16,25),(16+x,11+y)],sea,3)
            oval(6+x,8+y,10,7,sage)
            oval(16+x,6+y,9,10,sea)
        elif index==12:
            rect(13,14,6,13,sea)
            rect(8,23,16,4,wood)
            rect(10,13,12,4,sky)
            for s in (-1,1):
                for j in range(4):
                    t=(f+2*j)%8
                    rect(15+s*(3+t),12-t*(7-t)//2,2,3,"#57a7cf" if j else teal)
        elif index==13:
            rect(14,11,4,18,wood)
            for j in range(4):
                b=a+j*pi/2
                line([(15,14),(15+round(10*cos(b)),14+round(10*sin(b)))],[buoy,sky,sea,sage][j],5)
            oval(12,11,7,7,foam)
        elif index==14:
            oval(4,20,24,6,sage)
            for u in (21,25):
                line([(23,21),(u+x//2,13+y)],sea)
                oval(u+x//2-1,11+y,3,3,deep)
            oval(5+x,8,15,15,wood)
            oval(8+x,11,9,9,sun)
            oval(11+x,14,4,4,soil)
        else:
            for s in (-1,1):
                w=11-z
                u=16-w if s==-1 else 16
                oval(u,6+y,w,13,sky)
                oval(u,17+y,w,7,buoy)
                oval(u+w//2-1,10+y,3,4,foam)
            rect(14,9+y,4,13,deep)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["apiarydance."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["honey","garden","bees",name],
        theme=["honey","garden"], file=f"portable/apiarydance/{name}.png",
        preview=f"portable/apiarydance/{name}.png", version="0.1.0", style="pixel-art",
        source="source/apiarydance.py", license="CC0-1.0", dependencies=[],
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
        garden.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["apiarydance."+name]["animations"]={"garden":dict(file="portable/apiarydance/garden.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
garden.save(out/"garden.png")
atlas.save(out/"atlas.png")
(out/"apiarydance.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Beekeeper Garden Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"apiarydance-v0.1.0-contact-sheet.png")

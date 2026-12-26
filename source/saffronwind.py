"""Draw sixteen saffronwind sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/saffronwind")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
picking=Image.new('RGBA',(256,512))
for index, name in enumerate(["plant","sprout","bud","opening","bee","breeze","water","sluice","scissors","plucking","sorting","tweezers","drying","grind","weigh","packing"]):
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
        from math import pi,cos,sin
        a=f*pi/4
        x,y=round(3*cos(a)),round(3*sin(a))
        violet,rose,wine,stem,silk,soil,water="#8c4ec4","#dc99f0","#97233b","#267254","#ffc179","#914434","#329399"
        def field():
            rect(4,23,24,5,soil)
            rect(5,23,22,2,wood)
        def bloom(u,h):
            line([(16,24),(u,h)],stem,3)
            poly([(u,h+3),(u-7,h-3),(u-6,h-7),(u,h-3),(u+6,h-7),(u+7,h-3)],violet)
            oval(u-3,h-6,7,9,rose);rect(u,h-5,2,6,red)
        def bench():
            rect(3,21,26,4,soil)
            for u in (5,24):rect(u,24,3,4,wood)
        if index==0:
            field()
            oval(11,5+2*f,10,10,silk)
            line([(14,9+2*f),(16,5+2*f),(19,9+2*f)],wood,1)
        elif index==1:
            field()
            h=11+y
            line([(16,24),(16+x,h)],stem,3)
            for s in (-1,1):poly([(16+x,h+5),(16+x+9*s,h-4),(16+x+s*2,h)],sage)
        elif index==2:
            field()
            line([(16,24),(16+x,13+y)],stem,3)
            oval(11+x,6+y,10,13,violet)
            line([(16+x,8+y),(16+x,14+y)],rose,2)
        elif index==3:
            field()
            bloom(16,14)
            for j in (-1,1):
                oval(12+j*(5+x),8+y,8,8,rose)
                rect(15+j*3,9+y,2,5,sun)
        elif index==4:
            field()
            bloom(11,16)
            oval(18+x,7+y,8,6,sun);rect(21+x,7+y,2,6,soil)
            oval(18+x,5+y,5,4,silk)
        elif index==5:
            field()
            for j in range(4):
                u=6+j*6
                line([(u,24),(u+round(3*cos(a+j)),9+j%2*5)],stem)
                oval(u-2+round(3*cos(a+j)),4+j%2*5,5,9,violet)
        elif index==6:
            for u in (4,21):rect(u,4,7,24,soil)
            rect(11,4,10,24,water)
            for j in range(4):rect(12+2*j,5+(f*2+j*5)%16,2,5,cream)
        elif index==7:
            rect(8,5,16,23,water)
            rect(5,13+y,22,6,soil);rect(15,6+y,3,8,wood);rect(10+x,5+y,11,3,silk)
            rect(9,23,14,2,cream)
        elif index==8:
            for j in (-1,1):
                u=16+j*(6+x)
                line([(u,23),(16,15),(16-j*(6+x),5+y)],"#6ab8ac")
                draw.ellipse((u-4,19,u+4,27),outline=wine,width=2)
            oval(14,13,5,5,sun)
        elif index==9:
            bloom(12,14)
            for j in range(3):rect(17+j*3+x,6+j*2+y,2,6,red)
            oval(13,18,16,10,wood)
        elif index==10:
            bench()
            for j in range(6):
                t=(f+j*3)%8
                oval(4+j*4,4+2*t,5,6,rose if j%2 else violet)
        elif index==11:
            bench()
            for j in (-1,1):line([(13+x,6),(16+x+j*3,15+y)],teal)
            rect(15+x,14+y,3,6,red)
        elif index==12:
            rect(6,4,20,24,soil)
            for j in range(4):
                u=8+round(3*cos(a+j))
                rect(u,6+5*j,16,4,wine);rect(u+5,7+5*j,6,2,silk)
        elif index==13:
            bench()
            oval(6,4,19,18,teal)
            line([(16,13),(16+2*x,13+2*y)],silk,3)
            rect(7,18,18,3,red)
        elif index==14:
            bench()
            rect(13,9,6,13,teal)
            oval(6,7+y,20,8,wood)
            for j in range(4):rect(9+j*4,6+y,2,4,red)
            rect(15+x,15,2,4,sun)
        else:
            bench()
            rect(6,7,20,14,silk);rect(6,12+y,20,3,wine)
            rect(15+x,7,3,14,stem)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["saffronwind."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["farm","saffron","harvest",name],
        theme=["farm","saffron"], file=f"portable/saffronwind/{name}.png",
        preview=f"portable/saffronwind/{name}.png", version="0.1.0", style="pixel-art",
        source="source/saffronwind.py", license="CC0-1.0", dependencies=[],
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
        picking.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["saffronwind."+name]["animations"]={"picking":dict(file="portable/saffronwind/picking.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
picking.save(out/"picking.png")
atlas.save(out/"atlas.png")
(out/"saffronwind.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Saffron Harvest Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"saffronwind-v0.1.0-contact-sheet.png")

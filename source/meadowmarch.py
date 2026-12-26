"""Draw sixteen meadowmarch sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/meadowmarch")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
flocking=Image.new('RGBA',(256,512))
for index, name in enumerate(["hatching","waddle","run","peck","preen","sip","swim","splash","dive","stretch","takeoff","flight","glide","formation","nest","sleep"]):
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
        a=f*pi/4
        x,y=round(3*cos(a)),round(3*sin(a))
        down,coat,foot,water,wake,hay,feather="#ffe589","#fffaf0","#fb7a31","#357e8a","#62d2ce","#cf8841","#c8b2a9"
        def face(u,v,c):
            oval(u-4,v-4,9,9,c)
            rect(u+1,v-2,2,2,ink)
            rect(u+4,v,4,3,foot)
        def body(u,v,c=coat):
            poly([(u-10,v-6),(u,v-3),(u-6,v+3)],c)
            oval(u-8,v-5,17,11,c)
            oval(u-7,v-4,11,7,feather if c==coat else hay)
        def pond():
            for j in range(4):
                rect(4+j*6,22+round(sin(a+j)),6,5,water)
                rect(4+j*6,23+round(cos(a+j)),4,2,wake)
        def flight(u,v,s):
            oval(u-7,v-2,14,5,coat)
            rect(u+5,v-1,6,2,foot)
            poly([(u-2,v),(u-7,v-s),(u+1,v-s//2),(u+4,v)],feather)
        if index==0:
            oval(6,7,20,21,feather)
            face(16+x,12+y,down)
            poly([(6,15),(11,18),(15,14),(21,18),(25,15),(22,26),(11,26)],coat)
        elif index in (1,2):
            u=13+x//2
            for s in (-1,1):
                k=u+s*(4+x)
                line([(u+2*s,20),(k,25+s*y)],foot)
                rect(k-1,25+s*y,5,2,foot)
            body(u,16,down if index==1 else coat)
            if index==1:face(u+5,11+y,down)
            else:
                line([(u+5,16),(u+8,9+y)],coat,4)
                face(u+8,9+y,coat)
                poly([(u+2,15),(u-8,5),(u-5,14)],feather)
        elif index in (3,4,5):
            for u in (10,16):rect(u,18,3,8,foot)
            body(13,15)
            if index==4:
                line([(18,15),(18,8),(12+x,9+y)],coat,4)
                face(11+x,9+y,coat)
            else:
                h=17+2*y
                line([(16,13),(20+x//2,13),(20+round(.8*x),h)],coat,4)
                face(20+round(.8*x),h,coat)
                if index==5:pond()
                else:
                    for u in (20,24,27):rect(u,26,2,2,hay)
        elif index in (6,7):
            v=17+y//2
            body(13,v);rect(18,10+y,4,9,coat);face(20,9+y,coat)
            if index==7:
                poly([(15,v),(5,10+y),(6,18)],feather)
                for j in range(5):
                    k=(j+f)%8
                    rect(3+j*3,20-k*(7-k)//2,2,4,wake)
            pond()
        elif index==8:
            oval(7+x,12+y,16,13,coat)
            for s in (-1,1):
                line([(15+x,17+y),(15+x+s*5,9+y)],foot)
                rect(13+x+s*5,7+y,5,4,foot)
            pond()
        elif index==9:
            for s in (-1,1):
                poly([(16,18),(16+s*(10+x),10+2*y),(16+s*7,20)],feather)
                rect(14+s*4,21,4,6,foot)
            oval(10,13,12,11,coat);face(16,10,coat)
        elif index==10:
            flight(16+x,14+y,6+x)
            for j in range(4):
                oval(4+j*4,20+(f+j)%4,3,3,wake)
            pond()
        elif index==11:
            flight(15+y,16,round(9*cos(a)))
            line([(12+y,16),(7+y,16+2*x)],coat,3)
        elif index==12:
            poly([(4,13+y),(16,17),(27,12-y),(21,20),(10,20)],feather)
            oval(12,8+y,8,17,coat);rect(14,6+y,4,4,foot)
            rect(14+x,21+y,3,5,feather)
        elif index==13:
            for j in range(3):
                u=8+j*8;v=8+abs(j-1)*10+round(2*sin(a+j))
                line([(u-5,v-y),(u,v+3),(u+4,v-y)],water)
                rect(u-1,v,3,5,coat)
        elif index==14:
            body(13,15)
            face(19+x,10+y,coat)
            oval(4,18,24,10,hay)
            for u in (8,14,20):oval(u,17,5,7,down)
        else:
            body(15,17+y//2)
            oval(12+x,10+y,10,10,coat);rect(18+x,14+y,3,1,ink)
            for j in range(3):rect(5+6*j,24,8,2,hay)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["meadowmarch."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["goose","pond","flock",name],
        theme=["goose","pond"], file=f"portable/meadowmarch/{name}.png",
        preview=f"portable/meadowmarch/{name}.png", version="0.1.0", style="pixel-art",
        source="source/meadowmarch.py", license="CC0-1.0", dependencies=[],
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
        flocking.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["meadowmarch."+name]["animations"]={"flocking":dict(file="portable/meadowmarch/flocking.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
flocking.save(out/"flocking.png")
atlas.save(out/"atlas.png")
(out/"meadowmarch.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Goose Flock Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"meadowmarch-v0.1.0-contact-sheet.png")

"""Draw sixteen petalrain sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/petalrain")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
spring=Image.new('RGBA',(256,512))
for index, name in enumerate(["unfurl","flutter","pollen","bough","weeping","shower","swirl","pond","lantern","incense","dipper","bridge","fan","kite","tea","twilight"]):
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
        rose,pink,snow,bark,water,tile,gold,stem="#ec6686","#ffbabb","#fff1e3","#894143","#4db8b0","#345274","#ffb438","#4d8959"
        def flower(u,v,r):
            for j in range(5):
                b=j*2*pi/5
                line([(u,v),(u+round(r*cos(b)),v+round(r*sin(b)))],rose,3)
                oval(u+round(r*cos(b))-2,v+round(r*sin(b))-2,5,5,pink if j%2 else rose)
            oval(u-2,v-2,5,5,gold)
        def drift(u,v,j):
            oval(u-2,v-1,5,3,rose if j%2 else pink)
            rect(u-1,v-1,2,1,snow)
        def pond():
            rect(3,18,26,10,water)
            for j in range(3):rect(6+7*j+round(3*sin(j+a)),20+j*2,5,1,snow)
        if index==0:
            line([(9,26),(16,16),(19,8)],stem,3)
            flower(16,14+y,4+round(x*.65))
        elif index==1:
            poly([(8+x,20+y),(11+x,7+y),(16+x,10+y),(22+x,5+y),(25+x,15+y),(15+x,21+y)],rose)
            line([(9+x,21+y),(17+x,15+y),(19+x,11+y)],pink,3)
        elif index==2:
            flower(11,18,6)
            for j in range(6):
                t=(f+j)%8
                rect(13+2*t,6+(5*j+f)%12,2,2,gold)
        elif index==3:
            line([(6,26),(10,15),(19+x,10+y)],bark,3)
            flower(19+x,10+y,4);flower(12,15,3)
        elif index==4:
            rect(3,4,23,3,bark)
            for j in range(4):
                u=6+j*6
                v=u+round(3*cos(a+j))
                line([(u,5),(v,22-j%2*4)],stem,1)
                for k in range(3):drift((u*(2-k)+v*k)//2,10+5*k-j%2*2,j+k)
        elif index==5:
            for j in range(7):
                t=(f+3*j)%8
                drift(6+j*3+round(2*cos(a+j)),5+3*t,j)
        elif index==6:
            for j in range(8):
                b=a+j*pi/4;r=4+j
                drift(16+round(r*cos(b)),16+round(r*sin(b)),j)
        elif index==7:
            pond()
            drift(13+x,14+y*2,1);drift(21-x,18-y,0)
            draw.ellipse((7-x,17,23+x,24),outline=tile)
        elif index==8:
            rect(15,3,2,8,bark)
            oval(7+x,7,18,17,rose)
            for h in (6,22):rect(10+x,h,12,3,tile)
            flower(16+x,15+y,3)
            rect(15+2*x,24,3,4+y//2,gold)
        elif index==9:
            oval(6,20,20,7,tile)
            line([(16,23),(13,12)],bark)
            line([(14+round(4*sin(a+k*.6)),14-k) for k in range(11)],water)
        elif index==10:
            pond()
            line([(4,13+y),(22+x,16+y)],bark,3);oval(14+x,11+y,11,8,gold)
            oval(16+x,11+y,8,4,tile)
        elif index==11:
            pond()
            draw.arc((3,10,28,30),180,360,fill=bark,width=4)
            for j in range(3):drift(7+j*8+x,6+round(2*sin(j+a)),j)
        elif index==12:
            w=8+x
            for j in range(-3,4):
                u=16+round(j*w/3)
                line([(16,26),(u,6+abs(j)*2)],bark,2)
                oval(u-2,6+abs(j)*2,5,6,rose if j%2 else pink)
            rect(14,19+y,5,4,gold)
        elif index==13:
            line([(8,28),(16,21),(17+x,10+y)],tile,1)
            u=17+x;v=12+y
            poly([(u-9,v),(u,v-7),(u+9,v),(u,v+9)],rose)
            flower(u,v,3)
        elif index==14:
            oval(4,21,24,6,bark)
            rect(7,13,18,11,tile);oval(7,10,18,7,water)
            drift(15+x,13+y,1)
            line([(10,9),(11+x,6),(10,4)],rose)
        else:
            rect(4,5,24,22,tile)
            oval(13,7,12,12,snow)
            line([(4,24),(11,16),(21,14)],bark,3)
            flower(12,15,4)
            drift(20+x,21+y,1)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["petalrain."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["garden","blossom","spring",name],
        theme=["garden","blossom"], file=f"portable/petalrain/{name}.png",
        preview=f"portable/petalrain/{name}.png", version="0.1.0", style="pixel-art",
        source="source/petalrain.py", license="CC0-1.0", dependencies=[],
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
        spring.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["petalrain."+name]["animations"]={"spring":dict(file="portable/petalrain/spring.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
spring.save(out/"spring.png")
atlas.save(out/"atlas.png")
(out/"petalrain.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Cherry Garden Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"petalrain-v0.1.0-contact-sheet.png")

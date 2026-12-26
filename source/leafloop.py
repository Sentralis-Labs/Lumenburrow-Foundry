"""Draw sixteen leafloop sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/leafloop")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
breeze=Image.new('RGBA',(256,512))
for index, name in enumerate(["dandelion","helicopter","acorn","petals","rain","shower","puddle","rainbow","sunbeam","dew","firefly","mote","gust","leaf","reed","tulip"]):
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
        dark,leaf,creamwhite,pollen,splash,cloud,petal,clay="#205949","#86bf47","#fff7d3","#ffbc39","#32a9cf","#9eeace","#ee6666","#994b31"
        def spark(i,j,r,c):
            line([(i-r,j),(i+r,j)],c,1)
            line([(i,j-r),(i,j+r)],c,1)
        def dropseed(i,j,c):
            poly([(i,j-4),(i-3,j+1),(i,j+3),(i+3,j+1)],c)
        def bed():
            oval(4,23,24,5,dark)
            for i in range(4):
                line([(8+i*5,25),(8+i*5+x,19+i%3)],leaf)
        if index==0:
            line([(14,27),(15+x,13+y)],dark)
            for i in range(8):
                b=a/4+i*pi/4
                u,v=round(7*cos(b)),round(7*sin(b))
                line([(15+x,13+y),(15+x+u,13+y+v)],creamwhite,1)
                spark(15+x+u,13+y+v,2,creamwhite)
            oval(12+x,10+y,6,6,pollen)
        elif index==1:
            for s in (-1,1):
                line([(16,16+y),(16+s*(8+x),8-s*x+y)],leaf,4)
            oval(12,15+y,8,8,clay)
        elif index==2:
            bed()
            oval(10+x,8+y,12,13,wood)
            oval(9+x,6+y,14,7,clay)
            rect(15+x,4+y,3,4,dark)
        elif index==3:
            for j in range(4):
                z=(3*f+j*5)%20
                oval(4+5*j+round(2*cos(a+j)),4+z,5,4,petal)
        elif index==4:
            for j in range(5):
                z=(j*7+3*f)%24
                line([(6+5*j,2+z),(3+5*j,6+z)],splash,1)
        elif index==5:
            for j in range(3):
                z=(j*4+f*2)%13
                dropseed(9+7*j,14+z,splash)
            oval(4,6,24,7,cloud)
            oval(10,3,12,9,cloud)
        elif index==6:
            oval(3,18,26,9,splash)
            draw.ellipse((13-f,21-f//3,18+f,23+f//3),outline=cloud)
            dropseed(16,6+2*f,splash)
        elif index==7:
            for i,c in enumerate([petal,pollen,leaf,splash]):
                draw.arc((3+i*2,6+i*2,28-i*2,31-i*2),180,360,fill=c,width=2)
            oval(3,16,9,6,cloud)
            oval(19,16,10,6,cloud)
            spark(15+x,8+y,3,creamwhite)
        elif index==8:
            for i in range(3):
                line([(15+x,5),(7+i*8+x,20+y)],pollen,2)
            oval(10+x,3,11,10,pollen)
            bed()
        elif index==9:
            poly([(3,21),(12,15),(27,20),(13,25)],leaf)
            dropseed(15+x,13+y,splash)
            rect(14+x,11+y,2,2,creamwhite)
        elif index==10:
            bed()
            for j in range(3):
                u=8+8*j+round(3*cos(a+j))
                v=10+round(4*sin(a+j))
                oval(u-2,v-2,5,5,pollen)
                spark(u,v,3,creamwhite)
        elif index==11:
            for j in range(6):
                b=a+j*pi/3
                spark(16+round(10*cos(b)),16+round(10*sin(b)),1+j%3,pollen if j%2 else petal)
        elif index==12:
            for j in range(3):
                line([(k,9+j*7+round(2*sin(k*.35+j+a))) for k in range(4,28)],cloud)
            oval(9+x,12+y,7,4,leaf)
        elif index==13:
            poly([(6+x,11+y),(16-x,7+y),(25+x,21-y),(13+x,21)],leaf)
            line([(4+x,9+y),(24+x,21-y)],dark)
        elif index==14:
            for j in range(3):
                u=8+7*j+round(4*sin(a+j))
                line([(8+j*7,26),(u,10+j*2)],dark)
                oval(u-2,6+j*2,5,9,clay)
            rect(4,25,24,3,splash)
        else:
            bed()
            line([(16,25),(16+x,13+y)],dark)
            oval(10+x,8+y,12,10,petal)
            for i in range(3):oval(10+x+4*i,5+y+i%2,4,8,petal)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["leafloop."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["garden","weather","fairy",name],
        theme=["garden","weather"], file=f"portable/leafloop/{name}.png",
        preview=f"portable/leafloop/{name}.png", version="0.1.0", style="pixel-art",
        source="source/leafloop.py", license="CC0-1.0", dependencies=[],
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
        breeze.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["leafloop."+name]["animations"]={"breeze":dict(file="portable/leafloop/breeze.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
breeze.save(out/"breeze.png")
atlas.save(out/"atlas.png")
(out/"leafloop.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Fairy Garden Weather Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"leafloop-v0.1.0-contact-sheet.png")

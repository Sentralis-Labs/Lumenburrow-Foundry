"""Draw sixteen frostsurf sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/frostsurf")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
polar=Image.new('RGBA',(256,512))
for index, name in enumerate(["aurora","blizzard","crack","calve","drift","icicle","geyser","slush","halo","squall","seal","whiskers","breath","swim","tail","spray"]):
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
        sea,night,snow,ice,fur,blue,mint,purple="#186d9e","#203662","#f5fffe","#7bdbee","#98a6bb","#577ab6","#4bffce","#927ed1"
        def waves():
            for k in range(3,29):
                h=23+round(2*sin(a+k*.6))
                rect(k,h,1,4,sea);rect(k,h,1,1,ice)
        def sheet():
            rect(4,5,24,22,ice)
            rect(4,5,24,18,snow)
        def face(u,v):
            oval(u-8,v-7,17,15,blue)
            for s in (-1,1):
                rect(u+s*4-1,v-2,3,3,night)
            oval(u-5,v,11,6,fur);rect(u-1,v,3,2,night)
        if index==0:
            rect(3,4,26,23,night)
            for j in range(24):
                h=11+round(4*sin(a+j*.31))
                rect(4+j,h-2,1,11,purple)
                rect(4+j,h,1,8,mint);rect(4+j,h+6,1,3,ice)
        elif index==1:
            for j in range(12):
                u=4+(j*11-3*f)%22;v=5+(j*7+2*f)%21
                line([(u,v),(u+3,v-2)],blue if j%3 else ice)
        elif index==2:
            sheet()
            line([(15,5),(18,11),(11,15),(17,18),(16,24)],sea,2)
            line([(11,15),(10-x,17+y),(6-x,19+y)],blue)
        elif index==3:
            poly([(4,25),(4,6),(11,6),(14,24)],blue)
            poly([(9,6),(14,4),(17,19),(10,23)],ice)
            poly([(17+f,6+2*f),(22+f,10+f*2),(23,23),(17,21)],snow)
            waves()
        elif index==4:
            oval(5+x,14+y,21,11,blue);oval(5+x,12+y,21,10,snow)
            rect(13+x,16+y,7,2,ice)
            waves()
        elif index==5:
            for j in range(4):
                u=7+j*6
                h=14+j%3*3
                poly([(u-3,7),(u+2,7),(u,h)],ice)
                rect(u-1,h+(j+f)%8,2,3,blue)
            rect(3,4,26,4,snow)
        elif index==6:
            for j in range(7):
                k=(f+j)%8
                u=6+j*3
                oval(u,21-k*(7-k)-j%4,3,4,ice)
                line([(16,25),(u,19-k)],blue,1)
            waves()
        elif index==7:
            rect(3,7,26,20,sea)
            for j in range(6):
                t=(f+3*j)%8
                oval(4+t*2,8+3*j,8,3,snow if j%2 else ice)
        elif index==8:
            oval(4,4,24,24,blue);oval(6,6,20,20,night);oval(10,10,12,12,snow)
            for j in range(3):
                b=a+2*j*pi/3
                oval(14+round(10*cos(b)),14+round(10*sin(b)),4,4,mint)
        elif index==9:
            for j in range(4):
                u=12+round(4*cos(a+j));v=6+4*j
                line([(u-6,v),(u+8,v),(u+6,v-2)],blue if j%2 else ice)
            waves()
        elif index==10:
            face(16+x,16+y)
            waves()
        elif index==11:
            face(16,15)
            for s in (-1,1):
                for j in range(2):
                    line([(16+s*3,18),(16+s*(10+x),15+y+6*j)],night,1)
        elif index==12:
            face(12,19)
            for j in range(3):
                t=(j+f)%8
                oval(15+t,13-t-j,4+j,5,ice if j%2 else snow)
        elif index==13:
            oval(4,14+y,23,10,fur);face(18+x,14+y)
            poly([(13,19),(5,20+y),(7,24)],night)
            waves()
        elif index==14:
            for s in (-1,1):
                poly([(16,24),(16+s*(10+x),7+y),(16+s*9,19)],blue)
                line([(16,24),(16+s*7,13+y)],night)
            waves()
        else:
            for j in range(5):
                h=(f+3*j)%8
                oval(5+5*j,21-h*(7-h),4,6,blue if j%2 else ice)
                rect(6+j*5,16-h,2,2,snow)
            waves()
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["frostsurf."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["ice","shore","seal",name],
        theme=["ice","shore"], file=f"portable/frostsurf/{name}.png",
        preview=f"portable/frostsurf/{name}.png", version="0.1.0", style="pixel-art",
        source="source/frostsurf.py", license="CC0-1.0", dependencies=[],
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
        polar.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["frostsurf."+name]["animations"]={"polar":dict(file="portable/frostsurf/polar.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
polar.save(out/"polar.png")
atlas.save(out/"atlas.png")
(out/"frostsurf.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Polar Shore Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"frostsurf-v0.1.0-contact-sheet.png")

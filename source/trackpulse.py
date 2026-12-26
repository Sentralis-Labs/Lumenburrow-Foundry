"""Draw sixteen trackpulse sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/trackpulse")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
transit=Image.new('RGBA',(256,512))
for index, name in enumerate(["doors","collector","request","switch","validator","gate","beacon","turnstile","queue","brake","wiper","trolley","transfer","board","sparks","depot"]):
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
        deep,sky,ice,sea,foam,buoy,fir="#241938","#9360cf","#4aeee0","#2165a0","#ffeece","#fa3871","#544196"
        z=[0,2,4,6,7,5,3,1][f]
        def wheel(u,v,r):
            oval(u-r,v-r,2*r+1,2*r+1,deep)
            line([(u,v),(u+round((r-1)*cos(a)),v+round((r-1)*sin(a)))],ice)
        if index==0:
            rect(3,4,26,24,deep)
            for u in (6-z//2,16+(z+1)//2):
                rect(u,5,10,22,buoy)
                rect(u+2,7,6,10,ice)
                rect(u+2,21,6,2,sun)
        elif index==1:
            rect(3,24,26,5,buoy)
            line([(16,24),(5+z,15),(16,5+z),(27-z,15),(16,24)],sky,3)
            rect(9,4+z,14,3,deep)
        elif index==2:
            oval(4,4,24,24,deep)
            oval(7,7,18,18,buoy)
            poly([(11,10),(22,16),(11,22)],foam)
            oval(14+round(11*cos(a)),14+round(11*sin(a)),4,4,sun)
        elif index==3:
            line([(16,27),(16,17),(5,4)],fir,5)
            line([(16,17),(27,4)],fir,5)
            line([(16,26),(16,17),(9+z*2,8)],ice,3)
            oval(13,15,7,7,buoy)
        elif index==4:
            rect(6,13,20,15,sea)
            rect(10,3+z,12,13,foam)
            rect(12,5+z,8,3,buoy)
            rect(8,16,16,5,deep)
            rect(12,23,8,3,ice if z>4 else sun)
        elif index==5:
            rect(4,14,6,14,deep)
            for j in range(6):
                u=7+round(3*j*cos(z*.19))
                v=18-round(3*j*sin(z*.19))
                rect(u-2,v-1,5,4,buoy if j%2 else foam)
            oval(4,15,6,6,sun)
        elif index==6:
            rect(4,23,24,5,deep)
            oval(7,7,18,18,buoy)
            rect(14+x*2,10+y,4,9,sun)
            rect(6,20,20,4,sky)
        elif index==7:
            rect(12,11,8,17,fir)
            for i in range(3):
                b=a+i*2*pi/3
                line([(16,14),(16+round(11*cos(b)),14+round(10*sin(b)))],ice if i else buoy,4)
            oval(13,11,7,7,deep)
        elif index==8:
            rect(4,23,24,4,sky)
            for j in range(3):
                u=4+(j*8+f)%21
                oval(u,8,6,6,deep)
                rect(u,14,6,8,[ice,sun,buoy][j])
        elif index==9:
            wheel(16,16,10)
            for u in (2,26):rect(u,9,4,15,buoy)
            rect(14,14,5,5,sky)
        elif index==10:
            rect(3,5,26,22,deep)
            rect(5,7,22,17,sea)
            line([(16,24),(6+3*z,10)],foam)
            rect(4+3*z,9,5,3,ice)
        elif index==11:
            rect(2,25,28,3,fir)
            rect(5+x,8,22,14,buoy)
            for j in range(3):rect(7+x+6*j,10,5,6,ice)
            for i in (10,22):wheel(i+x,22,4)
        elif index==12:
            for i,s in enumerate((-1,1)):
                u=16+s*x
                v=16+s*6+y//2
                rect(u-6,v-1,12,3,sky if i else sea)
                poly([(u+5*s,v-5),(u+10*s,v),(u+5*s,v+5)],buoy if i else ice)
        elif index==13:
            rect(3,4,26,24,deep)
            for j in range(4):
                rect(5,7+j*5,4,3,[ice,buoy,sun,sky][j])
                for k in range(5):
                    rect(11+k*3,7+5*j,2,3,foam if (j*5+k*3+f)%9<5 else fir)
        elif index==14:
            line([(3,6),(28,6)],deep)
            line([(8,28),(14,8),(21,28)],sky,3)
            for j in range(6):
                t=(j*3+f)%8
                rect(15+(j-3)*(t//2+1),8+t*2,2,3,ice if j%2 else sun)
        else:
            rect(3,5,26,22,sky);rect(6,8,20,19,deep)
            for j in range(3):rect(8,10+2*z+j,16,1,buoy if j==1 else sun)
            rect(8,8,16,2+2*z,sea)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["trackpulse."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["tram","station","transit",name],
        theme=["tram","station"], file=f"portable/trackpulse/{name}.png",
        preview=f"portable/trackpulse/{name}.png", version="0.1.0", style="pixel-art",
        source="source/trackpulse.py", license="CC0-1.0", dependencies=[],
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
        transit.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["trackpulse."+name]["animations"]={"transit":dict(file="portable/trackpulse/transit.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
transit.save(out/"transit.png")
atlas.save(out/"atlas.png")
(out/"trackpulse.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Streetcar Transit Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"trackpulse-v0.1.0-contact-sheet.png")

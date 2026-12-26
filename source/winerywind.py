"""Draw sixteen winerywind sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/winerywind")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
growing=Image.new('RGBA',(256,512))
for index, name in enumerate(["bud","tendril","leaf","trellis","blossom","cluster","shower","dew","sunshine","bee","snip","picking","basket","rinse","press","raisins"]):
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
        bark,stem,leaf,lime,berry,pulp,foam,rind,sky="#663546","#244845","#448448","#a0cf53","#742558","#d65e8f","#fff1c6","#df8b47","#61c9d7"
        def vine(u,v):
            line([(14,26),(12,19),(u,v)],stem,3)
            oval(u-8,v-3,9,6,leaf);oval(u,v-5,9,6,lime)
        def bunch(u,v):
            for j in range(3):
                for k in range(3-j):
                    p=u-7+2*j+5*k
                    oval(p,v+4*j,6,6,berry);rect(p+1,v+4*j,2,2,pulp)
            rect(u,v-3,2,5,stem)
        def tray():
            rect(5,20,22,7,bark);rect(4,18,24,3,rind)
            for u in (7,12,17,22):rect(u,22,2,4,rind)
        if index==0:
            oval(4,22,23,5,bark);vine(15+x,17-f);oval(13+x,11-f,5,7,pulp)
        elif index==1:
            for j in range(48):
                t=j*.19+a
                rect(14+round((12-j*.21)*cos(t)),14+round((12-j*.21)*sin(t)),3,3,leaf if j<15 else lime)
        elif index==2:
            poly([(16+x,5+y),(20,12),(26,9),(24,18),(27,19),(16,25),(5,18),(7,10),(12,13)],leaf)
            line([(16,27),(16+x,8+y)],lime)
        elif index==3:
            for u in (5,24):rect(u,7,3,20,bark)
            rect(4,11,24,2,rind)
            for j in range(8):oval(4+3*j,8+round(2*sin(a+j)),4,6,lime if j%2 else leaf)
        elif index==4:
            vine(15,13)
            for j in range(5):
                t=j*pi*.4+a
                u,v=12+round(6*cos(t)),10+round(6*sin(t))
                oval(u-1,v-1,9,9,pulp);oval(u,v,7,7,foam)
            oval(12,10,7,7,rind)
        elif index==5:
            vine(15+x,9);bunch(15+x,12+y)
        elif index==6:
            vine(15,13)
            for j in range(6):rect(5+j*4,3+(f*3+j*7)%22,2,4,sky)
        elif index==7:
            oval(4,6,23,9,leaf);rect(6,11,20,3,lime)
            oval(13,12+f*2,5,5,sky);rect(14,13+f*2,2,2,foam)
        elif index==8:
            oval(9,9,14,14,rind)
            for j in range(7):
                t=j*2*pi/7+a
                rect(14+round(11*cos(t)),14+round(11*sin(t)),3,3,foam)
        elif index==9:
            vine(15,19)
            oval(10+x,4+y//2,8,7,foam);oval(8+x,8+y,14,8,rind)
            for u in (11,16):rect(u+x,9+y,2,6,bark)
        elif index==10:
            bunch(12,14)
            for s in (-1,1):
                oval(19,9+5*s,7,7,bark)
                line([(22,12+s*5),(10+x,12-s*(3+y))],sky)
        elif index==11:
            vine(15,11);bunch(16+x,10+y)
            line([(25,21),(21,23+y),(13+x,23+y)],rind,3)
        elif index==12:
            bunch(16+x,8+y);tray()
        elif index==13:
            bunch(15,9)
            for u in range(4,28):
                v=20+round(2*sin(a+.5*u))
                rect(u,v,1,6,sky);rect(u,v,1,1,foam)
        elif index==14:
            tray();rect(7,14,18,4,berry);rect(6,9+y,20,4,rind);rect(14,3,4,7+y,bark)
            oval(11+x,15+y,4,4,pulp)
        else:
            rect(4,7,24,19,rind)
            for j in range(12):
                u=6+5*(j%4);v=9+5*(j//4)
                oval(u,v,4,4,bark if j<=f else berry)
                if j==f:rect(u+1,v,2,2,foam)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["winerywind."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["vineyard","growth","harvest",name],
        theme=["vineyard","growth"], file=f"portable/winerywind/{name}.png",
        preview=f"portable/winerywind/{name}.png", version="0.1.0", style="pixel-art",
        source="source/winerywind.py", license="CC0-1.0", dependencies=[],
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
        growing.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["winerywind."+name]["animations"]={"growing":dict(file="portable/winerywind/growing.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
growing.save(out/"growing.png")
atlas.save(out/"atlas.png")
(out/"winerywind.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Vineyard Growth Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"winerywind-v0.1.0-contact-sheet.png")

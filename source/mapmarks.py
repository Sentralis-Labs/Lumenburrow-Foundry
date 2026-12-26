"""Draw sixteen mapmarks sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/mapmarks")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
mapping=Image.new('RGBA',(256,512))
for index, name in enumerate(["compass","flag","waypoint","distance","depth","ferry","bridge","lockhouse","shoal","lighthouse","dock","bearing","divider","quill","scale","destination"]):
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
        nav,sea,wash,sand,pale,ochre,brick="#1e3d53","#218588","#63d2c8","#f4c777","#fff4cf","#ac683e","#c23835"
        def tides():
            for u in range(4,28):
                v=22+round(2*sin(a+u*.5))
                rect(u,v,1,4,sea);rect(u,v,1,1,wash)
        if index==0:
            disc(16,16,12,ochre);disc(16,16,10,pale)
            for j,c in enumerate((brick,nav)):
                poly([point(a+j*pi,10),point(a+pi/2,3),point(a-pi/2,3)],c)
            disc(16,16,2,sand)
        elif index==1:
            rect(7,5,3,22,nav);rect(5,25,11,3,ochre)
            poly([(10,7),(19,7+y),(25+x,9),(25+x,18),(18,16+y),(10,16)],brick)
        elif index==2:
            oval(5,22,22,5,sea);poly([(9+x,12+y),(16+x,23+y),(23+x,12+y)],brick)
            disc(16+x,12+y,7,brick);disc(16+x,12+y,4,pale)
        elif index==3:
            for j in range(5):rect(6+j*4,15,2,3,ochre)
            disc(6,16,4,nav);disc(19+f,16,3,brick)
            rect(6,8,13+f,2,sand)
        elif index==4:
            rect(13,5,6,21,sand)
            for j in range(5):rect(13,7+j*4,4,2,nav)
            tides();rect(19,8+2*f,6,2,brick)
        elif index==5:
            rect(10+x,10+y,11,7,pale);rect(13+x,12+y,5,3,sea)
            poly([(6+x,16+y),(25+x,16+y),(20+x,22+y),(11+x,22+y)],nav);tides()
        elif index==6:
            rect(5,11,5,14,ochre);rect(22,11,5,14,ochre)
            line([(7,13),(15+x,9+y)],sand,4);line([(24,13),(17+x,9+y)],sand,4);tides()
        elif index==7:
            rect(7,12,18,14,sand);poly([(4,12),(16,4),(28,12)],brick)
            rect(12,14,8,12,nav);rect(12,14+f,8,3,sea)
        elif index==8:
            poly([(4,22),(10,10),(15,20),(21,6),(27,22)],ochre)
            rect(19,11,4,3,pale);tides()
        elif index==9:
            poly([(10,26),(14,11),(18,11),(22,26)],brick);rect(12,17,8,3,pale)
            poly([(16,10),point(a,9,16,11),point(a+.6,9,16,11)],sand);disc(16,10,3,nav)
        elif index==10:
            for u in (7,14,21):
                rect(u,10,4,15,nav);rect(u,10,4,3,sand)
            rect(5,14,22,4,ochre);tides()
        elif index==11:
            for j in range(8):disc(*point(j*pi/4,11),1,sea)
            poly([point(a,12),point(a-2,8),(16,16),point(a+2,8)],brick)
        elif index==12:
            for s in (-1,1):line([(16,8),(16+s*(7+x),25+y)],nav,3)
            disc(16,8,5,sand);disc(16,8,2,ochre)
        elif index==13:
            rect(5,24,12+x,3,nav)
            poly([(14+x,23),(15+x,11+y),(25+x,6+y),(24+x,16+y)],sea)
            line([(13+x,24),(22+x,11+y)],nav)
        elif index==14:
            rect(4,10,24,11,sand)
            for j in range(6):rect(6+4*j,10,2,4+j%2*3,nav)
            poly([(6+2*f,25),(9+2*f,19),(12+2*f,25)],brick)
        else:
            disc(16,16,11,nav);disc(16,16,8,pale);star(16,16,7,brick,a,5)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["mapmarks."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["survey","map","canal",name],
        theme=["survey","map"], file=f"portable/mapmarks/{name}.png",
        preview=f"portable/mapmarks/{name}.png", version="0.1.0", style="pixel-art",
        source="source/mapmarks.py", license="CC0-1.0", dependencies=[],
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
        mapping.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["mapmarks."+name]["animations"]={"mapping":dict(file="portable/mapmarks/mapping.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
mapping.save(out/"mapping.png")
atlas.save(out/"atlas.png")
(out/"mapmarks.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",21)
pen.text((35,22),"Canal Survey Marker Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"mapmarks-v0.1.0-contact-sheet.png")

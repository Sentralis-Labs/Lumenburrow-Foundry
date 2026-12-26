"""Draw sixteen spafoam sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/spafoam")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
soaking=Image.new('RGBA',(256,512))
for index, name in enumerate(["slice","bubble","steam","shower","ripple","ladle","sponge","pour","petals","swirl","jet","foam","fall","soak","brew","relax"]):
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
        rind,juice,peel,cream,leaf,sea,foam,berry,tea="#c45027","#ff8621","#ffcb4e","#ffefdc","#348953","#137b98","#42d6be","#e86181","#853840"
        def wave():
            for u in range(5,27):
                v=22+round(2*sin(a+u*.49))
                rect(u,v,1,4,sea);rect(u,v,1,1,foam)
        def fruit(u,v):
            disc(u,v,6,juice);rect(u-1,v-6,6,2,leaf);rect(u-3,v-3,2,2,peel)
        def bubble(u,v,r):
            disc(u,v,r,sea);disc(u,v,r-1,foam);rect(u-1,v-r+1,2,1,cream)
        if index==0:
            disc(16,16,12,rind);disc(16,16,10,peel)
            for j in range(7):line([(16,16),point(a+j*2*pi/7,9)],cream)
            disc(16,16,3,juice)
        elif index==1:
            bubble(11+x,11+y,6);bubble(22-x,18-y,5);bubble(10-x,23,3)
        elif index==2:
            for j in range(3):
                for v in range(6,23):
                    u=8+j*7+round(3*cos(a+v*.41+j))
                    rect(u,v,3,1,cream if j==1 else foam)
            oval(5,22,22,5,sea)
        elif index==3:
            oval(7,5,18,7,juice)
            for j in range(5):rect(7+4*j,12+(j*7+f*2)%12,2,4,sea)
        elif index==4:
            for j in range(2):
                r=3+(j*5+f)%10
                oval(16-r,16-r//2,2*r,1+r,sea);oval(18-r,17-r//2,2*r-4,r-1,foam)
            disc(16,15,2,cream)
        elif index==5:
            line([(11,15+y),(25+x,7+y)],tea,3);disc(11,15+y,6,rind);disc(11,14+y,4,foam);wave()
        elif index==6:
            rect(7+x,9+y,18,12,peel)
            for u,v in ((10,12),(15,17),(20,13)):disc(u+x,v+y,2,juice)
            bubble(10-x,19-y,4)
        elif index==7:
            poly([(7,9+y),(16+x,7),(20,15+y),(10,19+y)],rind)
            line([(18,11+y),(23+x,16),(23,24)],sea);wave()
        elif index==8:
            for j in range(5):
                u,v=point(a+j*2*pi/5,8)
                oval(u-3,v-2,7,5,berry if j%2 else juice)
            wave()
        elif index==9:
            for j in range(21):disc(*point(a+j*.55,1+.48*j),2,sea if j<12 else foam)
            disc(16,16,3,juice)
        elif index==10:
            for j in range(3):
                u=8+7*j
                v=10+round(5*sin(a+j))
                rect(u,v,3,24-v,sea);disc(u+1,v,3,foam)
            wave()
        elif index==11:
            for j in range(5):bubble(7+j*4,14+round(4*cos(a+j)),4)
            wave()
        elif index==12:
            fruit(16+x,10+f);wave()
        elif index==13:
            fruit(12+x,13+y);fruit(20-x,17-y);wave()
        elif index==14:
            oval(5,12,22,15,tea);oval(5,10,22,10,cream);oval(7,12,18,6,leaf)
            rect(14+x,14+y,5,2,peel);rect(13+x,6+y,3,5,foam)
        else:
            for j in range(5):star(*point(a+j*2*pi/5,10),3,sea if j%2 else juice)
            fruit(16,16)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["spafoam."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["citrus","spa","water",name],
        theme=["citrus","spa"], file=f"portable/spafoam/{name}.png",
        preview=f"portable/spafoam/{name}.png", version="0.1.0", style="pixel-art",
        source="source/spafoam.py", license="CC0-1.0", dependencies=[],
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
        soaking.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["spafoam."+name]["animations"]={"soaking":dict(file="portable/spafoam/soaking.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
soaking.save(out/"soaking.png")
atlas.save(out/"atlas.png")
(out/"spafoam.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",21)
pen.text((35,22),"Citrus Bath Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"spafoam-v0.1.0-contact-sheet.png")

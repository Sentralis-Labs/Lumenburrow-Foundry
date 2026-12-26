"""Draw sixteen driftbell sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/driftbell")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
drifting=Image.new('RGBA',(256,512))
for index, name in enumerate(["moon","box","compass","crown","friedegg","helmet","ribbon","cross","flame","comb","chain","sail","bell","swarm","polyp","ephyra"]):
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
        teal,sea,navy,pearl,pink,rose,lemon,flame="#52e8e3","#347cbb","#302961","#fff0d6","#f5a4ef","#bd4691","#ffcc69","#ff6f61"
        def stream(u,v,h,c,k):
            for j in range(h):rect(u+round(2*sin(a+k+j*.51)),v+j,2,1,c)
        if index<6:
            hue=(teal,sea,lemon,rose,rose,flame)[index]
            for k in range(4):
                stream(8+k*5,14,11-k%3,hue,k)
            if index==0:
                oval(5,7+y,22,10,sea);oval(9,9+y,14,6,hue)
                for j in range(4):disc(*point(a+j*pi/2,3,16,12+y),1,pearl)
            elif index==1:
                rect(8+x,6,16,11,navy);rect(10+x,7,12,8,sea)
                for u in (11,18):disc(u+x,12,2,pearl)
            elif index==2:
                oval(5,6+y,22,12,hue)
                for j in range(5):line([(16,7+y),(8+4*j,14+y)],flame)
            elif index==3:
                for j in range(5):disc(8+4*j,11+y+j%2*2,4,hue)
                poly([(9,14+y),(14,6+y),(22,14+y)],pink)
            elif index==4:
                oval(4,10+y,24,9,hue);oval(6,11+y,20,7,pearl);disc(16,11+y,5,lemon)
                disc(16+x,10+y,2,flame)
            else:
                oval(9,5+y,14,14,hue);rect(7,14+y,18,4,rose)
                rect(13,8+y,3,5,lemon)
        elif index==6:
            for v in range(5,27):
                u=13+round(6*cos(a+v*.36))
                rect(u,v,7,1,rose);rect(u+1,v,2,1,pink)
        elif index==7:
            disc(16,16,11,sea);disc(16,16,9,navy)
            for j in range(4):line([(16,16),point(a+j*pi/2,9)],pearl,3)
            disc(*point(a,8),3,flame)
        elif index==8:
            for u in (9,13,17,21):stream(u,12,14,lemon if u%3 else flame,u)
            poly([(6,15),(16+x,6+y),(26,15)],flame);disc(16,13,4,lemon)
        elif index==9:
            oval(8+x,5,16,22,navy)
            for j in range(7):
                v=8+round((3*j+f*2)%17)
                rect(12+x,v,9,2,(teal,pink,lemon)[j%3])
        elif index==10:
            for j in range(6):
                u,v=15+round(5*sin(a+j)),6+round(3.8*j)
                disc(u,v,4,sea);disc(u,v,2,teal)
        elif index==11:
            stream(13,13,14,rose,1);stream(17,13,10,sea,3)
            oval(5,10+y,22,7,navy)
            poly([(7,11+y),(16+x,6+y),(24,12+y)],teal)
        elif index==12:
            for j in range(3):stream(11+j*4,12,14,sea,j*2)
            oval(7+x,6+y,18,11,rose);oval(11+x,8+y,10,6,pink)
            rect(8+x,13+y,16,3,lemon)
        elif index==13:
            for j in range(3):
                u,v=point(a+j*2*pi/3,8,16,14)
                stream(u,v,6,teal,j);oval(u-4,v-3,8,5,pink)
        elif index==14:
            rect(14,14,5,12,sea);rect(7,24,18,4,navy)
            for j in range(5):line([(16,16),(7+j*4+x,9+y+j%2*2)],teal)
            disc(16,15,4,pink)
        else:
            for j in range(8):
                t=j*pi/4+a*.5
                line([(16,16),point(t,10)],rose)
                disc(*point(t,10),2,sea if j else flame)
            disc(16,16,5,pink)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["driftbell."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["ocean","jellyfish","pelagic",name],
        theme=["ocean","jellyfish"], file=f"portable/driftbell/{name}.png",
        preview=f"portable/driftbell/{name}.png", version="0.1.0", style="pixel-art",
        source="source/driftbell.py", license="CC0-1.0", dependencies=[],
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
        drifting.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["driftbell."+name]["animations"]={"drifting":dict(file="portable/driftbell/drifting.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
drifting.save(out/"drifting.png")
atlas.save(out/"atlas.png")
(out/"driftbell.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",21)
pen.text((35,22),"Jellyfish Drift Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"driftbell-v0.1.0-contact-sheet.png")

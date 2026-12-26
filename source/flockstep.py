"""Draw sixteen flockstep sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/flockstep")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
feeding=Image.new('RGBA',(256,512))
for index, name in enumerate(["scoop","parade","preen","flutter","chick","hatch","swim","nesting","shrimp","crab","dragonfly","sandpiper","snail","tadpole","minnows","mosquito"]):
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
        shell,peach,salmon,berry,inkpot,clay,moss,sea,foam="#fff4cf","#ffb78a","#ff6a67","#a82c50","#38233a","#ab5d40","#578f58","#25899e","#66e2ca"
        def eye(u,v):
            disc(u,v,3,shell);disc(u,v,2,inkpot);rect(u,v-1,1,1,shell)
        def wave():
            for u in range(4,27):
                v=22+round(2*sin(u*.61+a))
                rect(u,v,1,3,sea);rect(u,v,1,1,foam)
        def head(u,v):
            disc(u,v,4,peach);eye(u+1,v-1);rect(u+3,v+1,4,3,berry)
        if index<4:
            for k in (-1,1):
                u=11+k*(x if index==1 else 2)
                line([(11,15),(u,24),(u+3,24)],berry if k==1 else salmon,1)
            oval(5,11,14,8,salmon)
            if index==0:
                line([(16,14),(21,12),(18+x,18+y)],salmon,3)
                head(18+x,18+y);wave()
            elif index==1:
                line([(16,14),(20,12),(17+x,9+y)],salmon,3)
                head(17+x,8+y)
                for j in (6,10):line([(j,15),(j-2,8+y)],berry)
            elif index==2:
                line([(15,15),(19,9),(11+x,10+y)],salmon,3)
                head(11+x,10+y)
            else:
                poly([(7,15),(5+x//2,7+y),(16,15),(24,6-y),(17,18)],berry)
                head(17+x,10)
        elif index==4:
            for u in (10,17):rect(u+x,17,3,9,clay)
            oval(6+x,10+y,16,11,peach);head(18+x,10+y)
        elif index==5:
            head(15+x,12+y)
            poly([(6,13),(12,18),(16,14),(21,18),(26,13),(22,25),(10,25)],shell)
            line([(6,13),(10,25),(22,25),(26,13)],clay);rect(9,21,5,2,peach)
        elif index==6:
            oval(5+x,13+y,15,10,salmon);head(18+x,11+y);wave()
        elif index==7:
            head(17+x,11+y)
            oval(6,13,17,10,salmon);oval(4,19,24,8,clay)
            for u in (8,13,18):rect(u,21,4,2,peach)
        elif index==8:
            for j in range(6):
                u,v=6+3*j,11+round(4*sin(a+j*.8))
                disc(u,v,4-j//3,peach if j%2 else salmon)
            eye(6,10+round(4*sin(a)))
        elif index==9:
            for s in (-1,1):
                line([(16,17),(16+s*9,11+s*y)],clay)
                disc(16+s*9,10+s*y,4,salmon)
                rect(15+s*9,6+s*y,2,4,berry)
            oval(9+x,13,14,10,berry);eye(13+x,14);eye(18+x,14)
        elif index==10:
            for s in (-1,1):
                for k in (-1,1):line([(16,13),(16+s*(9+x),14+k*(5+y))],foam,4)
            rect(14,9,4,17,sea);eye(16,9)
        elif index==11:
            for s in (-1,1):line([(15,15),(15+s*x,25)],clay if s==1 else inkpot)
            oval(6,10+y,14,9,clay);disc(18,10+y,5,shell);eye(19,9+y)
            line([(21,11+y),(27,14+y)],inkpot)
        elif index==12:
            rect(6+x,19,19,5,moss);disc(13+x,14,8,clay)
            disc(13+x,14,5,peach);disc(14+x,13,3,clay);eye(22+x,16+y)
        elif index==13:
            line([(12+x,15+y),(20,15+x),(26,12-y)],sea,3)
            disc(11+x,14+y,6,inkpot);eye(8+x,13+y)
        elif index==14:
            for j in range(3):
                u,v=11+round(4*cos(a+j)),7+8*j
                oval(u,v,10,5,sea);poly([(u,v+2),(u-4,v),(u-4,v+5)],foam)
        else:
            line([(5,21),(12,14),(23,12+y)],inkpot)
            oval(10+x,7+y,7,8,foam);oval(17-x,9+y,8,7,sea);eye(12,15)
            for s in (0,5):line([(14+s,14),(17+s,19+x),(12+s,24)],inkpot,1)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["flockstep."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["lagoon","birds","wildlife",name],
        theme=["lagoon","birds"], file=f"portable/flockstep/{name}.png",
        preview=f"portable/flockstep/{name}.png", version="0.1.0", style="pixel-art",
        source="source/flockstep.py", license="CC0-1.0", dependencies=[],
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
        feeding.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["flockstep."+name]["animations"]={"feeding":dict(file="portable/flockstep/feeding.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
feeding.save(out/"feeding.png")
atlas.save(out/"atlas.png")
(out/"flockstep.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",21)
pen.text((35,22),"Flamingo Lagoon Wildlife Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"flockstep-v0.1.0-contact-sheet.png")

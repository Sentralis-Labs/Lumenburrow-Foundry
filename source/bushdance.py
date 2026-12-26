"""Draw sixteen bushdance sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/bushdance")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
foraging=Image.new('RGBA',(256,512))
for index, name in enumerate(["koala","kangaroo","echidna","wombat","platypus","cockatoo","kookaburra","bat","glider","possum","emu","gecko","snake","frog","moth","ant"]):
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
        ash,fur,snow,nose,tan,rust,leaf,fern,beak="#728599","#abbec0","#fff6db","#252039","#e69c57","#954b36","#99cc64","#34675b","#ffcb4a"
        def eye(u,v):
            disc(u,v,2,nose);rect(u,v-1,1,1,snow)
        if index==0:
            for u in (9,23):
                disc(u,11+y,6,ash);disc(u,11+y,4,snow)
            oval(6,8+y,20,16,fur);oval(13,14+y,6,8,nose)
            eye(10,15+y);eye(22,15+y)
            line([(22,26),(19+x,21+y)],fern)
            oval(18+x,19+y,7,4,leaf)
        elif index==1:
            poly([(3,22+y),(16,14+y),(19,19+y)],rust)
            oval(10,12+y,11,10,tan);oval(18,8+y,9,7,tan)
            line([(16,16+y),(20,11+y),(19+x,7+y)],tan,4);eye(23,10+y)
            line([(16,18+y),(14+x,22+y),(21+x,22+y)],rust,3)
        elif index==2:
            for j in range(8):
                t=pi+.38*j
                poly([(14,19),point(t,9+j%3,14,18+y//2),point(t+.3,7,14,18)],tan)
            oval(6,12,16,11,rust);eye(19,16)
            line([(20,18),(26+x,21+y)],nose,3)
            for u in (9,16):rect(u,21,3,4,ash)
        elif index==3:
            for u in (6,17):rect(u+x,19,5,6,nose)
            oval(4,8+y,20,14,rust);disc(18,10+y,4,rust)
            oval(14,11+y,13,11,tan);eye(21,15+y);disc(25,19+y,2,nose)
        elif index==4:
            oval(5+x,11+y,9,7,nose);oval(10+x,9+y,13,12,rust)
            oval(18+x,15+y,9,5,tan);eye(19+x,12+y)
            for u in (6,15):rect(u,22,9,2,fern)
        elif index in (5,6):
            if index==5:
                for u in (9,13,17):line([(17,13),(u+x,6+y)],beak,3)
            else:poly([(6,7+y),(18,10+y),(10,16+y)],rust)
            oval(8,9+y,15,17,snow)
            poly([(20,14+y),(28,16+y),(21 if index==6 else 24,20+y)],nose)
            if index==6:rect(8,12+y,12,4,tan)
            eye(17,13+y);oval(6+x,16+y,9,9,ash if index==5 else fern)
        elif index in (7,8):
            for s in (-1,1):
                poly([(16,11),(16+s*12,10+y*2),(16+s*10,17+x),(16+s*6,17+y),(16,23)],nose if index==7 else fur)
                disc(16+s*4,10,3,rust)
            oval(10,9,13,14,ash);eye(13,13);eye(19,13)
            if index==8:line([(16,21),(17+x,26),(23,25)],ash,3)
        elif index==9:
            line([(12,21),(6,17),(7+x,10),(10+x,9+y)],tan,3)
            oval(9,13,14,12,ash);disc(19,11+y,5,fur);eye(21,11+y);disc(24,13+y,2,rust)
        elif index==10:
            for s in (-1,1):line([(13,18),(13+s*4+x,26)],nose)
            oval(4,10,16,11,rust);line([(17,15),(21+x,7+y)],ash,4)
            rect(21+x,7+y,6,2,tan);eye(21+x,6+y)
        elif index in (11,12):
            for v in range(9,27):
                u=14+round(5*sin(a+v*.42))
                if index==11 and v in (12,19):line([(u-6,v+2),(u,v),(u+6,v-2)],fern)
                rect(u-2,v,5 if v<22 else 3,1,leaf if index==11 or v%5 else rust)
            u=14+round(5*sin(a+9*.42));disc(u,8,5,fern if index==11 else tan);eye(u+1,7)
        elif index==13:
            for u in (7,21):oval(u,16,5,7,fern)
            oval(7,12+y,18,11,leaf);eye(11,12+y);eye(21,12+y)
            oval(12+x,16+y,8,7,beak)
        elif index==14:
            for s in (-1,1):
                u=16+s*(7+x);disc(u,12+y,5,tan);disc(u,12+y,2,snow);disc(16+s*5,20,4,rust)
            rect(15,10,3,13,nose)
        else:
            for u in (9,14,19):
                line([(u-3+x,22),(u,16),(u+3-x,10)],nose)
            for u,r in ((9,5),(16,3),(22,4)):disc(u,16+y//2,r,rust)
            eye(23,15+y//2)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["bushdance."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["australia","woodland","wildlife",name],
        theme=["australia","woodland"], file=f"portable/bushdance/{name}.png",
        preview=f"portable/bushdance/{name}.png", version="0.1.0", style="pixel-art",
        source="source/bushdance.py", license="CC0-1.0", dependencies=[],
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
        foraging.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["bushdance."+name]["animations"]={"foraging":dict(file="portable/bushdance/foraging.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
foraging.save(out/"foraging.png")
atlas.save(out/"atlas.png")
(out/"bushdance.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Eucalyptus Woodland Wildlife Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"bushdance-v0.1.0-contact-sheet.png")

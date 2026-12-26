"""Draw sixteen skytaxi sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/skytaxi")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
signaling=Image.new('RGBA',(256,512))
for index, name in enumerate(["start","stop","left","right","approach","hold","depart","slow","fuel","weather","contact","altitude","horizon","heading","landing","distress"]):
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
        sea,blue,night,ice,warm,amber,hot,glow="#13bedb","#316493","#2a2452","#a8fffb","#ffedbd","#ffb64d","#fc4170","#b78fff"
        if index<8:
            rect(12,15,9,12,amber);rect(15,15,2,12,night)
            disc(16,11,4,warm);rect(12,10,9,3,night);rect(11,6,11,4,sea)
            for s in (-1,1):
                u,v=[
                    (8+x,11+y),(15+s*x,7+s*y),(7+x,14+s*y),
                    (24+x,14+s*y),(16+s*8,14+y),(16+s*10,20+s*y),
                    (16+s*8,7+y),(16+s*7,23+y)
                ][index]
                if index==0 and s==1:u,v=25,21
                if index in (2,3) and s==(1 if index==2 else -1):u,v=16+s*6,24
                if index in (4,5,6,7):u+=x//2
                line([(16+s*3,16),(u,v)],blue,3)
                disc(u,v,2,hot if index in (1,5) else ice)
            if index in (1,2,3):rect(14+x,20,2,4,hot)
        elif index==8:
            rect(5,15,22,10,night);rect(7,17,4+2*f,6,amber)
            poly([(10,12),(16+x,5),(22,12)],hot)
        elif index==9:
            disc(10+x,10+y,5,amber)
            oval(6,12,20,8,sea);disc(17,12,6,ice)
            for u in (9,15,21):rect(u,21+f%4,2,3,blue)
        elif index==10:
            rect(14,12,4,14,blue);disc(16,12,3,hot)
            for s in (-1,1):
                for j in range(2):
                    u=16+s*(6+4*j+x//2)
                    line([(u,8+y),(u+s,13),(u,18-y)],sea if j else glow)
        elif index==11:
            rect(9,4,14,24,night)
            for v in range(6,27,4):rect(11,v,6,2,ice)
            poly([(14,9+2*f),(25,5+2*f),(25,13+2*f)],amber)
        elif index==12:
            disc(16,16,12,night);disc(16,16,10,blue)
            poly([(6,16+y),(26,16-y),(21,24),(11,24)],amber)
            rect(12+x,15,9,2,warm)
        elif index==13:
            disc(16,16,12,night)
            for j in range(8):disc(*point(j*pi/4,10),1,ice)
            line([(16,16),point(a,10)],hot,3)
            rect(11,18,11,3,sea)
        elif index==14:
            rect(5,19,22,5,blue)
            for j in range(3):rect(7+j*7,21,3,1,ice)
            v=6+f
            rect(7,v,18,3,hot);rect(14,v-2,4,9,amber)
        else:
            poly([(5,25),(16,5),(27,25)],hot)
            star(16+x,17+y,5,warm,a)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["skytaxi."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["seaplane","terminal","signal",name],
        theme=["seaplane","terminal"], file=f"portable/skytaxi/{name}.png",
        preview=f"portable/skytaxi/{name}.png", version="0.1.0", style="pixel-art",
        source="source/skytaxi.py", license="CC0-1.0", dependencies=[],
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
        signaling.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["skytaxi."+name]["animations"]={"signaling":dict(file="portable/skytaxi/signaling.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
signaling.save(out/"signaling.png")
atlas.save(out/"atlas.png")
(out/"skytaxi.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",21)
pen.text((35,22),"Seaplane Flight Signals   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"skytaxi-v0.1.0-contact-sheet.png")

"""Draw sixteen formstep sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/formstep")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
training=Image.new('RGBA',(256,512))
for index, name in enumerate(["salute","balance","guard","block","stretch","stance","step","turn","bow","jump","pad","drum","focus","breathe","cooldown","rank"]):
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
        mat,blue,cloth,red,sash,skin,hair="#307568","#2e5c87","#ffefcb","#e64444","#e79d2d","#e79f73","#312039"
        if index<10:
            u,v=16,14
            arms=[[(10,18),(21+x,10+y)],[(6,12+y),(25,12-y)],[(10+x,10),(21,10+y)],[(7+x,8+y),(22,17)],[(11+x,6+y),(20+x,6+y)],[(8,14+x),(24,14+y)],[(9,16-x),(23,16+x)],[(10+x,18-y),(21-x,10+y)],[(10,21),(22,21)],[(6,9+y),(25,9+y)]][index]
            legs=[[(11,26),(21,26)],[(14,26),(23+x,18-y)],[(10,26),(23,26)],[(12,26),(21,26)],[(13,26),(19,26)],[(6+x,25),(26-x,25)],[(11+x,24+y),(21-x,24-y)],[(10-x,25),(21,25)],[(13,26),(20,26)],[(10-x,22+y),(20+x,22+y)]][index]
            if index==8:u+=x;v+=y//2+1
            if index==9:v+=y//2
            for j,s in enumerate((-1,1)):
                line([(16+s,18+y if index==9 else 18),legs[j]],blue,4)
                line([(u+s*2,v-1),arms[j]],mat,3)
                disc(*arms[j],2,sash if j else red)
            line([(16,18+y if index==9 else 18),(u,v-2)],mat,7)
            disc(u,v-6,4,hair);disc(u,v-5,3,skin)
            rect(u-2,v-5,4,1,hair);rect(12,16+y if index==9 else 16,9,3,red)
            if index==6:rect(14+y,19,2,2,sash)
        elif index==10:
            rect(7+x,7+y,16,20,red);disc(15+x,16+y,6,hair);disc(15+x,16+y,4,sash)
        elif index==11:
            oval(6,16,20,11,hair);rect(6,12,20,10,red);oval(6,8,20,10,sash)
            line([(11,11+y),(7+x,5)],hair,3)
        elif index==12:
            disc(16,16,12,mat);disc(16,16,8,cloth);disc(16+x,16+y,4,red)
        elif index==13:
            for j in range(4):
                t=j*pi/2+a*.25
                disc(*point(t,6+y),3,mat if j else red)
            disc(16,16,3,sash)
        elif index==14:
            rect(11,9,10,17,blue);rect(12,6,8,4,red)
            rect(13,11+f,6,13-f,cloth)
        else:
            for j in range(4):rect(6,6+5*j,20,4,(mat,red,sash,hair)[j])
            star(8+2*f,15+y,5,cloth)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["formstep."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["dojo","training","movement",name],
        theme=["dojo","training"], file=f"portable/formstep/{name}.png",
        preview=f"portable/formstep/{name}.png", version="0.1.0", style="pixel-art",
        source="source/formstep.py", license="CC0-1.0", dependencies=[],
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
        training.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["formstep."+name]["animations"]={"training":dict(file="portable/formstep/training.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
training.save(out/"training.png")
atlas.save(out/"atlas.png")
(out/"formstep.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",21)
pen.text((35,22),"Dojo Practice Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"formstep-v0.1.0-contact-sheet.png")

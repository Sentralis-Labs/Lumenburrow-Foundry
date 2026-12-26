"""Draw sixteen crowdcheer sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/crowdcheer")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
cheering=Image.new('RGBA',(256,512))
for index, name in enumerate(["confetti","cup","wreath","medal","podium","flag","clap","cheer","banner","flash","score","fireworks","toast","streamer","laurel","champion"]):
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
        cherry,pink,blue,teal,amber,gilt,white,navy="#a73654","#fa6189","#3562b2","#45d4c9","#f19538","#ffda55","#fff2d8","#282249"
        if index==0:
            for j in range(16):
                u=5+(j*7+f)%21;v=5+(j*9+f*2)%20
                rect(u,v,2+j%2,4-j%2,(pink,blue,gilt,teal)[j%4])
        elif index==1:
            rect(14,15,5,11,amber);rect(9,23,14,4,cherry)
            for u in (6,19):oval(u,9,8,9,amber)
            oval(9,7,14,14,gilt);star(16+x,12+y,4,white,a)
        elif index==2:
            for j in range(12):
                t=j*.45+a*.125
                disc(*point(t,10),2,teal if j%2 else blue)
            star(16,16,6,gilt,a,5)
        elif index==3:
            poly([(5,5),(13,5),(16+x,14),(20,5),(27,5),(16+x,20)],pink)
            disc(16+x,19+y,7,amber);disc(16+x,19+y,5,gilt);star(16+x,19+y,4,cherry)
        elif index==4:
            for j in range(3):
                v=(17+x,11+y,18-x)[j]
                rect(4+8*j,v,8,27-v,(blue,cherry,teal)[j])
                rect(6+8*j,v+2,4,2,white)
        elif index==5:
            rect(6,5,3,22,navy)
            for j in range(4):
                for k in range(3):
                    rect(9+4*j,8+k*4+round(2*sin(a+j)),4,4,navy if (j+k)%2 else pink)
        elif index==6:
            for s in (-1,1):
                u=16+s*(5+x)
                line([(16+s*9,25),(u,16+y)],cherry,4)
                oval(u-4,10+y,8,10,amber if s==1 else blue)
                for k in (-3,0,3):rect(u+k,8+y,2,6,amber)
        elif index==7:
            for j in range(3):
                u,v=7+j*9,13+round(3*sin(a+2*j))
                line([(u-4,v-2),(u,v+7),(u+4,v-2)],blue,2)
                rect(u-2,v+5,5,7,pink if j==1 else teal)
                disc(u,v,3,navy)
        elif index==8:
            for u in range(5,27):
                v=10+round(3*sin(a+u*.41))
                rect(u,v,1,13,cherry)
                rect(u,v+3,1,3,gilt)
        elif index==9:
            rect(6,13,20,13,navy);disc(16,19,5,blue)
            star(15+x,10+y,6,white,a,5);disc(15+x,10+y,3,gilt)
        elif index==10:
            rect(4,7,24,18,navy)
            for j in range(4):rect(7+j*5,11,3,10,gilt if j<1+f//2 else teal)
            rect(7+2*f,8,4,2,pink)
        elif index==11:
            for j in range(7):
                t=j*pi*2/7
                line([point(t,1+f),point(t,4+f)],pink if j%2 else amber)
                disc(*point(t,4+f),2,blue)
        elif index==12:
            for s in (-1,1):
                u=16+s*(6+x)
                rect(u-1,15,3,10,navy);rect(u-4,24,9,2,navy)
                oval(u-4,9+y,9,11,teal if s==1 else blue)
        elif index==13:
            for v in range(5,27):
                u=15+round(7*cos(a+.55*v))
                rect(u,v,4,1,pink if sin(a+.55*v)>0 else cherry)
        elif index==14:
            for s in (-1,1):
                line([(16,25),(16+s*9,17),(16+s*8,8+y)],blue)
                for j in range(3):disc(16+s*(6+j+x//2),20-j*6+y,3,teal)
        else:
            poly([(5,8+y),(12,14),(16+x,6),(21,14),(27,8-y),(23,24),(9,24)],amber)
            rect(9,21,15,4,gilt);disc(16+x,16,3,cherry)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["crowdcheer."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["stadium","tournament","celebration",name],
        theme=["stadium","tournament"], file=f"portable/crowdcheer/{name}.png",
        preview=f"portable/crowdcheer/{name}.png", version="0.1.0", style="pixel-art",
        source="source/crowdcheer.py", license="CC0-1.0", dependencies=[],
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
        cheering.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["crowdcheer."+name]["animations"]={"cheering":dict(file="portable/crowdcheer/cheering.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
cheering.save(out/"cheering.png")
atlas.save(out/"atlas.png")
(out/"crowdcheer.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",21)
pen.text((35,22),"Tournament Celebration Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"crowdcheer-v0.1.0-contact-sheet.png")

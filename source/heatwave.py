"""Draw sixteen heatwave sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/heatwave")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
venting=Image.new('RGBA',(256,512))
for index, name in enumerate(["smoker","sulphur","geyser","tremor","chimney","eruption","pillow","fault","caldera","brine","steam","crust","crystal","plume","spark","sediment"]):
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
        lava,rust,amber,hot,rock,slate,water,mist="#fc532f","#9c3543","#ffaa36","#fff6a9","#251938","#4e486c","#328dac","#8bf4df"
        def cone(u,v,r):
            poly([(u-r,26),(u-r//2,v),(u+r//2,v),(u+r,26)],rock)
            oval(u-r//2-1,v-2,r+2,5,lava)
            rect(u-r//2+1,v,r-2,2,amber)
        if index==0:
            for j in range(5):
                disc(15+round(4*cos(a+j)),9+3*j,6-j,slate if j%2 else rock)
            cone(16,17,10)
        elif index==1:
            for j in range(9):
                u=5+j*7%20;v=5+(j*3+f*2)%20
                rect(u,v,4,3,amber);rect(u,v,2,1,hot)
        elif index==2:
            for j in range(5):
                line([(16,24),(16+(j-2)*2,14),(16+4*(j-2)+x,8+y+j%2*3)],mist if j%2 else water,2)
            oval(5,22,22,4,water)
        elif index==3:
            for k in range(3):
                line([(4,10+k*6),(11,10+k*6),(14+x,6+y+k*6),(19,12+k*6),(27,10+k*6)],rust if k!=1 else lava)
        elif index==4:
            for u,h in ((9,16+x),(21,14-x),(15,9+y)):cone(u,h,6)
        elif index==5:
            for j in range(7):
                t=(f+j*3)%8
                disc(16+(j-3)*t//2,6+(t-3)**2,2,amber if j%2 else lava)
            cone(16,18,11)
        elif index==6:
            for u,v in ((16+x,11+y),(11-x,20),(20,20-y)):
                disc(u,v,6,rust);disc(u,v,4,rock);rect(u-3,v-2,4,1,lava)
        elif index==7:
            poly([(4,5),(18+x,5),(10,16+y),(17,20),(9+x,26),(4,26)],slate)
            line([(21+x,5),(13,16+y),(20,20),(12+x,26)],lava,3)
        elif index==8:
            for r,c in ((12,rock),(9,rust),(6,lava),(3,hot)):disc(16,16,r,c)
            disc(16+x*2,16+y*2,2,amber)
        elif index==9:
            oval(4,10,24,15,slate);oval(6,9,20,11,water)
            for u in (11,18):disc(u+x,13+y,3,mist)
        elif index==10:
            for j in range(3):
                for v in range(5,26):
                    rect(8+6*j+round(3*cos(a+v*.37+j)),v,3,1,mist if j==1 else water)
        elif index==11:
            disc(16,16,12,rust)
            for j in range(5):disc(*point(j*pi*.4+a,7),4,slate)
            disc(16,16,4,lava)
        elif index==12:
            for u,h in ((9,13+y),(16,7+x),(23,11-y)):
                poly([(u-4,25),(u,h),(u+4,25)],water);line([(u,h),(u,22)],mist)
        elif index==13:
            for j in range(6):
                u=14+round(4*sin(a+j*.71))
                disc(u,9+j*3,6-j,water if j%2 else mist)
                disc(u+1,9+j*3,6-j,slate)
        elif index==14:
            for j in range(5):star(*point(a+j*1.257,9),3,amber if j%2 else lava)
            star(16,16,6,rust,-a);star(16,16,4,hot,-a)
        else:
            for j in range(16):
                rect(5+j*8%21,5+(j*11+f*3)%20,2,2,slate if j%3 else rust)
            rect(5,26,22,2,rock)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["heatwave."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["geothermal","abyss","effects",name],
        theme=["geothermal","abyss"], file=f"portable/heatwave/{name}.png",
        preview=f"portable/heatwave/{name}.png", version="0.1.0", style="pixel-art",
        source="source/heatwave.py", license="CC0-1.0", dependencies=[],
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
        venting.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["heatwave."+name]["animations"]={"venting":dict(file="portable/heatwave/venting.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
venting.save(out/"venting.png")
atlas.save(out/"atlas.png")
(out/"heatwave.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",21)
pen.text((35,22),"Hydrothermal Vent Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"heatwave-v0.1.0-contact-sheet.png")

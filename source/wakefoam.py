"""Draw sixteen wakefoam sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/wakefoam")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
shore=Image.new('RGBA',(256,512))
for index, name in enumerate(["surge","breach","marker","plume","eddy","cascade","oars","ferry","spray","kelp","glint","drain","skiff","lighthouse","shoal","swell"]):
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
        deep,sky,ice,sea,foam,buoy,fir="#163652","#538eae","#73ded9","#147789","#eaffec","#ed513d","#304763"
        def waves(z,h=1):
            for j in range(2):
                for k in range(3,29):
                    b=z+round(h*sin(k*.45+a+j))+3*j
                    rect(k,b,1,3,sea if j else ice)
                    if (k+j*5+f)%9<4:rect(k,b,1,1,foam)
        if index==0:
            poly([(4,22),(4,10),(9,6),(14,8),(16,22)],deep)
            waves(16,2)
            for j in range(5):
                t=(j+f)%8
                oval(10+j*4,19-t*(7-t)//2,3,3,foam)
        elif index==1:
            h=14+y
            poly([(11,h+11),(11+x,h),(4+x,h-4),(5+x,h-7),(15+x,h-4),(24+x,h-7),(26+x,h-5),(19+x,h),(19,h+11)],deep)
            line([(6+x,h-5),(15+x,h-3),(23+x,h-5)],sky,1)
            waves(20)
        elif index==2:
            oval(9,14+y,14,9,buoy)
            rect(13,6+y,6,11,buoy)
            rect(13,10+y,6,3,foam)
            rect(14,5+y,4,3,sun if x>=0 else deep)
            waves(20)
        elif index==3:
            oval(5,17,22,12,deep)
            for s in (-1,1):
                line([(16,19),(16,13),(16+s*4,9+y),(16+s*(8+x),11+y)],ice,3)
                oval(15+s*(9+x),14+y,3,3,foam)
            waves(22)
        elif index==4:
            oval(3,6,26,20,sea)
            for j in range(2):
                line([(16+round((3+k/2)*cos(a+j*pi+k*.36)),16+round((2+k/3)*sin(a+j*pi+k*.36))) for k in range(16)],foam if j else ice)
        elif index==5:
            rect(5,5,22,20,fir)
            for k in range(10):
                rect(11+k,5,1,19,sea if k%3==0 else ice)
                rect(11+k,6+(k*k+2*f)%16,1,3,foam)
            waves(22)
        elif index==6:
            oval(11,3,10,26,wood)
            oval(13,7,6,18,soil)
            for s in (-1,1):
                line([(16,15),(16+s*10,16+y*2)],sun)
                oval(14+s*10,13+y*2,4,6,sky)
                rect(14+s*10,20+y*2,3+x//2,2,ice)
        elif index==7:
            rect(7,10+y,18,7,foam);rect(7,10+y,18,1,sky)
            for k in range(3):rect(9+k*5,11+y,3,3,deep)
            rect(11,6+y,4,5,buoy)
            poly([(3,16+y),(28,16+y),(23,22+y),(8,22+y)],deep)
            waves(21)
        elif index==8:
            for j in range(8):
                t=(f+j)%8
                oval(4+j*3,23-t*(7-t)*(1+j%3)//2,3,4,ice if j%2 else sky)
            waves(23)
        elif index==9:
            oval(6,22,21,6,fir)
            for j in range(4):
                line([(9+j*5+round(3*sin(k*.45+a+j)),24-k) for k in range(17-j%2*4)],sea if j%2 else sage,3)
        elif index==10:
            waves(14,3)
            for i,j in ((8,9),(17,13),(24,8)):
                r=3+round(2*sin(a+i))
                rect(i-r,j,r*2+1,1,foam);rect(i,j-r,1,r*2+1,sun)
        elif index==11:
            rect(4,4,24,20,fir);oval(7,6,18,18,deep)
            for j in range(5):
                t=14+(j+f)%6
                rect(10+2*j,t,3,25-t,ice if j%2 else sky)
            waves(23)
        elif index==12:
            line([(15,21),(15,5+y)],soil)
            poly([(16,6+y),(26+x,17+y),(16,17+y)],ice)
            poly([(4,18+y),(27,18+y),(21,23+y),(9,23+y)],wood)
            waves(21)
        elif index==13:
            poly([(8,26),(12,11),(20,11),(24,26)],foam)
            rect(10,17,12,4,buoy)
            rect(11,6,10,7,deep)
            poly([(16,10),(16+4*x,8+2*y),(16+4*x,13+2*y)],sun)
            rect(14,8,4,4,sun)
            waves(22)
        elif index==14:
            for j in range(3):
                u=10+j*3+round(4*sin(a+j));v=6+j*8+round(2*cos(a+j))
                oval(u,v,9,5,sky);rect(u+6,v+1,2,2,deep)
                poly([(u,v+2),(u-4,v),(u-4,v+4)],ice)
        else:
            for j in range(3):waves(6+7*j,2)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["wakefoam."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["fjord","marine","water",name],
        theme=["fjord","marine"], file=f"portable/wakefoam/{name}.png",
        preview=f"portable/wakefoam/{name}.png", version="0.1.0", style="pixel-art",
        source="source/wakefoam.py", license="CC0-1.0", dependencies=[],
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
        shore.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["wakefoam."+name]["animations"]={"shore":dict(file="portable/wakefoam/shore.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
shore.save(out/"shore.png")
atlas.save(out/"atlas.png")
(out/"wakefoam.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Fjord Waterline Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"wakefoam-v0.1.0-contact-sheet.png")

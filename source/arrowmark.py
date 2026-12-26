"""Draw sixteen arrowmark sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/arrowmark")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
scoring=Image.new('RGBA',(256,512))
for index, name in enumerate(["sight","bull","ring","wind","hit","miss","bonus","volley","streak","timer","boards","distance","pennant","perfect","points","victory"]):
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
        field,sky,base,hot,cream,amber,dusk="#337652","#45bbcb","#9d5234","#dd3250","#fff4ca","#ffb941","#292044"
        def target():
            for j,c in enumerate((base,cream,dusk,sky,hot,amber)):disc(16,16,12-2*j,c)
        if index==0:
            target()
            for d in (-1,1):
                rect(15+x,14+y+6*d,2,4,dusk);rect(14+x+6*d,15+y,4,2,dusk)
        elif index==1:
            target()
            star(16,16,9,cream,a,5);disc(16,16,4,hot)
        elif index==2:
            disc(16,16,12,field);disc(16,16,4+f,amber);disc(16,16,3+f,sky)
        elif index==3:
            rect(5,5,3,22,base)
            poly([(8,6),(26+x,10+y),(8,16)],hot)
            line([(10,22),(20+x,22),(22+x,19+y)],sky)
        elif index==4:
            target()
            line([(15,15),(22+x,9+y)],base,3)
            rect(20+x,7+y,5,4,field)
        elif index==5:
            disc(12,15,8,cream);disc(12,15,6,hot);disc(12,15,3,amber)
            line([(21+x//2,22),(25,8+f)],field)
        elif index==6:
            disc(16,16,10,base);disc(16,16,8,amber)
            rect(11,14,11,4,hot);rect(15,11,3,11,hot)
            star(*point(a,10),3,cream)
        elif index==7:
            for j in range(3):
                u=7+j*8;v=5+(f*2+j*3)%9
                line([(u,v),(u,24)],cream)
                poly([(u-3,v),(u+3,v),(u,v+5)],hot)
        elif index==8:
            for j in range(3):star(8+j*8,16+round(5*sin(a+j)),5,amber,a+j,5)
        elif index==9:
            disc(16,16,12,dusk);disc(16,16,10,cream)
            line([(16,16),point(a,9)],hot,3)
        elif index==10:
            rect(5,6,22,20,field)
            for j in range(3):
                rect(6,10+j*6,20,2,cream);disc(15+(x,y,-x)[j]*2,10+j*6,3,amber)
        elif index==11:
            rect(5,13,22,6,base)
            for j in range(6):rect(7+3*j,13,1,4,cream)
            rect(7+2*f,9,4,14,hot)
        elif index==12:
            line([(4,9),(16,13+y),(27,9)],base)
            poly([(8,11),(16+x,24+y),(23,11)],field)
            star(16+x,15+y,4,cream)
        elif index==13:
            target()
            line([(6,14+y),(14,21+y),(25,9+x)],field,4)
        elif index==14:
            for j in range(4):
                h=12+round(6*sin(a+j))
                rect(5+j*6,25-h,4,h,(hot,amber,field,sky)[j])
        else:
            oval(6,9,20,12,amber);rect(15,16,3,10,amber);rect(9,24,14,3,base)
            star(16+x,10+y,5,hot,a,5)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["arrowmark."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["archery","score","tournament",name],
        theme=["archery","score"], file=f"portable/arrowmark/{name}.png",
        preview=f"portable/arrowmark/{name}.png", version="0.1.0", style="pixel-art",
        source="source/arrowmark.py", license="CC0-1.0", dependencies=[],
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
        scoring.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["arrowmark."+name]["animations"]={"scoring":dict(file="portable/arrowmark/scoring.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
scoring.save(out/"scoring.png")
atlas.save(out/"atlas.png")
(out/"arrowmark.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",21)
pen.text((35,22),"Archery Scoring Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"arrowmark-v0.1.0-contact-sheet.png")

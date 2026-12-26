"""Draw sixteen quiltplay sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/quiltplay")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
sewing=Image.new('RGBA',(256,512))
for index, name in enumerate(["thread","wind","cut","weave","press","measure","pin","fold","knot","darn","hem","trim","embroider","stitch","patch","sew"]):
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
        thread,mint,wood,rouge,linen,walnut,turquoise,blue="#ffc256","#8bd0ad","#c07042","#a12d54","#fff4d9","#633347","#19736c","#46779e"
        def cloth():
            rect(5,6,22,20,turquoise);rect(7,8,18,16,mint)
        def needle(u,v):
            line([(u,v),(u+4,v-9)],blue,3);rect(u+3,v-8,2,2,linen)
        if index==0:
            needle(15+x,20+y)
            line([(4,24),(6,10),(19+x,12+y),(25,18)],rouge)
        elif index==1:
            rect(9,6,14,20,wood)
            rect(6,9,20,14,rouge)
            for j in range(4):
                v=10+(3*j+f)%12
                line([(6,v),(25,v-3)],thread)
            line([(19,18),(26,20+y)],rouge)
        elif index==2:
            for s in (-1,1):
                line([(16+s*7,22),(16,15),(16-s*(7+x),7+y)],blue,3)
                disc(16+s*7,22,5,rouge);disc(16+s*7,22,2,linen)
            disc(16,15,2,thread)
        elif index==3:
            for v in range(6,27,4):
                rect(4,v,24,3,wood)
                for u in range(5,26,5):
                    rect(u,v-1,3,5,mint if (u+v//4)%2 else turquoise)
            rect(5,5+f*2,22,4,rouge)
        elif index==4:
            rect(5,22,22,5,walnut);rect(14,6,4,10+y,blue)
            rect(6,14+y,20,4,wood);rect(9+x,5,15,3,rouge)
        elif index==5:
            rect(5,11,12+f,10,thread)
            for u in range(7,17+f,3):rect(u,12,1,5,walnut)
            disc(19+f,16,4,wood)
        elif index==6:
            oval(4,15,24,11,rouge)
            line([(16,21),(14+x,10+y)],blue);disc(14+x,10+y,4,thread)
        elif index==7:
            cloth();poly([(6,8),(7+f*2,8),(6,22)],linen)
            line([(8+f*2,9),(7,23)],blue)
        elif index==8:
            for s in (-1,1):
                u,v=16+s*(5+x),16+s*y
                disc(u,v,5,rouge);disc(u,v,3,thread)
            disc(16,16,4,walnut)
        elif index==9:
            cloth();disc(16,16,7,walnut)
            for j in range(f+1):line([(10,9+j*2),(22,11+j*2)],thread)
        elif index==10:
            cloth();rect(6,19,20,6,blue)
            for j in range(5):rect(7+4*j,20,2,1,linen)
            needle(7+2*f,21)
        elif index==11:
            cloth()
            for u in range(6,26):
                v=15+round(4*cos(u*.6+a))
                rect(u,v,1,7,rouge);rect(u,v,1,2,thread)
        elif index==12:
            disc(16,16,12,wood);disc(16,16,10,turquoise)
            for j in range(5):disc(*point(a+j*1.257,5),3,linen)
            disc(16,16,3,rouge)
        elif index==13:
            cloth()
            for j in range(f+1):line([(6+2*j,9),(9+2*j,20)],rouge)
            needle(7+2*f,21)
        elif index==14:
            cloth();rect(9+x,10+y,14,13,rouge)
            for j in range(3):rect(10+x+4*j,12+y,2,2,linen)
        else:
            rect(4,22,24,4,walnut);rect(20,9,6,14,blue)
            rect(6,6,20,7,blue);rect(9,12,2,7+y,walnut)
            disc(21,11,4,thread);disc(21+x,11+y,2,rouge)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["quiltplay."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["quilting","craft","needlework",name],
        theme=["quilting","craft"], file=f"portable/quiltplay/{name}.png",
        preview=f"portable/quiltplay/{name}.png", version="0.1.0", style="pixel-art",
        source="source/quiltplay.py", license="CC0-1.0", dependencies=[],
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
        sewing.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["quiltplay."+name]["animations"]={"sewing":dict(file="portable/quiltplay/sewing.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
sewing.save(out/"sewing.png")
atlas.save(out/"atlas.png")
(out/"quiltplay.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",21)
pen.text((35,22),"Quilting Workshop Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"quiltplay-v0.1.0-contact-sheet.png")

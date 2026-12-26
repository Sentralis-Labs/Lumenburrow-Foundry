"""Draw sixteen tallies sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/tallies")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
trading=Image.new('RGBA',(256,512))
for index, name in enumerate(["deposit","withdraw","exchange","balance","receipt","stamp","purse","lock","ledger","tally","abacus","dividend","fee","verify","interest","vault"]):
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
        metal,shine,edge,paper,oak,berry,jade,dark="#e89331","#ffeb87","#a15a38","#fff1c4","#6a3e39","#c23c47","#369774","#282239"
        def coin(u,v,r=5):
            disc(u,v,r,edge);disc(u,v-1,r-1,metal)
            rect(u-1,v-3,2,5,shine)
        if index in (0,1):
            rect(5,17,22,9,oak);rect(8,19,16,3,dark)
            coin(16+x,9+(f if index==0 else 7-f))
            for u in (6,25):
                s=1 if index==0 else -1
                poly([(u-3,10),(u+3,10),(u,10+4*s)],jade if s==1 else berry)
        elif index==2:
            for t in (a,a+pi):
                line([point(t+j*.2,10) for j in range(10)],jade)
                coin(*point(t,8))
            disc(*point(a,8),2,jade)
        elif index==3:
            rect(15,7,3,19,oak);rect(9,24,15,3,edge)
            line([(8,10+y),(24,10-y)],metal,3)
            for s in (-1,1):
                u,v=16+8*s,10-y*s
                line([(u-4,v+8),(u,v),(u+4,v+8)],edge)
                rect(u-4,v+8,9,3,metal)
            disc(16,10,3,shine);rect(15+x,4,2,2,metal)
        elif index in (4,8,13):
            rect(6,5,20,22,oak);rect(8,5,17,20,paper)
            for v in range(8,22,4):rect(10,v,11,2,edge)
            if index==4:
                rect(8,6+f*2,16,3,jade)
            elif index==8:
                rect(12,5,2,20,metal);line([(12+x,19+y),(20+x,9+y)],dark,3)
            else:line([(10,16+y),(15,21+y),(22+x,12+y)],jade,4)
        elif index==5:
            disc(16,21,7,berry);star(16,21,5,shine,a,5)
            rect(9,10+y,14,4,edge);disc(16,9+y,5,oak)
        elif index==6:
            coin(16+x,9+y,4)
            oval(5,13,22,14,jade);rect(8,12,16,4,oak)
            disc(16,14,3,metal);rect(10,19,3,4,paper)
        elif index==7:
            line([(10,15),(10,9+y),(15+x,6+y),(21,9+y),(21,13)],metal,3)
            rect(6,13,20,14,edge);rect(8,14,16,10,metal)
            disc(16,18,3,dark);rect(15,19,3,5,dark)
        elif index==9:
            rect(4,5,24,22,oak)
            for j in range(4):rect(7+5*j,9,2,13,paper)
            line([(6,21),(9+f*2,20-f*2)],metal,3)
        elif index==10:
            rect(4,6,24,20,edge);rect(6,8,20,16,dark)
            for j in range(3):
                v=10+j*5;rect(6,v,20,1,paper)
                for u in (12,17):disc(u+(x,y,-x)[j],v,2,metal if j!=1 else jade)
        elif index==11:
            for u,v in ((8,16+y),(16,9+x),(24,18-y)):coin(u,v)
            rect(8,24,17,3,jade)
        elif index==12:
            coin(13,13,9);disc(21+x,21+y,5,berry);rect(18+x,20+y,7,2,paper)
        elif index==14:
            for j,h in enumerate((6,10,14)):rect(6+7*j,26-h,5,h,jade)
            line([(5,16),(14,9),(18+x,11+y),(26,5)],shine)
            poly([(20,5),(27,4),(26,11)],metal)
        else:
            rect(4,4,24,24,oak);rect(6,6,20,20,edge)
            disc(16,16,9,dark)
            for j in range(3):line([(16,16),point(a+j*2*pi/3,8)],metal,3)
            disc(16,16,3,shine)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["tallies."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["banking","trade","medieval",name],
        theme=["banking","trade"], file=f"portable/tallies/{name}.png",
        preview=f"portable/tallies/{name}.png", version="0.1.0", style="pixel-art",
        source="source/tallies.py", license="CC0-1.0", dependencies=[],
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
        trading.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["tallies."+name]["animations"]={"trading":dict(file="portable/tallies/trading.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
trading.save(out/"trading.png")
atlas.save(out/"atlas.png")
(out/"tallies.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",21)
pen.text((35,22),"Counting House Transaction Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"tallies-v0.1.0-contact-sheet.png")

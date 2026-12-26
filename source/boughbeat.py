"""Draw sixteen boughbeat sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/boughbeat")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
move=Image.new('RGBA',(256,512))
for index, name in enumerate(["lemur","tarsier","gibbon","tamarin","toucan","parrot","quetzal","owl","gecko","frog","snake","turtle","moth","ant","spider","dragonfly"]):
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
        from math import cos,sin,pi
        a=f*pi/4
        x,y=round(3*cos(a)),round(3*sin(a))
        dark,russet,fur,gold,pearl,jade,fern,sky,fire="#282337","#aa492e","#767185","#ffbc45","#fff6cf","#137668","#93c845","#68ded7","#ed4951"
        def eyes(h,r=4):
            for k in (11,20):
                oval(k-r//2,h,r,r,dark)
                rect(k,h+1,1,1,pearl)
        if index<4:
            c=[fur,wood,cream,gold][index]
            if index==0:
                p=(17,22)
                for j in range(7):
                    q=(25+round(3*sin(j*.6+a)),23-3*j)
                    line([p,q],pearl if j%2 else dark,3)
                    p=q
            if index==2:
                rect(3,3,26,2,wood)
                for k in (5,26):line([(k,4),(16+x,17+y)],c,3)
            oval(10+x,13+y,12,12,c)
            if index==3:oval(5+x,5+y,22,18,russet)
            for k in (7,20):
                oval(k+x,7+y,5,6,c)
                rect(k+x+(1 if k==7 else -1),19+y,4,4,dark)
            oval(8+x,6+y,16,13,c)
            oval(10+x,9+y,12,10,pearl if index==0 else russet)
            for k in (12,19):
                r=6 if index==1 else 4
                oval(k+x-r//2,10+y,r,r,dark)
                rect(k+x,11+y,1,1,pearl)
            rect(14+x,15+y,4,2,dark)
        elif index<8:
            c=[dark,fire,jade,wood][index-4]
            if index==6:
                for k in (10,14):line([(15,16+y),(k+x,28)],jade,3)
            else:
                rect(4,23,24,3,wood)
                for foot in (12,16):line([(foot,17+y),(foot,23)],dark)
                y=min(y,1)
            oval(8,9+y,13,14,c)
            oval(10,5+y,13,12,c)
            if index==7:
                for s in (-1,1):poly([(16+7*s,4+y),(16+6*s,11+y),(16,9+y)],c)
                eyes(9+y,5)
                poly([(14,14+y),(18,14+y),(16,17+y)],gold)
            else:
                poly([(20,9+y),(28 if index==4 else 25,10+y),(27 if index==4 else 23,14+y),(20,13+y)],gold)
                rect(17,8+y,2,2,pearl)
            poly([(12,12+y),(5+x,18+y-x),(7,23+y),(16,17+y)],sky if index==6 else fern if index==5 else fur)
        elif index==8:
            for s in (-1,1):
                for j in (9,17):line([(16,j),(16+s*9,j+s*x),(16+s*10,j+s*x+2)],fern,3)
            line([(16,13),(16,23),(13+x,26),(7+x,26+y)],jade,3)
            oval(12,7,9,14,fern)
            oval(9,4,14,9,fern)
            eyes(6)
        elif index==9:
            for k in (5,20):oval(k,17+y,7,7,jade)
            oval(7,9+y,18,13,fern)
            for k in (9,18):oval(k,6+y,6,7,fern)
            eyes(8+y)
            line([(11,16+y),(16,17+y),(21,16+y)],jade)
            line([(16,17+y),(16+x*2,22+y)],fire)
        elif index==10:
            oval(4,17,23,10,jade)
            oval(8,14,17,9,fern)
            line([(11,17),(13+x,11+y)],jade,5)
            oval(8+x,6+y,14,8,fern)
            rect(13+x,13+y,2,5,fire)
            for k in (11,18):rect(k+x,8+y,2,2,dark)
        elif index==11:
            for s in (-1,1):
                for t in (-1,1):
                    line([(16,16),(15+8*s,16+7*t+s*x)],jade,4)
                    oval(13+8*s,13+7*t+s*x,5,6,fern)
            oval(12,3+y//2,8,8,fern)
            oval(7,7,18,19,jade)
            oval(10+x//2,10+y//2,12,13,fern)
            oval(13,13,6,7,jade)
        elif index==12 or index==15:
            for s in (-1,1):
                for k in (10,18):
                    p=16+s*(9+x)
                    poly([(16,15),(p,k+y-4),(p,k+y+3),(16,19)],sky if index==15 else gold if k==10 else fire)
                    rect(p-1,k+y,2,2,dark if index==15 else pearl)
            rect(14,6,4,21 if index==15 else 16,dark)
            oval(12,5,8,7,jade)
        else:
            for s in (-1,1):
                for k in range(4 if index==14 else 3):
                    j=8+5*k
                    line([(16,j),(16+8*s,j-2),(16+11*s+x//2,j+s*y+1)],dark)
            if index==14:
                oval(8,10,16,16,dark)
                poly([(16,10),(12+x,17),(16,22),(20+x,17)],fire)
            else:
                oval(11,17,10,11,russet)
                oval(12,11,8,8,dark)
                for s in (-1,1):line([(16,8),(16+s*6+x,3)],dark)
            oval(10,5,12,9,russet)
            eyes(7)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["boughbeat."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["rainforest","wildlife","canopy",name],
        theme=["rainforest","wildlife"], file=f"portable/boughbeat/{name}.png",
        preview=f"portable/boughbeat/{name}.png", version="0.1.0", style="pixel-art",
        source="source/boughbeat.py", license="CC0-1.0", dependencies=[],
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
        move.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["boughbeat."+name]["animations"]={"move":dict(file="portable/boughbeat/move.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
move.save(out/"move.png")
atlas.save(out/"atlas.png")
(out/"boughbeat.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Rainforest Wildlife Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"boughbeat-v0.1.0-contact-sheet.png")

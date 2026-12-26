"""Draw sixteen pitpulse sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pitpulse")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
play=Image.new('RGBA',(256,512))
for index, name in enumerate(["violin","cello","harp","bass","flute","clarinet","oboe","panpipes","trumpet","trombone","horn","tuba","snare","timpani","cymbal","triangle"]):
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
        iron,shine,gilt,brass,rose,ebony,ivory,oak="#79839b","#d9ecff","#ffda68","#d99138","#b63849","#262134","#fff6c6","#b96538"
        if index in (0,1,3):
            r=[6,8,0,7][index]
            c=rose if index==0 else oak
            oval(16-r,14,r*2,12,c)
            oval(18-r,9,r*2-4,9,c)
            rect(14,4,4,15,ebony)
            rect(12,3,8,3,c)
            rect(15,6,1,17,ivory)
            rect(13,19,6,2,brass)
            if index==1:rect(15,24,2,5,iron)
            if index==3:
                rect(10,22,12,4,brass)
                line([(4+x,16+y),(12+x,17+y)],ivory,3)
            else:
                line([(6+x,20+y),(25+x,12+y)],ivory)
                line([(6+x,18+y),(25+x,10+y)],brass)
                rect(4+x,17+y,4,5,ebony)
        elif index==2:
            poly([(5,5),(25,10),(8,27)],brass)
            poly([(8,8),(21,11),(10,23)],ebony)
            for j in range(4):
                line([(10+j*3,7+j),(10+j*3+(x if j==1 else 0),13),(10+j*3,23-j*3)],gilt)
            oval(11+x,10+y,5,5,ivory)
            rect(6,25,17,3,oak)
        elif index<7:
            c=[iron,ebony,oak][index-4]
            line([(7,25),(25,7)],c,5)
            if index==6:
                poly([(4,22),(10,28),(10,19)],c)
                line([(22,10),(28,4)],ivory,2)
                rect(19,9,4,3,iron)
                rect(9,18,5,3,iron)
            elif index==5:
                poly([(3,21),(11,29),(13,19)],c)
                line([(23,9),(27,5)],ebony,3)
            else:line([(20,5),(26,11)],shine,3)
            for j in range(4):
                k=11+3*j
                oval(k-1,30-k,3,3,shine)
            oval(15+x,12+y,5,5,gilt)
        elif index==7:
            for j in range(6):
                h=21-2*j
                rect(4+4*j,5,3,h,brass)
                rect(4+4*j,6,3,2,ebony)
            rect(4,13,23,3,rose)
            line([(16+x*2,3),(16+x*2,7+y)],shine)
        elif index==8 or index==9:
            rect(5,11,17,3,gilt)
            poly([(19,11),(27,6),(27,19),(19,14)],brass)
            if index==8:
                for j in range(3):
                    rect(9+4*j,8+round(2*sin(a+j)),2,13,gilt)
                rect(9,19,10,2,brass)
                rect(12+x,6+y,4,2,shine)
            else:
                line([(18,14),(22+x,14),(22+x,22+y),(6,22+y),(6,14)],gilt)
                rect(4,12,3,6,iron)
        elif index<12:
            oval(5,9,19,19,brass)
            oval(8,12,13,13,ebony)
            if index==10:
                poly([(17,15),(27,7),(28,20)],gilt)
                oval(10,14,9,9,brass)
            else:
                poly([(8,4),(23,4),(18,15),(12,15)],gilt)
                rect(14,12,4,13,brass)
            for j in range(3):rect(8+j*3,14+round(2*sin(a+j)),2,6,gilt)
            rect(19+x,19+y,3,3,shine)
        elif index<14:
            if index==12:
                rect(5,16,22,10,rose)
                for j in range(3):
                    line([(5+j*7,17),(8+j*7,25),(12+j*7,17)],gilt)
                rect(5,25,22,2,iron)
            else:
                oval(5,10,22,16,brass)
                for k in (9,21):rect(k,21,2,7,ebony)
            oval(5,12,22,8,ivory)
            for s in (-1,1):
                line([(16+s*11,4),(16+s*4+x,12+s*y)],oak)
                oval(14+s*4+x,10+s*y,4,4,iron)
        elif index==14:
            for s in (-1,1):
                k=16+s*(6+x)
                oval(k-3,6+s*y,7,20,gilt)
                oval(k-2+2*s,12+s*y,5,8,brass)
        else:
            line([(21,25),(5,25),(15,5),(27,25)],shine,3)
            line([(13+x,17+y),(26+x,10+y)],iron,3)
            rect(11+x,15+y,4,4,gilt)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["pitpulse."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["orchestra","instrument","performance",name],
        theme=["orchestra","instrument"], file=f"portable/pitpulse/{name}.png",
        preview=f"portable/pitpulse/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pitpulse.py", license="CC0-1.0", dependencies=[],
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
        play.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["pitpulse."+name]["animations"]={"play":dict(file="portable/pitpulse/play.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
play.save(out/"play.png")
atlas.save(out/"atlas.png")
(out/"pitpulse.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Orchestra Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pitpulse-v0.1.0-contact-sheet.png")

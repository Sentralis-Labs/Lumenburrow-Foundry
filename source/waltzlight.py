"""Draw sixteen waltzlight sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/waltzlight")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
gleaming=Image.new('RGBA',(256,512))
for index, name in enumerate(["sconce","chandelier","beacon","spot","prism","mirror","aura","veil","fan","mask","crown","wand","ribbon","confetti","rose","eclipse"]):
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
        dark,wine,ruby,pale,gilt,glass,sky,iris="#221b35","#771d44","#ea4260","#fff1c4","#f1a044","#619ccd","#9cfff9","#7664ab"
        def star(u,v,c=pale):
            rect(u-2,v,5,1,c);rect(u,v-2,1,5,c)
        def candle(u,v):
            rect(u-1,v,3,8,pale)
            oval(u-2,v-5,5,6,gilt);rect(u,v-4,1,4,pale)
        if index==0:
            rect(13,18,6,10,wine);rect(8,19,16,3,gilt);candle(16,12)
            star(16+x,9+y)
        elif index==1:
            rect(15,3,2,23,gilt)
            for k in (-1,0,1):
                candle(16+8*k,12+4*abs(k))
                rect(5,23,22,2,gilt)
                star(16+8*k+x//2,9+4*abs(k)+y//2)
        elif index==2:
            poly([(10,26),(16,6),(22,26)],iris);oval(10,7,12,12,glass)
            star(16+x,12+y)
        elif index==3:
            poly([(13,7),(18,7),(23+x,24),(9+x,24)],gilt)
            oval(9+x,21,15,6,pale);rect(11,4,10,6,dark);star(16+x,18+y)
        elif index==4:
            poly([(15,4),(24,16),(16,27),(7,16)],glass)
            poly([(15,4),(16,27),(7,16)],iris)
            star(17+x,14+y,sky)
        elif index==5:
            oval(6,3,20,26,gilt);oval(8,5,16,22,iris)
            line([(10,16+f),(20,7+f)],sky)
        elif index==6:
            for j in range(5):
                t=a+j*pi*.4
                star(16+round(10*cos(t)),16+round(10*sin(t)),sky if j==0 else iris)
        elif index==7:
            for k in range(6,26):
                h=9+round(3*sin(k*.44+a))
                rect(k,h,1,13,iris if k%4 else glass);rect(k,h+12,1,2,sky)
        elif index==8:
            for k in range(-3,4):
                t=k*(.276+x*.025)
                line([(16,25),(16+round(13*sin(t)),24-round(18*cos(t)))],ruby if k%2 else gilt,3)
            star(16+x,11+y)
        elif index==9:
            poly([(4,9),(16,14),(27,9),(24,20),(16,24),(7,20)],wine)
            for u in (8,18):oval(u,14,6,4,gilt)
            star(8+2*f,11+f%2)
        elif index==10:
            poly([(5,9),(12,15),(16,6),(20,15),(26,9),(23,23),(9,23)],gilt)
            oval(13,14,6,6,ruby);star(15+x,11+y)
        elif index==11:
            line([(8,26),(21,11)],gilt,3)
            star(21,10);star(17+x,9+y,sky)
        elif index==12:
            for k in range(4,27):
                h=14+round(7*sin(k*.35+a))
                rect(k,h,1,4,ruby);rect(k,h,1,1,pale)
        elif index==13:
            for k in range(15):
                rect(4+((7*k+f)%22),4+((k*13+3*f)%22),2,3,[gilt,sky,ruby][k%3])
        elif index==14:
            for j in range(5):
                t=a+j*pi*.4
                oval(11+round(6*cos(t)),11+round(6*sin(t)),10,10,ruby if j%2 else wine)
            oval(12,12,8,8,gilt)
        else:
            oval(5,5,22,22,gilt);oval(6+x,6+y,20,20,dark);star(16-x*3,16-y*3)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["waltzlight."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["ballroom","light","masquerade",name],
        theme=["ballroom","light"], file=f"portable/waltzlight/{name}.png",
        preview=f"portable/waltzlight/{name}.png", version="0.1.0", style="pixel-art",
        source="source/waltzlight.py", license="CC0-1.0", dependencies=[],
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
        gleaming.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["waltzlight."+name]["animations"]={"gleaming":dict(file="portable/waltzlight/gleaming.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
gleaming.save(out/"gleaming.png")
atlas.save(out/"atlas.png")
(out/"waltzlight.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Masquerade Light Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"waltzlight-v0.1.0-contact-sheet.png")

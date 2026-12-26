"""Draw sixteen wildcurse sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/wildcurse")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
enchant=Image.new('RGBA',(256,512))
for index, name in enumerate(["lance","bloom","seal","lantern","thorns","crow","charm","shroud","candle","roots","halo","bite","mirror","storm","sigil","eclipse"]):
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
        black,ash,moon,night,jade,hot,rose,tan="#211631","#a093a3","#fff6bb","#7752a0","#28ae99","#e52957","#ff8d93","#ecb047"
        def spark(u,v,r=2):
            line([(u-r,v),(u+r,v)],moon,1)
            line([(u,v-r),(u,v+r)],moon,1)
        def ring(r,c):
            pts=[(16+round(r*cos(j*pi/8)),16+round(r*sin(j*pi/8))) for j in range(17)]
            line(pts,c)
        if index==0:
            poly([(4,26),(12,12),(26,4),(18,19)],night)
            line([(5,26),(15+x,16+y),(26,4)],rose)
            spark(15+x,16+y,4)
        elif index==1:
            for j in range(5):
                u=round(7*cos(a+j*2*pi/5))
                v=round(7*sin(a+j*2*pi/5))
                line([(16,16),(16+u,16+v)],rose,4)
                oval(12+u,12+v,8,8,hot)
            oval(12,12,8,8,tan)
        elif index==2:
            ring(11,night)
            ring(8,ash)
            line([(16,7),(22,20),(10,20),(16,7)],hot)
            spark(16+3*x,16+3*y,3)
        elif index==3:
            rect(9+x,10+y,14,13,black)
            rect(12+x,12+y,8,9,tan)
            line([(8+x,10+y),(16+x,6+y),(24+x,10+y)],ash,3)
            rect(8+x,23+y,16,2,night)
            spark(16+x,16+y)
        elif index==4:
            pts=[(5+i*4,16+round(5*sin(i*1.3+a))) for i in range(6)]
            line(pts,jade,3)
            for i,(u,v) in enumerate(pts):
                poly([(u-1,v),(u+3,v-7*(-1)**i),(u+2,v)],hot)
        elif index==5:
            for s in (-1,1):
                poly([(16,14),(16+s*12,11+2*y),(16+s*8,19+x),(16,20)],night)
            oval(12,10,8,14,black)
            rect(16,12,2,2,hot)
        elif index==6:
            line([(6,4),(16,12),(25,4)],tan)
            poly([(16,9),(23,17),(16,26),(9,17)],hot)
            spark(16+x,17+y,3)
        elif index==7:
            for j in range(4):
                line([(k,10+j*4+round(3*sin(a+k*.33+j))) for k in range(4,28)],(ash,night,black,night)[j],3)
            for u in (11,19):rect(u,14+y,3,2,rose)
        elif index==8:
            rect(11,15,10,12,ash)
            rect(13,16,3,10,moon)
            poly([(11,14),(16+x,6+y),(21,14)],hot)
            oval(14,10,5,6,tan)
        elif index==9:
            for j in range(4):
                h=12+round(5*cos(a+j))
                u=6+j*6
                line([(16,26),(u,21),(u-2,h),(u+1,h-3)],jade,3)
                oval(u,h-4,4,4,hot)
        elif index==10:
            ring(9,tan)
            for j in range(5):
                spark(16+round(11*cos(a+j*2*pi/5)),16+round(11*sin(a+j*2*pi/5)))
        elif index==11:
            oval(4,7,24,19,hot)
            oval(6,10,20,13,black)
            for u in (8,18):poly([(u,10),(u+4,10),(u+2,16+y)],moon)
            rect(10+x,20,8,2,rose)
        elif index==12:
            oval(7,3,18,25,tan)
            oval(9,5,14,21,night)
            line([(11,17+y),(19,10+y)],moon,3)
            spark(16+x,18-y)
        elif index==13:
            for j in range(4):oval(4+5*j,6+(j%2)*2,9,7,night)
            line([(16,12),(12+x,17+y),(19+x,16+y),(13-x,26)],tan,3)
        elif index==14:
            for s in (-1,1):
                line([(16+9*s,7),(16+x,16+y),(16+9*s,25)],jade,3)
            ring(6,night)
            spark(16+x,16+y)
        else:
            oval(6,6,20,20,tan)
            oval(7+x,7+y,18,18,black)
            starx,stary=16-3*x,16-3*y
            rect(starx-1,stary-1,3,3,hot)
            spark(starx,stary,3)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["wildcurse."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["thornwood","gothic","magic",name],
        theme=["thornwood","gothic"], file=f"portable/wildcurse/{name}.png",
        preview=f"portable/wildcurse/{name}.png", version="0.1.0", style="pixel-art",
        source="source/wildcurse.py", license="CC0-1.0", dependencies=[],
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
        enchant.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["wildcurse."+name]["animations"]={"enchant":dict(file="portable/wildcurse/enchant.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
enchant.save(out/"enchant.png")
atlas.save(out/"atlas.png")
(out/"wildcurse.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Thornwood Spell Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"wildcurse-v0.1.0-contact-sheet.png")

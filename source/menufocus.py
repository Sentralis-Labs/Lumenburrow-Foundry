"""Draw sixteen menufocus sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/menufocus")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
focus=Image.new('RGBA',(256,512))
for index, name in enumerate(["play","profile","bag","quests","world","save","settings","audio","display","language","keybind","trophy","mailbox","journal","exit","loading"]):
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
        base,slate,snow,sky,gilt,orange,emerald="#14233a","#354663","#fff3d1","#5de7eb","#ffca57","#fc6660","#21ae90"
        rect(4,2,24,28,base)
        rect(2,4,28,24,base)
        rect(5,4,22,24,slate)
        rect(4,5,24,22,slate)
        if index==0:
            poly([(11+x,8),(23+x,16),(11+x,24)],gilt)
        elif index==1:
            oval(8,16,16,10,emerald)
            oval(10+x,7,12,12,snow)
            for u in (13,17):rect(u+x,12+y//2,2,2,base)
        elif index==2:
            rect(12,7,8,8,base)
            rect(14,9,4,5,slate)
            rect(7,12,18,12,orange)
            rect(8,12,16,5,gilt)
            rect(14+x,15,4,5,snow)
        elif index==3:
            rect(9,7,14,18,snow)
            for j in range(3):
                rect(11,10+j*5,2,2,emerald)
                rect(15,10+j*5,5,2,slate)
            line([(15+x,19+y),(18+x,22+y),(23+x,15+y)],orange)
        elif index==4:
            poly([(6,10),(13,7),(19,11),(25,7),(25,22),(19,25),(13,21),(6,24)],snow)
            rect(12,9,2,12,gilt)
            oval(13+x,8+y,8,8,orange)
            poly([(13+x,12+y),(20+x,12+y),(17+x,20+y)],orange)
            rect(16+x,10+y,2,3,base)
        elif index==5:
            rect(8,7,16,18,sky)
            rect(11,17,10,8,snow)
            rect(12,8,8,6,base)
            rect(15+x,9,2,4,gilt)
        elif index==6:
            for j in range(7):
                u=a+2*pi*j/7
                rect(14+round(8*cos(u)),14+round(8*sin(u)),4,4,snow)
            oval(9,9,14,14,snow)
            oval(13,13,6,6,base)
        elif index==7:
            rect(7,13,6,7,sky)
            poly([(10,14),(16,9),(16,23),(10,19)],sky)
            for j in range(3):
                h=4+round(3*sin(a+j))
                rect(18+j*3,16-h,2,2*h,gilt)
        elif index==8:
            rect(6,8,20,14,base)
            rect(8,10,16,10,emerald)
            line([(10+x,18),(16+x,11)],sky)
            rect(12,22,8,3,snow)
        elif index==9:
            oval(7,7,18,18,emerald)
            line([(16+x,8),(16+2*x,16),(16+x,24)],snow)
            rect(7,15,18,2,sky)
        elif index==10:
            rect(6,10,20,13,snow)
            for j in range(4):
                for k in range(2):rect(8+j*4,12+k*4,3,3,orange if j+4*k==f else slate)
            rect(11,20,10,2,sky)
        elif index==11:
            for u in (6,18):oval(u,9,8,8,orange)
            rect(11,8,10,9,gilt)
            rect(14,15,4,8,gilt)
            rect(10,22,12,3,orange)
            rect(13+x,9+y,3,4,snow)
        elif index==12:
            rect(7,11,18,13,snow)
            line([(8,12),(16,18),(24,12)],orange)
            oval(18+x,8+y,6,6,orange)
        elif index==13:
            for u in (7,17):rect(u,8,8,16,snow)
            for v in (11,15,19):rect(8,v,5,2,slate)
            poly([(15,8),(18+x,6+y),(19+x,21+y),(15,24)],gilt)
        elif index==14:
            rect(8,7,11,18,orange)
            rect(11,9,8,14,base)
            line([(12+x,16),(22+x,16)],gilt,3)
            line([(18+x,11),(23+x,16),(18+x,21)],gilt,3)
        else:
            for j in range(8):
                u=a+j*pi/4
                rect(14+round(8*cos(u)),14+round(8*sin(u)),4,4,gilt if j==0 else sky if j<4 else emerald)
        rect(4+round(f*19/7),27,3,2,gilt)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["menufocus."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["interface","menu","controls",name],
        theme=["interface","menu"], file=f"portable/menufocus/{name}.png",
        preview=f"portable/menufocus/{name}.png", version="0.1.0", style="pixel-art",
        source="source/menufocus.py", license="CC0-1.0", dependencies=[],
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
        focus.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["menufocus."+name]["animations"]={"focus":dict(file="portable/menufocus/focus.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
focus.save(out/"focus.png")
atlas.save(out/"atlas.png")
(out/"menufocus.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Adventure Menu Focus Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"menufocus-v0.1.0-contact-sheet.png")

"""Draw sixteen seahex sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/seahex")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
cast=Image.new('RGBA',(256,512))
for index, name in enumerate(["compass","tide","whirl","kraken","coin","key","idol","doubloon","map","bottle","marker","torch","sail","cannon","helm","curse"]):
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
        navy,foam,gilt,water,mint,punch,stone="#26213c","#fff2cd","#ffb830","#14779b","#62eee1","#f04262","#73509b"
        def star(cx,cy,r,c):
            line([(cx-r,cy),(cx+r,cy)],c,1)
            line([(cx,cy-r),(cx,cy+r)],c,1)
        def sea():
            for j in range(3):
                line([(k,20+3*j+round(2*sin(k*.41+a+j))) for k in range(3,29)],(foam,mint,water)[j])
        if index==0:
            oval(4,4,24,24,gilt)
            oval(6,6,20,20,navy)
            for s in (-1,1):
                poly([(16+s*y,16-s*x),(16-s*y,16+s*x),(16+s*x*3,16+s*y*3)],punch if s>0 else foam)
        elif index==1:
            oval(11+x,5+y,9,9,gilt)
            sea()
        elif index==2:
            pts=[]
            for k in range(48):
                r=1+k*.24
                pts.append((16+round(r*cos(a+k*.32)),16+round(r*sin(a+k*.32))))
            line(pts,water,4)
            line(pts,mint)
        elif index==3:
            line([(7,22),(12+x,14),(19+x,8+y),(24+x,13+y)],stone,6)
            for j in range(3):rect(10+x+j*3,15-j*2,2,2,foam)
            sea()
        elif index==4:
            for i in range(4):
                z=(i*5+f*3)%20
                oval(3+i*6,3+z,6,7,gilt)
                rect(5+i*6,4+z,2,4,foam)
        elif index==5:
            line([(8+x,23+y),(21+x,10+y)],gilt,3)
            line([(10+x,21+y),(14+x,25+y)],gilt,3)
            oval(16+x,5+y,11,11,gilt)
            oval(19+x,8+y,5,5,navy)
            star(19-x,10-y,3,foam)
        elif index==6:
            rect(7,23,18,5,navy)
            rect(10,8+y,12,13,gilt)
            for k in (12,18):rect(k,12+y,3,4,punch)
            poly([(16+x,2),(13,8+y),(19,8+y)],mint)
        elif index==7:
            r=3+abs(x)*2
            oval(16-r,6+y,r*2,19,gilt)
            rect(14,11+y,4,9,wood)
            star(19+x,7-y,3,foam)
        elif index==8:
            rect(4,6,24,20,cream)
            oval(6,9,9,9,teal)
            for j in range(f+1):rect(6+j*2,10+j//2,2,2,navy)
            line([(19,15),(25,21)],punch)
            line([(25,15),(19,21)],punch)
        elif index==9:
            oval(9+x,10+y,12,16,water)
            rect(12+x,6+y,6,6,mint)
            rect(12+x,5+y,6,3,wood)
            rect(13+x,13+y,4,8,cream)
            sea()
        elif index==10:
            line([(16,22),(16+x,9+y)],navy,3)
            poly([(16+x,8+y),(25+x,13+y),(16+x,15+y)],punch)
            sea()
        elif index==11:
            rect(13,15,6,13,wood)
            oval(9,11,14,9,punch)
            poly([(10,17),(14+x,4+y),(17,12),(21,9+y),(19,18)],gilt)
            star(11-x,9-y,2,foam)
        elif index==12:
            rect(14,4,2,19,wood)
            poly([(16,4),(24+x,13+y),(26,18),(16,18)],foam)
            rect(6,19,20,5,wood)
            sea()
        elif index==13:
            line([(6,19),(15,13)],navy,8)
            oval(4,18,10,10,wood)
            star(19+x,10+y,4,gilt)
            oval(22+x,4+y,5,5,navy)
        elif index==14:
            oval(6,6,20,20,wood)
            oval(9,9,14,14,navy)
            for j in range(6):
                t=a*.166667+j*pi/3
                line([(16,16),(16+round(12*cos(t)),16+round(12*sin(t)))],gilt)
            rect(14,14,4,4,foam)
        else:
            oval(7,6+y,18,14,stone)
            rect(11,16+y,10,6,mint)
            for k in (10,18):oval(k,10+y,5,5,navy)
            for k in (8,22):star(k+x,22-y,3,mint)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["seahex."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["ocean","pirate","effects",name],
        theme=["ocean","pirate"], file=f"portable/seahex/{name}.png",
        preview=f"portable/seahex/{name}.png", version="0.1.0", style="pixel-art",
        source="source/seahex.py", license="CC0-1.0", dependencies=[],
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
        cast.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["seahex."+name]["animations"]={"cast":dict(file="portable/seahex/cast.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
cast.save(out/"cast.png")
atlas.save(out/"atlas.png")
(out/"seahex.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Pirate Treasure Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"seahex-v0.1.0-contact-sheet.png")

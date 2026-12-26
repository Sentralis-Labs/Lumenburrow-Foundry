"""Draw sixteen sodafizz sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/sodafizz")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
fizzing=Image.new('RGBA',(256,512))
for index, name in enumerate(["bubbles","pour","straw","whip","cherry","sprinkles","syrup","scoop","stack","wafer","spin","blend","bell","receipt","neon","sparkle"]):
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
        mint,cream,pink,cola,red,steel,ice,gold="#60e9d4","#fff5bb","#ee6099","#682f40","#dc3043","#293d68","#259db4","#ffac43"
        def cup():
            poly([(6,12),(26,12),(23,27),(9,27)],ice)
            rect(6,12,21,4,mint);rect(11,20,10,3,cream)
        def pile():
            cup()
            oval(7,7,18,10,pink);oval(10,7,7,4,cream)
        def glint(u,v):
            rect(u-2,v,5,1,cream);rect(u,v-2,1,5,cream)
        if index==0:
            cup()
            for j in range(5):
                u,v=8+3*j,4+(f*2+5*j)%13
                oval(u,v,5,5,ice);oval(u+1,v+1,3,3,mint)
        elif index==1:
            cup()
            rect(9,4,14,4,steel);rect(14,7,4,8,cola)
            for j in range(4):oval(7+5*j,9+(f+3*j)%8,4,4,gold)
        elif index==2:
            line([(14,17),(20+x,6+y),(25+x,6+y)],red,3);cup()
        elif index==3:
            cup()
            for j in range(4):oval(6+j*2+round(2*cos(a+j)),12-3*j,19-j*4,6,cream if j%2 else pink)
            rect(14+x,4+y,3,2,red)
        elif index==4:
            pile();oval(11+x,4+f,7,7,red);rect(15+x,2+f,2,4,steel)
        elif index==5:
            pile()
            for k in range(6):rect(7+k*3,4+(k*7+f*2)%11,2,3,[gold,mint,cream][k%3])
        elif index==6:
            pile()
            for k in range(6):rect(8+k*3,9,3,4+round(3*sin(a+k)),cola)
            oval(9,7,14,5,cola)
        elif index==7:
            cup();line([(17+x,11+y),(25+x,5+y)],steel,3)
            oval(8+x,7+y,12,11,gold);oval(7+x,5+y,14,10,pink);oval(8+x,6+y,12,8,cream)
        elif index==8:
            poly([(7,15),(24,15),(16,28)],gold)
            for j in range(3):oval(8+round(3*cos(a+j)),12-5*j,15,8,[cola,mint,pink][j])
        elif index==9:
            for s in (-1,1):line([(16,19),(16+s*7+x,7+y)],gold,4)
            cup();oval(7,10,18,7,pink)
        elif index==10:
            for j in range(6):
                t=a+j*pi/3
                oval(11+round(8*cos(t)),11+round(8*sin(t)),9,9,pink if j%2 else cream)
            oval(11,11,9,9,red)
        elif index==11:
            rect(7,6,18,15,ice);rect(6,4,20,3,steel);rect(6,20,20,7,steel)
            for k in range(5):rect(9+k*3,12+round(3*sin(a+k)),3,4,mint)
            rect(11+f,22,3,3,red)
        elif index==12:
            oval(6+x,10,20,16,gold);rect(4,21,24,4,steel);rect(14+x,7+y,4,6,red);glint(12+x,13+y)
        elif index==13:
            rect(6,7,20,8,steel);rect(8,8,16,12+f,ice);rect(9,9,14,10+f,cream)
            for k in range(3):rect(11,11+k*3+f,9-2*k,1,steel)
        elif index==14:
            rect(3,7,26,18,steel)
            for k in range(8):rect(5+k*3,9,2,2,cream if f==k else pink)
            poly([(11,15),(21,15),(16,23)],gold);oval(11,11,11,6,mint)
        else:
            pile();glint(10+x,8+y);glint(23-x,11-y)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["sodafizz."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["dessert","soda","parlor",name],
        theme=["dessert","soda"], file=f"portable/sodafizz/{name}.png",
        preview=f"portable/sodafizz/{name}.png", version="0.1.0", style="pixel-art",
        source="source/sodafizz.py", license="CC0-1.0", dependencies=[],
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
        fizzing.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["sodafizz."+name]["animations"]={"fizzing":dict(file="portable/sodafizz/fizzing.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
fizzing.save(out/"fizzing.png")
atlas.save(out/"atlas.png")
(out/"sodafizz.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Ice Cream Parlor Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"sodafizz-v0.1.0-contact-sheet.png")

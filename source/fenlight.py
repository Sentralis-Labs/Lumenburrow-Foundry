"""Draw sixteen fenlight sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/fenlight")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
marsh=Image.new('RGBA',(256,512))
for index, name in enumerate(["frog","tadpole","ripple","cattail","lily","gnat","heron","willow","glow","rain","moon","mist","fish","snail","dragonfly","wisp"]):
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
        water,deep,moon,leaf,reed,glow,petal,dusk="#287495","#183667","#cefffa","#8bc859","#217152","#ffd362","#f49adb","#785fa5"
        def lake():
            for j in range(2):
                for k in range(4):
                    rect(3+6*k+round(sin(a+j+k)),23+j*3,5,2,water if j else deep)
        def spark(u,v,r):
            rect(u-r,v,2*r+1,1,glow);rect(u,v-r,1,2*r+1,moon)
        if index==0:
            lake()
            h=11+y
            for u in (8,19):
                oval(u,h-3,6,7,leaf);rect(u+2,h-2,2,3,deep)
            oval(6,h,21,11,reed);oval(8,h,16,8,leaf)
            for u in (10,20):rect(u,h-2,3,3,deep)
            oval(11,h+5,10,6+x,moon)
        elif index==1:
            line([(4+j,16+round(4*sin(j*.5+a))) for j in range(16)]+[(20,16+y)],dusk,3)
            oval(16,10+y,12,11,deep);rect(23,13+y,2,2,moon)
        elif index==2:
            for j in (0,4):
                k=(f+j)%8
                draw.ellipse((12-k,17-k//2,19+k,20+k//2),outline=water if k>4 else moon,width=2)
            oval(14,4+f*2,4,5,moon)
        elif index==3:
            for j in range(3):
                k=8+j*7;u=k+round(3*sin(a+j))
                line([(k,26),(u,10+j*2)],reed,2)
                oval(u-2,5+j*2,4,10,wood)
            lake()
        elif index==4:
            oval(3,16,26,10,reed)
            for s in (-1,1):
                poly([(16,21),(16+s*(8+x),10+y),(16+s*3,13)],petal)
            oval(13,8+y,6,12,moon);oval(12,16,8,5,glow)
        elif index==5:
            for j in range(6):
                b=a+j*1.047
                u=16+round((6+j)*cos(b));v=16+round(8*sin(2*b+j))
                oval(u-2,v-2,5,5,reed)
                spark(u,v,1+j%2)
        elif index==6:
            lake()
            line([(11,24),(12,15),(19,11),(16+x,6+y),(22+x,6+y)],water,5)
            line([(11,24),(12,15),(19,11),(16+x,6+y),(22+x,6+y)],moon,3)
            rect(21+x,7+y,6,2,glow);oval(5,12,13,7,dusk)
        elif index==7:
            line([(6,28),(8,11),(18,6),(26,9)],wood,4)
            for j in range(5):
                u=8+j*4
                line([(u,8),(u+round(3*sin(a+j)),15+j%3*4)],reed,3)
                oval(u-3,6+j%2,6,6,leaf)
        elif index==8:
            oval(7+2*x,8+2*y,17,16,reed)
            oval(10+2*x,11+2*y,11,10,leaf)
            spark(15+2*x,16+2*y,4)
        elif index==9:
            for j in range(6):
                h=4+(f*3+j*5)%18
                line([(6+j*4,h),(4+j*4,h+4)],moon)
            lake()
        elif index==10:
            oval(8,4,16,15,moon);oval(13,3,13,12,deep)
            for j in range(4):
                rect(10+j+round(3*cos(a+j)),20+j*2,13-j*2,1,moon if j%2 else water)
        elif index==11:
            for j in range(3):
                u=7+round(4*cos(a+j*2));v=10+6*j
                rect(u,v,19,3,dusk)
                oval(u+1,v-3,8,6,dusk);oval(u+6,v-4,9,7,dusk)
                rect(u+4,v,8,1,moon)
        elif index==12:
            lake()
            h=10+y*2
            oval(9+x,h,16,8,glow);rect(19+x,h+2,2,2,deep)
            poly([(11+x,h+4),(6+x,h-y),(6+x,h+7-y)],petal)
        elif index==13:
            oval(5,20,22,6,leaf);oval(6,8,16,15,dusk)
            line([(12,14),(14,13),(17,16),(13,19),(10,17)],moon)
            for j in range(2):
                line([(23,23),(21+4*j+x,13+y)],reed)
                rect(20+4*j+x,12+y,3,3,glow)
        elif index==14:
            for s in (-1,1):
                for t in (-1,1):
                    poly([(16,15+y),(16+s*(9+x),15+t*6+y),(16+s*7,15+t*2+y)],dusk)
            rect(15,9+y,3,17,water);oval(12,6+y,8,6,glow)
        else:
            for j in range(6):
                u=10+round(6*cos(a+j*.5));v=5+j*3
                oval(u,v,3+j,4+j,moon if j>3 else water)
            spark(14+round(6*cos(a+2.5)),23,3)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["fenlight."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["marsh","wetland","fen",name],
        theme=["marsh","wetland"], file=f"portable/fenlight/{name}.png",
        preview=f"portable/fenlight/{name}.png", version="0.1.0", style="pixel-art",
        source="source/fenlight.py", license="CC0-1.0", dependencies=[],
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
        marsh.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["fenlight."+name]["animations"]={"marsh":dict(file="portable/fenlight/marsh.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
marsh.save(out/"marsh.png")
atlas.save(out/"atlas.png")
(out/"fenlight.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Moonlit Fen Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"fenlight-v0.1.0-contact-sheet.png")

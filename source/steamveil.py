"""Draw sixteen steamveil sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/steamveil")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
venting=Image.new('RGBA',(256,512))
for index, name in enumerate(["bubble","hiss","jet","ripple","mineral","splash","haze","ember","mud","boil","mist","drip","plume","sulfur","vortex","spark"]):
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
        deep,water,mint,foam,fire,gold,earth="#204462","#18a7ab","#78ece3","#fff7cc","#eb4a30","#ffb335","#a8563b"
        def pool():
            oval(3,19,26,9,deep)
            oval(4,18,24,8,water)
            oval(7,20,18,4,mint)
        def puff(u,v,r,c):
            oval(u-r,v-r,2*r+1,2*r+1,c)
            rect(u-r+1,v-r+1,2,2,foam)
        def star(u,v,r,c):
            line([(u-r,v),(u+r,v)],c,1)
            line([(u,v-r),(u,v+r)],c,1)
        if index==0:
            pool()
            for j in range(3):
                h=(f+3*j)%8
                puff(8+8*j,21-2*h,2+h//3,water)
        elif index==1:
            poly([(5,26),(12,19),(20,19),(27,26)],earth)
            rect(11,19,10,3,gold)
            for j in range(3):
                line([(10+j*5+round(2*sin(z*.44+a+j)),z) for z in range(4+j,19)],(mint,foam,water)[j])
        elif index==2:
            pool()
            line([(15,21),(15+x,11),(16+2*x,7+y)],deep,6)
            line([(16,21),(16+x,11),(17+2*x,7+y)],mint,3)
            for s in (-1,1):puff(16+s*9,10+s*y,2,water)
        elif index==3:
            for j in range(2):
                r=4+(f+4*j)%8
                oval(16-r,16-r//2,2*r,r,mint)
                oval(18-r,17-r//2,2*r-4,r-2,deep)
            rect(15+x,14+y,3,3,foam)
        elif index==4:
            for j in range(4):
                h=12+round(6*cos(a+j))
                u=6+6*j
                poly([(u-3,26),(u-2,29-h),(u,26-h),(u+3,30-h),(u+2,26)],gold if j%2 else earth)
                rect(u,30-h,1,h-5,foam)
        elif index==5:
            pool()
            for j in range(5):
                t=(f+j)%8
                puff(6+5*j,20-round(13*sin(t*pi/8)),2,water)
        elif index==6:
            for j in range(5):
                line([(i,j*4+7+round(2*sin(a+i*.46+j))) for i in range(4,28)],(gold,earth,mint,water,deep)[j],1)
        elif index==7:
            for j in range(6):
                t=(f+3*j)%8
                rect(5+4*j,24-t*3,3,3,gold if t<4 else fire)
            poly([(5,27),(16+x,15+y),(26,27)],earth)
        elif index==8:
            oval(3,18,26,9,earth)
            for j in range(3):
                r=(f+3*j)%8
                oval(5+7*j,20-r,7,r+3,earth)
                rect(6+7*j,20-r,4,2,gold)
        elif index==9:
            pool()
            for j in range(6):
                t=a+pi*j/3
                puff(16+round(9*cos(t)),16+round(6*sin(t)),2+j%2,mint if j else gold)
        elif index==10:
            for j in range(4):
                u=7+5*j+round(2*sin(a+j))
                v=13+round(4*cos(a+j))
                puff(u,v,4+(j%2),water if j%2 else mint)
            line([(6+x,22),(24+x,22)],foam)
        elif index==11:
            pool()
            oval(13,3+f*2,6,7,water)
            rect(14,4+f*2,2,2,foam)
        elif index==12:
            rect(12,17,8,10,earth)
            for j in range(4):
                puff(16+round(j*2*sin(a+j)),18-j*3,2+j,foam if j==1 else mint)
        elif index==13:
            poly([(4,26),(13,9),(19,16),(25,12),(28,26)],earth)
            for j in range(4):star(7+j*6,13+round(6*cos(a+j)),2,gold)
        elif index==14:
            line([(16+round(.241*k*cos(a+.33*k)),16+round(.241*k*sin(a+.33*k))) for k in range(47)],water,4)
            puff(16+3*x,16+3*y,2,mint)
        else:
            for j in range(3):
                t=a+j*2*pi/3
                star(16+round(8*cos(t)),16+round(8*sin(t)),4 if j==0 else 2,(deep,water,gold)[j])
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["steamveil."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["geothermal","spring","effects",name],
        theme=["geothermal","spring"], file=f"portable/steamveil/{name}.png",
        preview=f"portable/steamveil/{name}.png", version="0.1.0", style="pixel-art",
        source="source/steamveil.py", license="CC0-1.0", dependencies=[],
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
        venting.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["steamveil."+name]["animations"]={"venting":dict(file="portable/steamveil/venting.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
venting.save(out/"venting.png")
atlas.save(out/"atlas.png")
(out/"steamveil.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Geothermal Spring Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"steamveil-v0.1.0-contact-sheet.png")

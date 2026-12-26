"""Draw sixteen springtask sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/springtask")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
operate=Image.new('RGBA',(256,512))
for index, name in enumerate(["vice","press","saw","drill","belt","wheel","spring","fan","cam","rack","pump","rivet","forge","crane","latch","mill"]):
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
        metal,iron,steel,hot,brass,cold,ivory="#a0a2b7","#604868","#575875","#f25435","#ffa639","#4fb9b2","#fff3c9"
        def bearing(i,j,r,t,c):
            oval(i-r,j-r,2*r+1,2*r+1,iron)
            oval(i-r+2,j-r+2,2*r-3,2*r-3,c)
            line([(i,j),(i+round((r-1)*cos(t)),j+round((r-1)*sin(t)))],ivory)
            rect(i-1,j-1,3,3,steel)
        def base():
            rect(4,23,24,5,steel)
            rect(5,24,22,2,brass)
        if index==0:
            base()
            rect(6,10,5,14,iron)
            rect(18+x,10,5,14,iron)
            rect(10,18,17,3,metal)
            rect(25,14+y,2,10,brass)
        elif index==1:
            base()
            for k in (5,24):rect(k,6,3,18,iron)
            rect(4,4,24,4,steel)
            rect(14,7,4,9+y,brass)
            rect(9,14+y,14,4,iron)
            rect(10+x,21,11,3,hot)
        elif index==2:
            for j in range(10):
                b=a+j*pi/5
                rect(14+round(11*cos(b)),14+round(11*sin(b)),4,4,metal)
            bearing(16,16,11,a,steel)
        elif index==3:
            base()
            rect(5,4,4,20,iron)
            rect(6,4,18,4,metal)
            rect(15,7,7,7+y,brass)
            line([(18,13+y),(18,20+y)],iron,3)
            rect(17+x,15+y,2,2,ivory)
        elif index==4:
            rect(7,12,18,11,steel)
            for j in range(5):rect(5+(j*4+f)%21,10,3,2,brass)
            for k in (8,23):bearing(k,17,6,a,metal)
        elif index==5:
            bearing(16,16,12,a,brass)
            for k in range(4):
                b=a+k*pi/2
                oval(14+round(6*cos(b)),14+round(6*sin(b)),4,4,iron)
        elif index==6:
            base()
            h=8+y
            for k in range(5):
                j=h+round(k*(23-h)/5)
                line([(10,j),(22,j+2),(10,h+round((k+1)*(23-h)/5))],steel,1)
            rect(8,h-2,16,4,brass)
            rect(14+x,h-4,3,2,iron)
        elif index==7:
            oval(3,3,26,26,steel)
            for j in range(3):
                b=a+j*2*pi/3
                line([(16,16),(16+round(9*cos(b)),16+round(9*sin(b)))],cold,5)
            rect(14+x,14+y,4,4,ivory)
        elif index==8:
            base()
            rect(14,3,4,13+y,iron)
            oval(8+x,8+y,16,15,brass)
            oval(13,13,6,6,steel)
        elif index==9:
            bearing(16,11,8,a,brass)
            rect(3,21,26,5,steel)
            for j in range(5):rect(3+(j*5+f)%24,18,3,4,iron)
        elif index==10:
            base()
            rect(10,12,11,11,cold)
            rect(14,6+y,3,10,metal)
            line([(6,7+y),(25,7-y)],brass,3)
            line([(19,13),(24+x,14),(24+x,16+y)],metal)
            rect(22+x,15+y,4,6,metal)
        elif index==11:
            base()
            rect(7,19,18,4,iron)
            rect(14,15,4,6,metal)
            line([(15+x,10+y),(26,6+y)],wood,3)
            rect(10+x,7+y,10,7,steel)
        elif index==12:
            base()
            rect(6,11,20,13,iron)
            rect(9,14,14,9,hot)
            poly([(10,22),(12+x,10+y),(16,17),(19-x,12-y),(22,22)],brass)
            rect(14+x,17+y,3,4,ivory)
        elif index==13:
            base()
            rect(5,5,4,18,steel)
            rect(4,4,23,4,iron)
            rect(19+x,6,2,11+y,metal)
            rect(14+x,15+y,12,7,brass)
        elif index==14:
            rect(5,6,22,20,steel)
            rect(7,8,18,16,iron)
            rect(8+x,14,15,5,brass)
            rect(13+x,10+y,5,7,ivory)
        else:
            base()
            poly([(5,24),(9,9),(20,9),(25,24)],wood)
            bearing(15,17,9,a,metal)
            rect(11,3,8,8,brass)
            rect(22,23-f,3,3,ivory)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["springtask."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["clockwork","machine","workshop",name],
        theme=["clockwork","machine"], file=f"portable/springtask/{name}.png",
        preview=f"portable/springtask/{name}.png", version="0.1.0", style="pixel-art",
        source="source/springtask.py", license="CC0-1.0", dependencies=[],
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
        operate.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["springtask."+name]["animations"]={"operate":dict(file="portable/springtask/operate.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
operate.save(out/"operate.png")
atlas.save(out/"atlas.png")
(out/"springtask.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Clockwork Workshop Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"springtask-v0.1.0-contact-sheet.png")

"""Draw sixteen orbitfix sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/orbitfix")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
service=Image.new('RGBA',(256,512))
for index, name in enumerate(["weld","drill","clamp","polish","radar","relay","antenna","probe","cargo","battery","coolant","cable","paint","brush","vacuum","beacon"]):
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
        u,v=round(3*cos(a)),round(3*sin(a))
        inkpad,metal,plate,ice,navy,safety,alarm,lime="#242341","#66638a","#d3dbe8","#60faff","#37335c","#ffad39","#ed4853","#75d875"
        z=12+v
        c=[safety,ice,alarm,lime][index//4]
        if index<4:
            rect(4,z,11,9,metal)
            rect(3,z-4,12,7,c)
            rect(4,z-3,9,5,inkpad)
            rect(7+u,z-2,3,2,ice)
            rect(6,z+8,6,3,navy)
            rect(7,z+11,4,2+f%3,ice)
            line([(13,z+5),(18+u,12),(23,16+v)],plate,3)
            if index==0:
                line([(22,15+v),(26,20+v)],navy,3)
                for i in range(3):
                    rect(23+(f+2*i)%6,21+v+i,2,2,ice if i==0 else safety)
            elif index==1:
                rect(20,14+v,7,5,navy)
                poly([(21,19+v),(25,25+v),(27,19+v)],metal)
                rect(22+f%3,20+v,2,2,plate)
            elif index==2:
                for s in (-1,1):
                    line([(23,15+v),(23+s*4,19+v),(23+s*(3+u//2),23+v)],c,2)
            else:
                oval(18,14+v,11,11,inkpad)
                rect(22+u,18+2*v,3,3,lime)
        elif index<8:
            rect(9,15,14,9,c)
            rect(10,17,12,5,navy)
            rect(14+u,18,4,2,ice)
            for x in (6,21):
                rect(x,21,5,5,metal)
                rect(x+1,26,3,2+f%3,ice)
            rect(14,10,4,6,metal)
            if index==4:
                oval(8,3,16,14,inkpad)
                line([(16,10),(16+2*u,10+2*v)],lime)
                oval(14,8,4,4,ice)
            elif index==5:
                for s in (-1,1):
                    line([(16,11),(16+9*s,11+v*s)],plate)
                    rect(13+9*s,7+v*s,6,9,navy)
                    rect(14+9*s,9+v*s,4,4,ice)
                rect(15+u,6,2,6,safety)
            elif index==6:
                for i in range(-2,3):
                    h=round(5+3*sin(a+i))
                    rect(15+4*i,14-h,2,h+2,plate)
                    rect(14+4*i,12-h,4,3,alarm)
                rect(7,14,18,2,metal)
            else:
                line([(16,14),(16+u,8+v)],plate,3)
                oval(10+u,4+v,12,10,metal)
                oval(12+u,5+v,8,8,inkpad)
                oval(14+2*u,7+v,4,4,ice)
        elif index<12:
            rect(4,20,24,7,navy)
            for j in range(4):rect(5+j*5+f%3,22,3,3,metal)
            rect(5,12,7,9,c)
            rect(4,8+v,10,7,plate)
            rect(5,9+v,8,4,inkpad)
            rect(7+u,10+v,3,2,ice)
            rect(13,18,14,3,c)
            if index==8:
                line([(10,15),(17+u,8+v)],metal,3)
                rect(15+u,7+v,11,11,safety)
                rect(17+u,10+v,7,3,navy)
            elif index==9:
                rect(15,7,11,12,inkpad)
                rect(18,5,5,2,plate)
                rect(17,17-f,7,1+f,lime)
            elif index==10:
                oval(14,6,14,14,metal)
                oval(16,8,10,10,navy)
                line([(21-u,13-v),(21+u,13+v)],ice,3)
                rect(19,4,4,3,alarm)
            else:
                oval(13,5,16,15,inkpad)
                oval(16,8,10,9,alarm)
                rect(20+u,11+v,3,3,plate)
                line([(27,13),(28,24+v)],safety)
        else:
            oval(4,6+v,15,14,plate)
            rect(6,9+v,11,5,inkpad)
            rect(10+u,10+v,3,3,lime)
            rect(7,19+v,9,4,navy)
            rect(9,23+v,5,2+f%3,ice)
            line([(15,16+v),(23+u,12+v)],metal,3)
            if index==12:
                rect(20+u,9+v,6,7,lime)
                for j in range(3):rect(20+u+2*j,16+v,1,2+(j+f)%6,lime)
            elif index==13:
                rect(19+u,11+v,7,9,safety)
                for j in range(4):rect(19+u+2*j,19+v,1,4+j%2,plate)
            elif index==14:
                line([(23+u,12+v),(23+u,20+v)],navy,4)
                rect(18+u,20+v,9,3,metal)
                rect(23-u,25+v,2,2,safety)
            else:
                rect(18+u,13+v,9,3,navy)
                oval(19+u,6+v,7,8,alarm if f%4<2 else safety)
                rect(20+u,7+v,2,3,plate)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["orbitfix."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["orbital","robot","maintenance",name],
        theme=["orbital","robot"], file=f"portable/orbitfix/{name}.png",
        preview=f"portable/orbitfix/{name}.png", version="0.1.0", style="pixel-art",
        source="source/orbitfix.py", license="CC0-1.0", dependencies=[],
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
        service.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["orbitfix."+name]["animations"]={"service":dict(file="portable/orbitfix/service.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
service.save(out/"service.png")
atlas.save(out/"atlas.png")
(out/"orbitfix.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Orbital Maintenance Robot Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"orbitfix-v0.1.0-contact-sheet.png")

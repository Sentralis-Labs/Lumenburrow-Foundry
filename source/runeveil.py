"""Draw sixteen runeveil sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/runeveil")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
ward=Image.new('RGBA',(256,512))
for index, name in enumerate(["aegis","moon","mirror","solar","root","frost","flame","storm","thorn","eye","feather","hourglass","prism","orbit","lock","lotus"]):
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
        from math import pi,sin,cos
        dark,sea,mint,ice,lilac,royal,coral,glint="#191838","#13858c","#4de1b2","#c9fbf6","#bc8bef","#6247c0","#fd665f","#ffd960"
        a=f*pi/4
        u=round(3*sin(a))
        v=round(3*cos(a))
        def pt(r,t):
            return (round(16+r*cos(t)),round(16+r*sin(t)))
        def ring(r,c,w=2):
            draw.ellipse((16-r,16-r,16+r,16+r),outline=c,width=w)
        def star(x,y,r,c):
            rect(x-r,y,2*r+1,1,c)
            rect(x,y-r,1,2*r+1,c)
            rect(x-1,y-1,3,3,c)
        if name=="aegis":
            poly([(6,6),(16,4),(26,6),(24,20),(16,28),(8,20)],sea)
            poly([(9,9),(16,7),(23,9),(21,19),(16,24),(11,19)],dark)
            star(16,15,5+u//2,mint)
            star(*pt(11,a),2,ice)
        elif name=="moon":
            oval(5,5,22,22,lilac)
            oval(11,4,17,17,dark)
            star(19+u,12+v,3,glint)
        elif name=="mirror":
            rect(8,4,16,24,royal)
            rect(10,6,12,20,mint)
            for x in range(10,22):
                y=6+(x+f*2)%16
                rect(x,y,1,3,ice)
            for y in (3,26): rect(12,y,8,3,glint)
        elif name=="solar":
            for j in range(7):
                t=j*2*pi/7+a
                line([pt(8,t),pt(12,t)],glint,2)
            oval(9,9,15,15,coral)
            star(16,16,5,glint)
        elif name=="root":
            line([(16,26),(16,14),(11,9),(11,5)],sea,3)
            for s in (-1,1):
                line([(16,18),(16+s*7,12),(16+s*7,7)],mint,2)
                line([(16,21),(16+s*8,25),(16+s*11,23)],sea,2)
            star(16+u,12+v,4,glint)
        elif name=="frost":
            for j in range(6):
                t=a/3+j*pi/3
                line([(16,16),pt(12,t)],royal,3)
                line([pt(10,t-.32),pt(6,t),pt(10,t+.32)],mint,2)
            star(16,16,3,ice)
            star(*pt(11,a),2,lilac)
        elif name=="flame":
            poly([(4,19),(11,8+u),(14,13),(19+u,3),(27,20),(20,27),(11,27)],coral)
            poly([(10,21),(17,12+v),(21,21),(16,26)],glint)
        elif name=="storm":
            ring(11,royal)
            poly([(19+u,3),(7,17),(14,17),(11-v,28),(25,13),(17,13)],coral)
            star(*pt(11,a),2,lilac)
        elif name=="thorn":
            for j in range(5):
                t=a+j*2*pi/5
                poly([pt(7,t-.4),pt(12,t+.22),pt(6,t+.4)],sea)
            ring(9,mint)
            rect(13,13,7,7,royal)
        elif name=="eye":
            poly([(3,16),(11,8),(21,8),(29,16),(21,24),(11,24)],royal)
            oval(9,9,15,15,ice)
            oval(12+u,12+v,9,9,dark)
            rect(13+u,13+v,3,3,mint)
        elif name=="feather":
            line([(6,26),(25,5)],sea,3)
            for i in range(5):
                line([(9+i*3,22-i*3),(7+i*3+u//2,15-i*2)],mint,3)
                line([(9+i*3,23-i*3),(16+i*3,24-i*3+v//2)],royal,2)
        elif name=="hourglass":
            for y in (4,26): rect(6,y,20,3,royal)
            poly([(8,7),(24,7),(8,26),(24,26)],sea)
            rect(10+f//2,8,12-2*(f//2),3,glint)
            rect(15,15+f,2,3,glint)
            rect(15-f,24,2+2*f,2,glint)
        elif name=="prism":
            poly([(16,3),(26,15),(16,29),(6,15)],royal)
            poly([(16,3),(16+u,18),(6,15)],lilac)
            poly([(16+u,18),(26,15),(16,29)],mint)
            star(16+u,15+v,3,ice)
        elif name=="orbit":
            ring(11,sea,1)
            for j,c in enumerate((mint,royal,glint)):
                x,y=pt(11,a+j*2*pi/3)
                oval(x-2,y-2,5,5,c)
            star(16,16,5,coral)
        elif name=="lock":
            draw.ellipse((9,4,23,20),outline=lilac,width=3)
            rect(6,12,21,15,royal)
            oval(13,14,7,7,dark)
            rect(15,18,3,6,dark)
            rect(7+2*f,13,2,12,glint)
        else:
            for s in (-1,1):
                poly([(16,26),(16+s*12,13+u),(16+s*10,23)],sea)
                poly([(16,24),(16+s*7,8+v),(16+s*9,18)],lilac)
            poly([(16,5+u),(21,17),(16,24),(11,17)],royal)
            star(16,16+v,3,glint)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["runeveil."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["magic","wards","fantasy",name],
        theme=["magic","wards"], file=f"portable/runeveil/{name}.png",
        preview=f"portable/runeveil/{name}.png", version="0.1.0", style="pixel-art",
        source="source/runeveil.py", license="CC0-1.0", dependencies=[],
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
        ward.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["runeveil."+name]["animations"]={"ward":dict(file="portable/runeveil/ward.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
ward.save(out/"ward.png")
atlas.save(out/"atlas.png")
(out/"runeveil.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Arcane Ward Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"runeveil-v0.1.0-contact-sheet.png")

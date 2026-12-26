"""Draw sixteen tidalstep sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/tidalstep")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
tide=Image.new('RGBA',(256,512))
for index, name in enumerate(["hermit","fiddler","shrimp","limpet","urchin","starfish","clam","snail","fish","ray","gull","turtle","foam","kelp","spray","bubbles"]):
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
        sea,lagoon,sand,ivory,clay,hot,peach,night,grass="#156683","#3ac5c0","#ffc765","#fff3cf","#8e454f","#ea5540","#ff936e","#352341","#4c9467"
        def surf():
            for u in range(4,28):
                v=21+round(2*sin(a+u*.6))
                rect(u,v,1,5,lagoon);rect(u,v,1,1,ivory)
        def eye(u,v):
            oval(u,v,4,5,night);rect(u+1,v,2,2,ivory)
        if index==0:
            oval(9+x,5+y,15,16,clay);oval(12+x,8+y,10,10,sand)
            oval(15+x,11+y,5,5,peach)
            oval(6+x,16+y,14,7,hot);eye(6+x,13+y)
            for j in range(3):rect(8+4*j+x,21+y,2,4-j%2,hot)
        elif index==1:
            for u in (7,11,17,21):rect(u,18,2,6+f%2,clay)
            oval(6,12,16,10,hot);eye(8,9);eye(14,9)
            oval(17+x,7+y,10,12,peach);rect(21+x,7+y,2,6,clay)
        elif index==2:
            for j in range(6):
                t=(.46*sin(a)+.21*cos(a))+j*.395
                oval(12+x//2+round(8*cos(t)),11+round(8*sin(t)),9-j,9-j,hot if j%2 else peach)
            eye(14+x//2+round(8*cos((.46*sin(a)+.21*cos(a)))),11+round(8*sin((.46*sin(a)+.21*cos(a)))))
        elif index==3:
            oval(4,15,24,10,clay)
            poly([(6,18),(13+x,7+y),(18+x,7+y),(25,18)],peach)
            line([(12,17),(15+x,8+y)],sand)
        elif index==4:
            for j in range(11):
                t=a+j*2*pi/11
                line([(16,16),(16+round(12*cos(t)),16+round(12*sin(t)))],clay)
            oval(9,9,14,14,night);oval(12,12,5,5,peach)
        elif index==5:
            poly([(16+round((12 if j%2 else 5)*cos(a+j*pi/5)),16+round((12 if j%2 else 5)*sin(a+j*pi/5))) for j in range(10)],hot)
            oval(12,12,8,8,sand)
        elif index==6:
            oval(6,6+y,20,12,clay);oval(8,8+y,16,10,peach)
            oval(12+x,13,8,9,ivory);oval(6,18,20,8,hot)
        elif index==7:
            oval(5+x,18,21,5,peach);oval(6+x,8,13,14,clay);oval(8+x,10,8,8,sand)
            line([(22+x,19),(23+x,11+y)],peach);eye(21+x,10+y)
        elif index==8:
            poly([(5+x,10+y),(13+x,16+y),(5+x,22+y)],hot)
            oval(9+x,10+y,16,12,peach);eye(19+x,12+y)
        elif index==9:
            line([(16,13),(14+x,20),(17+x,27)],sea)
            poly([(4,10+y),(16,7),(27,10+y),(16,22+x)],lagoon)
            eye(11,9);eye(17,9)
        elif index==10:
            line([(4,9+y),(10,11+x),(16,17),(22,11+x),(27,9+y)],ivory,3)
            oval(12,14,8,6,sea);rect(18,16,6,2,sand)
        elif index==11:
            for s in (-1,1):
                for u in (11,19):oval(u+x,12+s*7+y,5,7,grass)
            oval(7+x,9+y,16,14,sea);oval(10+x,11+y,10,9,grass);eye(22+x,13+y)
        elif index==12:
            surf()
            for u in range(5,26):
                h=12+round(3*sin(a+u*.41))
                rect(u,h,1,8,sea);rect(u,h,1,2,ivory)
        elif index==13:
            for u in (8,15,22):
                for v in range(5,26):rect(u+round(3*sin(a+u+v*.32)),v,4,1,grass if u==15 else lagoon)
        elif index==14:
            surf()
            for k in range(7):oval(6+3*k,5+(k*7+f*3)%14,3,4,lagoon)
        else:
            for k in range(3):
                u,v=5+k*7,4+(5*k+f*2)%17
                oval(u,v,8,8,sea);oval(u+1,v+1,6,6,lagoon);rect(u+2,v+1,3,2,ivory)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["tidalstep."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["beach","wildlife","shore",name],
        theme=["beach","wildlife"], file=f"portable/tidalstep/{name}.png",
        preview=f"portable/tidalstep/{name}.png", version="0.1.0", style="pixel-art",
        source="source/tidalstep.py", license="CC0-1.0", dependencies=[],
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
        tide.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["tidalstep."+name]["animations"]={"tide":dict(file="portable/tidalstep/tide.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
tide.save(out/"tide.png")
atlas.save(out/"atlas.png")
(out/"tidalstep.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Shell Beach Wildlife Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"tidalstep-v0.1.0-contact-sheet.png")

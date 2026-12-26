"""Draw sixteen inkspell sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/inkspell")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
magic=Image.new('RGBA',(256,512))
for index, name in enumerate(["quill","lamp","levitate","scroll","globe","glyph","seal","lens","bookmark","familiar","inkwell","ladder","scrollcase","lock","portal","dust"]):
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
        deep,sky,ice,sea,foam,buoy,fir="#321f45","#97589b","#8bf4ed","#236877","#ffe8af","#d94050","#6d343a"
        z=[0,1,3,5,7,6,4,2][f]
        def shine(u,v,c):
            rect(u-2,v,5,1,c);rect(u,v-2,1,5,c)
        def book(u,v,w,c):
            rect(u,v,w,7,c);rect(u+2,v+2,w-2,3,foam)
            rect(u+4,v,2,7,sun)
        if index==0:
            rect(4,12,20,16,foam)
            for j in range(3):rect(6,15+4*j,6+z,1,fir)
            line([(11+z,23),(19+z,6+y)],deep)
            oval(15+z,4+y,6,9,sea)
            shine(9+z,21,sun)
        elif index==1:
            rect(5,24,21,4,fir)
            rect(10,21,12,4,sun)
            oval(7,9+y,18,13,sky)
            oval(11,9+y,11,9,ice)
            shine(16+x,9+y,foam)
        elif index==2:
            oval(6,24,20,4,sky)
            book(6+x,11+y,21,buoy)
            shine(7-x,9-y,sun)
            shine(24-x,20+y,sea)
        elif index==3:
            rect(8,6,16,10+z,foam)
            for i in range(3):rect(10,8+2*i,11,1,wood)
            for v in (3,14+z):rect(5,v,22,5,fir);rect(7,v,18,3,sun)
            shine(16,14+z,ice)
        elif index==4:
            rect(4,24,24,4,fir)
            rect(14,19,4,6,sun)
            oval(5,3,22,21,sea)
            for i in range(3):
                b=a+i*2*pi/3
                oval(13+round(7*cos(b)),11+round(5*sin(b)),5,5,sage if i else sun)
            line([(6,19),(26,6)],foam)
        elif index==5:
            oval(4,4,24,24,deep)
            for j in range(3):
                b=a+j*pi*2/3
                line([(16,16),(16+round(9*cos(b)),16+round(9*sin(b)))],ice if j else sun)
            oval(13,13,7,7,sky)
        elif index==6:
            rect(4,11,24,16,wood);rect(5,12,22,14,foam)
            line([(4,11),(16,21),(27,11)],wood)
            oval(12,15,9,10,buoy)
            rect(13,3+z,6,9,deep)
            rect(10,10+z,12,4,sun)
        elif index==7:
            book(4,17,23,sea)
            line([(17+x,15+y),(25+x,23+y)],fir,4)
            oval(6+x,4+y,16,16,sun);oval(8+x,6+y,12,12,sky)
            shine(14+x,11+y,ice)
        elif index==8:
            book(5,5,21,buoy)
            book(4,12,22,sea)
            poly([(13,8),(20,8),(20+x,25+y),(16+x,21+y),(13+x,25+y)],sun)
        elif index==9:
            book(4,21,24,buoy)
            oval(6,8,19,16,sky)
            oval(7,9,17,14,deep)
            for k in (9,18):
                poly([(k-1,5),(k+5,12),(k,13)],deep)
                rect(k+1+x//2,14,3,3,ice)
            line([(22,20),(25+x,17),(24+x,10+y)],sky,3)
        elif index==10:
            oval(7,15,18,13,sea);rect(10,13,12,5,deep)
            for j in range(3):
                t=(j*3+f)%8
                oval(9+j*5,14-t,3,3,sky if j else ice)
        elif index==11:
            for v in (6,14,22):book(3,v,26,fir)
            for k in (6,16):line([(k+z,4),(k+z-2,28)],sky,3)
            for j in range(4):rect(5+z,7+j*6,10,2,wood)
        elif index==12:
            rect(10,12,12,16,sea)
            rect(12,4+z,8,9,wood)
            rect(9,3+z,14,4,fir)
            rect(9,14,14,4,sun)
            shine(16+x,22,ice)
        elif index==13:
            oval(9,3+z,14,16,deep);oval(12,6+z,8,10,sun)
            rect(6,14,20,14,buoy)
            oval(13,16,6,6,deep);rect(15,20,2,5,deep)
            shine(17+x,17-y,foam)
        elif index==14:
            for k in (4,17):rect(k,7,11,19,wood);rect(k+1,8,9,17,foam)
            rect(15,7,2,19,fir)
            oval(8,9,16,14,deep)
            shine(16+x*2,16+y*2,ice)
            shine(16-y,16+x,sun)
        else:
            book(6,21,20,sky)
            for j in range(6):
                t=(j*3+f)%8
                shine(6+4*j,20-2*t,sea if j%2 else sun)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["inkspell."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["bookshop","spell","enchanted",name],
        theme=["bookshop","spell"], file=f"portable/inkspell/{name}.png",
        preview=f"portable/inkspell/{name}.png", version="0.1.0", style="pixel-art",
        source="source/inkspell.py", license="CC0-1.0", dependencies=[],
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
        magic.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["inkspell."+name]["animations"]={"magic":dict(file="portable/inkspell/magic.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
magic.save(out/"magic.png")
atlas.save(out/"atlas.png")
(out/"inkspell.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Enchanted Bookshop Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"inkspell-v0.1.0-contact-sheet.png")

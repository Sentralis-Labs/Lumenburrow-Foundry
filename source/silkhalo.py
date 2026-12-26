"""Draw sixteen silkhalo sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/silkhalo")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
silken=Image.new('RGBA',(256,512))
for index, name in enumerate(["cocoon","larva","emerge","luna","antenna","dust","offering","veil","glyph","candle","prism","altar","orb","eclipse","chime","portal"]):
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
        dusk,violet,rose,ivory,gold,glass,night="#614572","#a861ca","#ea5186","#fcffe3","#eea444","#48d5cd","#342952"
        def moth(u,v,w):
            for s in (-1,1):
                poly([(u,v),(u+s*w,v-7),(u+s*(w-1),v+2),(u+s*3,v+6)],violet)
                oval(u+s*(w//2)-1,v-2,3,4,glass)
                line([(u,v-2),(u+3*s,v-6)],gold,1)
            rect(u-1,v-3,3,9,ivory)
        def dais():
            rect(5,24,22,4,dusk)
            rect(8,21,16,4,gold)
        def rune(u,v,r,c):
            poly([(u-r,v),(u,v-r),(u+r,v),(u,v+r)],c)
        if index==0:
            line([(6,4),(24,4)],dusk,3)
            line([(16,4),(16+x,14)],gold)
            oval(10+x,9+y,12,17,violet)
            for j in range(3):line([(11+x,13+y+j*4),(20+x,11+y+j*4)],ivory)
        elif index==1:
            line([(4,25),(28,21)],dusk,3)
            for j in range(6):
                h=16+round(3*sin(a+j))
                oval(4+3*j,h,8,7,rose if j%2 else violet)
            rect(24,h+1,2,2,night)
        elif index==2:
            moth(16,13+y,8+x)
            for s in (-1,1):poly([(16,26),(16+s*8,17),(16+s*6,27)],dusk)
        elif index==3:
            moth(16,15+y,10+x)
            for j in range(3):rect(8+j*7,24+(f+j)%4,2,2,gold)
        elif index==4:
            oval(8,18,16,10,dusk)
            for s in (-1,1):
                line([(16,21),(16+s*4,12),(16+s*(8+x),7+y)],violet)
                rune(16+s*(8+x),7+y,2,glass)
                rect(15+s*4,20,3,3,gold)
        elif index==5:
            for j in range(9):
                t=(f+3*j)%8
                rune(6+2*j+round(2*cos(a+j)),26-3*t,1+j%3,[glass,gold,rose][j%3])
        elif index==6:
            dais()
            for j in range(3):
                h=10+round(4*cos(a+j))
                rune(9+j*7,h,4,violet);rune(9+j*7,h,2,ivory)
        elif index==7:
            rect(4,4,24,3,gold)
            for j in range(6):
                k=7+j*3
                line([(k,7),(k+round(3*cos(a+j)),16),(k,23+round(3*sin(a+j)))],violet if j%2 else dusk,3)
        elif index==8:
            rune(16,16,12,dusk);rune(16,16,9,night)
            for j in range(3):
                b=a+j*2*pi/3
                line([(16,16),(16+round(8*cos(b)),16+round(8*sin(b)))],glass)
            rune(16,16,3,rose)
        elif index==9:
            dais()
            rect(12,13,8,9,ivory);rect(12,18,8,2,violet)
            poly([(12,13),(16+x,6+y),(20,13)],rose)
            oval(14,9,4,5,gold)
        elif index==10:
            poly([(5,25),(16,6),(27,25)],dusk)
            poly([(9,23),(16,10),(19,23)],glass)
            for j in range(3):
                line([(15,18),(26+x,10+y+4*j)],[rose,gold,ivory][j])
        elif index==11:
            dais()
            for s in (-1,1):rect(14+9*s,8,4,17,dusk);rune(16+9*s,7,3,gold)
            rune(16,13+y,5+x,glass);rune(16,13+y,2,night)
        elif index==12:
            oval(6,6,20,20,dusk);oval(9,9,14,14,violet)
            draw.ellipse((4,12+y,27,20+y),outline=gold,width=2)
            rune(16+3*x,16+y,3,glass)
        elif index==13:
            oval(6,6,20,20,ivory);oval(8+round(1.5*x),7+y,18,18,night)
            draw.ellipse((5,5,26,26),outline=gold)
        elif index==14:
            line([(5,9),(16,4),(26,9)],dusk,3)
            for j in range(3):
                u=8+j*7;v=17+round(4*cos(a+j))
                line([(u,8),(u,v)],gold)
                rune(u,v,3,glass);rect(u-1,v+4,3,3,violet)
        else:
            draw.ellipse((5,3,26,28),fill=night,outline=violet,width=3)
            for j in range(4):
                b=a+j*pi/2
                rune(16+round(10*cos(b)),16+round(11*sin(b)),2,glass if j%2 else gold)
            rune(16,16,5+x,rose)
            rune(16,16+y,1,ivory)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["silkhalo."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["moth","sanctuary","moon",name],
        theme=["moth","sanctuary"], file=f"portable/silkhalo/{name}.png",
        preview=f"portable/silkhalo/{name}.png", version="0.1.0", style="pixel-art",
        source="source/silkhalo.py", license="CC0-1.0", dependencies=[],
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
        silken.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["silkhalo."+name]["animations"]={"silken":dict(file="portable/silkhalo/silken.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
silken.save(out/"silken.png")
atlas.save(out/"atlas.png")
(out/"silkhalo.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Moth Sanctuary Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"silkhalo-v0.1.0-contact-sheet.png")

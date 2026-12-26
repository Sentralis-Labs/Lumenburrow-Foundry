"""Draw sixteen windchord sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/windchord")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
resonate=Image.new('RGBA',(256,512))
for index, name in enumerate(["chime","lyre","whistle","fork","tempo","echo","breath","gust","rest","duet","trill","crescendo","beat","sustain","repeat","harmony"]):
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
        x,y=round(2*cos(a)),round(2*sin(a))
        jade,navy,amber,ivory,mist="#207a83","#25375a","#ffac47","#fff4c5","#8ef3ed"
        poly([(2,13),(12,3),(19,3),(29,13),(29,19),(19,28),(12,28),(2,19)],jade)
        oval(5,5,22,22,navy)
        def note(u,v):
            oval(u-4,v-1,6,5,ivory);rect(u,v-9,2,11,ivory)
        if index==0:
            oval(13+x,18,5,5,amber);oval(10,9,12,12,ivory)
            rect(8,17,16,3,amber);rect(14,6,4,4,amber)
        elif index==1:
            line([(8,9),(11,20),(16,23),(21,20),(24,9)],amber,3)
            for u in range(12,21,4):rect(u,12,1,8,mist if u==12+4*(f%3) else ivory)
            rect(9,10,14,2,amber)
        elif index==2:
            oval(8,10,13,13,amber);rect(15,11,10,5,amber);oval(11,13,7,7,navy);rect(19,11,2,2,navy)
        elif index==3:
            line([(11,8),(11,16),(16,19),(21,16),(21,8)],ivory,3);rect(15,18,3,7,amber)
        elif index==4:
            poly([(8,23),(14,8),(17,8),(23,23)],amber)
            line([(15,21),(16+3*x,9)],navy,2)
        elif index==5:
            for u in (8,13,18):line([(u,10),(u+5,16),(u,22)],mist if f%3==u%3 else ivory)
        elif index==6:
            for k in range(3):rect(9,11+4*k,10+(k+f)%5,2,ivory)
            oval(18,8,5,5,mist)
        elif index==7:
            for u in range(8,24):
                v=15+round(3*sin(a+u*.4))
                rect(u,v,1,2,ivory);rect(u,v+4,1,1,mist)
        elif index==8:
            line([(13,8),(19,13),(14,17),(19,20),(13,20),(16,24)],ivory,3)
        elif index==9:
            note(12,18);note(21,19);rect(12,9,10,3,ivory)
        elif index==10:
            note(16,20);line([(10,9),(13,6),(17,9),(20,6)],amber)
        elif index==11:
            line([(22,9),(8,16),(22,23)],ivory);rect(10+f,15,4,2,amber)
        elif index==12:
            for k in range(5):
                h=3+round(3*sin(a+k))
                rect(9+k*3,15-h,2,2*h+2,amber if k==2 else ivory)
        elif index==13:
            note(12,20);rect(15,18,9,2,amber)
        elif index==14:
            for u in [13,17]:rect(u,8,2,16,ivory)
            for v in [12,18]:oval(8,v,3,3,amber);oval(21,v,3,3,amber)
        else:
            for k in range(3):oval(10+k*3,19-k*5,7,5,ivory)
            rect(21,8,2,13,amber)
        rect(7,25,18,4,jade)
        for j in range(8):rect(8+j*2,26,2,2,amber if j==f else navy)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["windchord."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["temple","music","signal",name],
        theme=["temple","music"], file=f"portable/windchord/{name}.png",
        preview=f"portable/windchord/{name}.png", version="0.1.0", style="pixel-art",
        source="source/windchord.py", license="CC0-1.0", dependencies=[],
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
        resonate.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["windchord."+name]["animations"]={"resonate":dict(file="portable/windchord/resonate.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
resonate.save(out/"resonate.png")
atlas.save(out/"atlas.png")
(out/"windchord.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Wind Temple Music Icons   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"windchord-v0.1.0-contact-sheet.png")

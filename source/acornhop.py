"""Draw sixteen acornhop sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/acornhop")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
prompt=Image.new('RGBA',(256,512))
for index, name in enumerate(["jump","glide","climb","swing","dash","hide","sniff","dig","carry","stash","crack","nibble","plant","shake","balance","sleep"]):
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
        root,leaf,grass,nut,cream,shade="#67332e","#44865a","#b4d950","#ea8e36","#fff1bb","#244939"
        oval(2,3,28,26,root);oval(3,2,26,25,shade)
        def acorn(u,v):
            oval(u-4,v-3,9,9,nut);rect(u-5,v-3,11,3,root);rect(u,v-6,2,4,grass)
            rect(u-2,v+1,2,2,cream)
        def paw(u,v):
            oval(u-4,v-2,9,6,cream)
            for k in (-1,0,1):oval(u+4*k-1,v-7+2*abs(k),3,4,nut)
        if index==0:
            paw(16,18+y);line([(11,11),(16,6),(21,11)],grass)
        elif index==1:
            poly([(5,10),(16,13),(26,10),(16,21)],grass);line([(5,10),(16,16),(26,10)],cream)
        elif index==2:
            for u in (10,20):rect(u,7,2,16,nut)
            for v in (9,14,19):rect(10,v,12,2,cream)
            oval(11,15+y,6,6,grass)
        elif index==3:
            line([(16,5),(16+3*x,18)],cream);paw(16+3*x,18)
        elif index==4:
            for k in range(3):rect(6,10+k*4,7+k,2,grass)
            paw(20+x,16)
        elif index==5:
            paw(16,15+y)
            for u in (7,11,15,19,23):poly([(u-2,20),(u+x,12+u%5),(u+2,20)],grass if u%3 else leaf)
        elif index==6:
            oval(10,14,12,8,cream);oval(13,13,6,5,root)
            for k in (-1,0,1):rect(15+k*4,6+(f+k)%4,2,3,grass)
        elif index==7:
            paw(16,14+y);rect(7,19,18,3,root)
            for u in (8,12,19,22):rect(u,17-(f+u)%4,2,2,nut)
        elif index==8:
            acorn(16,12+y);line([(7,16),(12,21),(20,21),(25,16)],cream)
        elif index==9:
            acorn(16,12+y);rect(7,16,18,6,root);rect(6,15,20,2,nut)
        elif index==10:
            acorn(16,15);line([(17,11),(14,15),(17,16),(14,21)],cream,1)
        elif index==11:
            acorn(13,15+y)
            for u,v in [(17,17),(19,14),(20,20)]:oval(u-2,v+y-2,4,4,shade)
            rect(21,12+y,2,2,cream);rect(19,17+y,2,2,nut)
        elif index==12:
            rect(15,11,2,10,grass);oval(7,9,9,6,grass);oval(16,6,8,7,leaf);rect(9,20,14,3,nut)
        elif index==13:
            line([(16,23),(16+x,9)],nut,3);oval(9+x,6,14,10,grass)
            oval(7,14+f,4,4,nut);oval(21,13+f,4,4,nut)
        elif index==14:
            poly([(12,22),(16,15),(20,22)],nut);line([(6,15+y),(25,15-y)],cream)
            oval(13+x,8,6,6,grass)
        else:
            oval(7,15,17,8,nut);oval(15,13,9,9,cream);rect(18,17,4,1,root)
            line([(9,7),(15,7),(9,12),(15,12)],grass)
        for k in range(8):rect(8+2*k,24,2,2,cream if k==f else leaf)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["acornhop."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["squirrel","canopy","action",name],
        theme=["squirrel","canopy"], file=f"portable/acornhop/{name}.png",
        preview=f"portable/acornhop/{name}.png", version="0.1.0", style="pixel-art",
        source="source/acornhop.py", license="CC0-1.0", dependencies=[],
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
        prompt.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["acornhop."+name]["animations"]={"prompt":dict(file="portable/acornhop/prompt.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
prompt.save(out/"prompt.png")
atlas.save(out/"atlas.png")
(out/"acornhop.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Squirrel Canopy Action Icons   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"acornhop-v0.1.0-contact-sheet.png")

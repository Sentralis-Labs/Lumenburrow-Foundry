"""Draw sixteen cloudbean sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/cloudbean")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
names=["emberbean","twinleaf","skycoil","goldpod"]
for index in range(16):
    name=names[index//4]
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ochre,clay,cocoa,milk,navy,fern,leaf,rose,umber,grey,white="#ffb044","#c56332","#74392d","#ffe6ae","#282438","#227160","#89bc52","#ef8175","#59323a","#8294ae","#dfe9dc"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def dot(x,y,r,c):
        oval(x-r,y-r,r*2+1,r*2+1,c)
    def eye(x,y):
        rect(x,y,3,3,navy);rect(x+1,y,1,1,white)
    f=index%4
    mint,violet,azure="#55d7a1","#995ccd","#78eff7"
    if name=="emberbean":
        oval(7,15,17,12,cocoa);oval(8,13,16,12,clay)
        oval(9,14,9,8,ochre)
        line([(15,14),(14,17),(17,21),(21,21)],cocoa)
        if f:
            line([(16,15),(18,17),(16,20)],milk)
            line([(18,17),(20,13),(20,15-3*f)],mint,3)
        for j in range(f):
            dot(6+9*j,11-3*j,2,ochre);dot(6+9*j,11-3*j,1,milk)
        if f==3:
            poly([(20,9),(21,4),(28,3),(26,8)],leaf)
            line([(20,11),(14,9),(13,6)],fern,3)
    elif name=="twinleaf":
        poly([(7,26),(12,20),(16,23),(19,19),(25,26)],cocoa)
        top=19-4*f
        line([(15,26),(17,top)],fern,3)
        for s in [-1,1]:
            x=16+s*(6+f)
            y=top+1
            poly([(16,top+3),(x,y+3),(x+s*2,y-3),(x-s*4,y-2)],leaf if s<0 else mint)
            line([(16,top+4),(x,y)],fern)
        if f>=2:
            oval(12,top-5,9,8,violet);rect(15,top-4,2,4,rose)
        if f==3:
            line([(16,20),(10,16),(6,18),(5,15)],leaf)
    elif name=="skycoil":
        path=[(14,26),(11,22),(19,18),(17,14),(12,11),(16,7),(22,6),(22,10),(19,9)]
        line(path[:3+2*f],fern,4)
        line(path[:3+2*f],mint,1)
        for j in range(f+1):
            x,y=path[j*2+1]
            s=1 if j%2 else -1
            poly([(x,y),(x+s*6,y+2),(x+s*7,y-2),(x+s*4,y-4)],leaf)
        if f==3:
            dot(7,7,2,ochre);dot(7,7,1,milk)
    else:
        line([(8,26),(6,12),(9,6),(17,4),(22,8)],fern,3)
        poly([(8,17),(15,14),(14,20),(8,23)],leaf)
        h=12+4*f
        poly([(22,7),(26,11),(25,h-2),(21,h),(17,h-4),(18,10)],fern)
        for j in range(f+1):
            dot(21,10+j*4,2,ochre if f==3 else mint)
        if f==3:
            line([(24,9),(27,13),(27,20),(24,24)],leaf,2)
    rect(6 if name=="goldpod" else 11,26,10,2,umber)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    if bounds[3]!=28:
        raise ValueError("Plant baseline")
    if f!=3:
        continue
    offset=32*(index-3)
    strip=atlas.crop((offset,0,offset+128,32))
    if len({strip.crop((32*j,0,32*j+32,32)).tobytes() for j in range(4)})!=4:
        raise ValueError("Repeated growth stage")
    strip.save(out / (name+".png"))
    records["cloudbean."+name] = dict(
        name=name.title(), description=f"Four-stage growth for {name}",
        region=[offset,0,128,32], animation=dict(frame_size=[32,32],frames=4,fps=2,loop=False), anchor=[16,28], dimensions_px=[128,32],
        category="sprite", subcategory=name, tags=["garden","plant","grow",name],
        theme=["fantasy","alchemy"], file=f"portable/cloudbean/{name}.png",
        preview=f"portable/cloudbean/{name}.png", version="0.1.0", style="pixel-art",
        source="source/cloudbean.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"cloudbean.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Cloudbean   /   Beanstalk magic     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i in range(16):
    key='cloudbean.'+names[i//4]+' '+str(1+i%4)
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+57,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"cloudbean-v0.1.0-contact-sheet.png")

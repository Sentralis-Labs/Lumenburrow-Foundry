"""Draw sixteen rootspell sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/rootspell")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
names=["sunpod","bellvine","moonpear","rimebud"]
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
    purple,lilac,mint,ice,berry="#8454ae","#ddaeff","#58e0b2","#abebff","#c13762"
    if name=="sunpod":
        stem=21-f*4
        line([(16,26),(16,stem)],fern,3)
        for s in (-1,1):
            poly([(16,26),(16+s*(7+f),22-f),(16+s*6,20-f),(16,24)],leaf)
            if f:
                poly([(16,21),(16+s*8,18-f),(16+s*6,15-f),(16,19)],fern)
        if f==0:
            oval(12,17,9,6,leaf)
        elif f==1:
            dot(16,15,4,ochre);rect(13,17,7,2,leaf)
        elif f==2:
            for x,y in [(16,7),(21,10),(21,15),(16,17),(11,15),(11,10)]:
                dot(x,y,3,ochre)
            dot(16,12,4,clay);dot(15,11,2,milk)
        else:
            poly([(16,3),(24,9),(22,15),(16,18),(10,15),(8,9)],clay)
            oval(11,6,11,10,ochre);rect(15,7,3,7,milk)
            line([(11,5),(16,7),(21,5)],leaf)
    elif name=="bellvine":
        line([(14,26),(19,22),(12,19)],fern,2)
        poly([(12,19),(6,21),(5,15),(11,16)],leaf)
        if f:
            line([(12,19),(13,12),(19,8),(23,10),(23,14)],fern,2)
            oval(7,8,7,6,mint)
        if f==1:
            dot(23,15,3,purple)
        if f>=2:
            line([(16,10),(15,6),(10,6)],leaf)
            oval(5,4,7,5,fern)
            if f==2:
                poly([(20,13),(25,12),(28,21),(17,21)],purple)
                rect(17,19,12,3,lilac);dot(23,23,1,ochre)
            else:
                for x,y in [(21,16),(25,17),(23,21),(20,20),(22,24)]:
                    dot(x,y,3,berry);dot(x-1,y-1,1,rose)
                rect(19,12,8,2,mint)
        else:
            oval(17,18,9,5,fern)
    elif name=="moonpear":
        line([(16,26),(16,21-f*4)],cocoa,3)
        for s in (-1,1):
            oval(13+s*5,18-f,8,6,fern)
            if f:
                line([(16,19),(16+s*7,13)],cocoa)
                oval(11+s*7,9,9,6,leaf)
        if f==0:
            dot(16,18,3,mint)
        elif f==1:
            oval(13,9,7,9,mint)
        elif f==2:
            for x in [9,16,23]:
                dot(x,8 if x!=16 else 6,4,purple)
                dot(x,8 if x!=16 else 6,2,lilac)
        else:
            line([(16,10),(18,4),(21,4)],cocoa)
            oval(12,6,8,10,ice);oval(10,11,13,9,mint)
            poly([(15,9),(13,15),(17,18),(17,16),(15,14)],milk)
    else:
        for j in range(f+2):
            x=13+6*(j%2)
            line([(16,26),(x+(j-1)*3,21-3*j)],teal,3)
            dot(x+(j-1)*3,20-3*j,2,ice)
        if f:
            poly([(16,25),(10,15),(16,12-f*3),(22,15)],purple)
            poly([(16,24),(16,12-f*3),(21,15)],lilac)
        if f==2:
            for s in (-1,1):
                poly([(16,20),(16+s*12,17),(16+s*11,8)],ice)
                line([(16,20),(16+s*9,14)],teal)
        if f==3:
            for x,y in [(9,17),(22,16),(16,10)]:
                dot(x,y,4,teal);dot(x,y,3,ice);dot(x+1,y-1,1,white)
    rect(11,26,10,2,umber)
    rect(13,25,6,2,clay)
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
    records["rootspell."+name] = dict(
        name=name.title(), description=f"Four-stage growth for {name}",
        region=[offset,0,128,32], animation=dict(frame_size=[32,32],frames=4,fps=2,loop=False), anchor=[16,28], dimensions_px=[128,32],
        category="sprite", subcategory=name, tags=["garden","plant","grow",name],
        theme=["fantasy","alchemy"], file=f"portable/rootspell/{name}.png",
        preview=f"portable/rootspell/{name}.png", version="0.1.0", style="pixel-art",
        source="source/rootspell.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"rootspell.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Rootspell   /   Growth stages     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i in range(16):
    key='rootspell.'+names[i//4]+' '+str(1+i%4)
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+57,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"rootspell-v0.1.0-contact-sheet.png")

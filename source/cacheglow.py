"""Draw sixteen cacheglow sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/cacheglow")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
names=["coffer","pearl","urn","geode"]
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
    violet,pink,mint,air,amber,lemon="#814594","#f587c4","#97ffc6","#88caf3","#ff7439","#fbff87"
    if name=="coffer":
        rect(5,17,22,11,umber);rect(6,17,20,8,clay)
        for x in (7,22):rect(x,17,3,11,ochre)
        rect(4,16,24,3,gold)
        rect(13,17,6,6,umber);rect(14,18,4,3,ochre)
        y=16-[0,2,5,7][f]
        poly([(4,y),(4,y-4),(8,y-7),(23,y-7),(27,y-4),(27,y)],wood)
        for x in (7,22):rect(x,y-6,3,7,gold)
        rect(4,y-1,24,2,ochre)
        if f:
            rect(6,y+1,20,16-y,lemon)
            for j in range(3):
                dot(10+j*6,15-(f-1)*(j%2+2),2,ochre)
                rect(9+j*6,14-(f-1)*(j%2+2),2,1,milk)
    elif name=="pearl":
        oval(6,20,20,8,violet)
        y=18-f*4
        poly([(7,22),(6,y+2),(10,y),(16,y+2),(21,y),(25,y+2),(24,22)],pink)
        for x in (9,15,21):line([(x,y+3),(16,21)],violet,1)
        if f:
            dot(16,21-f*3,f+1,air)
            dot(15,20-f*3,f,white);dot(14,20-f*3,1,mint)
        poly([(4,19),(13,22),(18,22),(27,19),(22,26),(10,26)],pink)
        line([(7,21),(15,24),(24,21)],milk,1)
    elif name=="urn":
        oval(8,14,16,13,teal);rect(10,25,12,3,fern)
        rect(7,13,18,4,sky);rect(9,13,14,2,navy)
        poly([(12,20),(16,17),(20,20),(16,24)],gold)
        if f<2:
            rect(7+f*2,11-f*4,18,3,ochre);rect(13+f*2,8-f*4,5,3,milk)
        else:
            line([(18+f,4),(28,16+f)],ochre,3)
            rect(24,6,4,4,milk)
        if f:
            y=15-f*3
            rect(12,y,2,14-y,gold);rect(13,y+3,3,2,gold)
            oval(9,y-3,7,7,lemon);rect(11,y-1,3,3,navy)
    else:
        rect(6,25,20,3,navy);rect(8,22,16,4,grey)
        y=17-3*f
        poly([(16,y-4),(21,y),(16,y+6),(11,y)],mint)
        poly([(16,y-4),(21,y),(16,y+6)],teal)
        for s in [-1,1]:
            x=16+s*(2+3*f)
            poly([(16,24),(16+7*s,24),(x,10+f*3),(x-2*s,8+f*3)],violet)
            line([(16+3*s,24),(x,11+f*3)],pink)
    if f>1:
        for x in (5,26):
            y=(10 if x==5 else 13)-f*2
            rect(x-2,y,5,1,lemon);rect(x,y-2,1,5,white)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    if bounds[3]!=28:
        raise ValueError("Reward baseline")
    if f!=3:
        continue
    offset=32*(index-3)
    strip=atlas.crop((offset,0,offset+128,32))
    if len({strip.crop((32*j,0,32*j+32,32)).tobytes() for j in range(4)})!=4:
        raise ValueError("Repeated reveal stage")
    strip.save(out / (name+".png"))
    records["cacheglow."+name] = dict(
        name=name.title(), description=f"Four-stage reveal for {name}",
        region=[offset,0,128,32], animation=dict(frame_size=[32,32],frames=4,fps=2,loop=False), anchor=[16,28], dimensions_px=[128,32],
        category="sprite", subcategory=name, tags=["loot","reward","reveal",name],
        theme=["fantasy","dungeon"], file=f"portable/cacheglow/{name}.png",
        preview=f"portable/cacheglow/{name}.png", version="0.1.0", style="pixel-art",
        source="source/cacheglow.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"cacheglow.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Cacheglow   /   Treasure     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i in range(16):
    key='cacheglow.'+names[i//4]+' '+str(1+i%4)
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+57,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"cacheglow-v0.1.0-contact-sheet.png")

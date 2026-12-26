"""Draw sixteen reelpad sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/reelpad")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
project=Image.new('RGBA',(256,512))
for index, name in enumerate(["play","pause","stop","rewind","forward","previous","next","eject","sound","mute","captions","widescreen","brightness","playlist","ticket","countdown"]):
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
        violet,night,rose,beam,gold="#573354","#221f39","#ff6689","#60e6f7","#ffe59e"
        rect(2,6,28,21,violet);rect(3,4,26,21,rose);rect(4,5,24,19,night)
        for j in range(8):rect(5+j*3,23,2,2,gold if j==f else violet)
        if index==0:poly([(11,8),(11,20),(22,14)],beam)
        elif index==1:
            for u in [10,18]:rect(u,9,4,11,beam)
        elif index==2:rect(10,8,12,12,rose)
        elif index in (3,4,5,6):
            s=1 if index%2==0 else -1
            for u in ([-8,0] if index<5 else [-6]):
                poly([(16+s*u,9),(16+s*u,19),(16+s*(u+7),14)],beam)
            if index>=5:rect(15+5*s,9,3,11,gold)
        elif index==7:
            poly([(8,16),(16,8),(24,16)],rose);rect(8,18,17,2,beam)
        elif index in (8,9):
            rect(7,12,5,5,beam);poly([(10,12),(15,8),(15,20),(10,16)],beam)
            if index==8:
                for u in range(18,25,3):
                    h=1+(u+f)%5
                    rect(u,14-h,2,2*h+1,gold)
            else:
                line([(18,11),(24,17)],rose);line([(18,17),(24,11)],rose)
        elif index==10:
            for u in (8,17):line([(u+6,10),(u,10),(u,18),(u+6,18)],gold)
        elif index==11:
            rect(7,9,18,11,beam);rect(9,11,14,7,night)
            for u in (7,22):rect(u,9,3,2,gold);rect(u,18,3,2,gold)
        elif index==12:
            oval(12,10,8,8,gold)
            for u,v in [(15,6),(15,20),(8,13),(22,13),(10,8),(20,8),(10,18),(20,18)]:rect(u,v,2,2,rose)
        elif index==13:
            for v in range(9,20,4):rect(7,v,3,2,rose);rect(12,v,12,2,beam)
        elif index==14:
            rect(7,9,18,11,gold);rect(6,13,3,3,night);rect(23,13,3,3,night)
            for v in (9,12,15,18):rect(18,v,1,2,night)
            oval(11,12,5,5,rose)
        else:
            oval(9,7,15,15,beam);oval(11,9,11,11,night)
            line([(16,14),(16,9)],gold)
            line([(16,14),[(20,14),(19,17),(16,18),(13,17),(12,14),(13,11),(16,10),(19,11)][f]],rose)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["reelpad."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["cinema","controls","playback",name],
        theme=["cinema","controls"], file=f"portable/reelpad/{name}.png",
        preview=f"portable/reelpad/{name}.png", version="0.1.0", style="pixel-art",
        source="source/reelpad.py", license="CC0-1.0", dependencies=[],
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
        project.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["reelpad."+name]["animations"]={"project":dict(file="portable/reelpad/project.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
project.save(out/"project.png")
atlas.save(out/"atlas.png")
(out/"reelpad.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Drive-In Playback Icons   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"reelpad-v0.1.0-contact-sheet.png")

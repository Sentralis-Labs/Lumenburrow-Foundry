"""Draw sixteen reefglyph sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/reefglyph")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["sonar","fan","turtle","kelp","shoal","sample","depth","current","shark","ray","urchin","coral","starfish","eel","crab","buoy"]):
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
    soot,paper,seal="#16141e","#fff2cb","#bc3036"
    def keyline():
        for x,y in [(x,y) for x in range(2,30) for y in range(2,30)
                    if cell.getpixel((x,y))[3]==0 and any(cell.getpixel((x+a,y+b))[3] for a,b in ((1,0),(-1,0),(0,1),(0,-1)))]:
            rect(x,y,1,1,paper)
    def hatch(x,y,w,h):
        for i in range(0,w-2,3):
            line([(x+i,y+h),(x+i+2,y)],paper,1)
    def feather(f):
        from math import sin,cos,pi
        oval(4,4,24,24,soot);oval(8,8,16,16,paper);oval(10,10,12,12,soot)
        line([(16,16),(16+round(11*cos(f*pi/4)),16+round(11*sin(f*pi/4)))],seal,3)
        rect(10,12,3,3,seal)
    if index==0: feather(0)
    elif index==1:
        for i in range(5):
            line([(16,26),(6+i*5,6+abs(i-2)*2)],soot,3)
        line([(6,10),(11,8),(16,6),(21,8),(26,10)],seal)
    elif index==2:
        for x in (5,20):
            for y in (8,21):oval(x,y,7,6,soot)
        oval(13,3,6,8,seal);oval(8,7,16,20,soot)
        hatch(11,10,10,12)
    elif index==3:
        for i in range(3):
            x=7+8*i
            line([(x,26),(x+3,18),(x-2,11),(x,5)],seal if i==1 else soot,3)
    elif index==4:
        for x,y in [(4,9),(14,16),(6,22)]:
            poly([(x,y-4),(x+12,y+1),(x+8,y+4),(x,y+4)],soot)
            rect(x+6,y,2,2,seal)
    elif index==5:
        rect(9,4,14,24,soot);rect(11,8,10,17,paper)
        oval(12,15,8,9,seal);rect(7,4,18,3,soot)
    elif index==6:
        rect(8,3,8,25,soot)
        for y in range(6,26,4):rect(12,y,9,2,seal)
        rect(23,4,3,23,soot)
    elif index==7:
        for y in [8,16,24]:
            line([(4,y),(12,y-3),(20,y+2),(26,y)],soot if y!=16 else seal,3)
    elif index==8:
        poly([(3,20),(10,13),(15,4),(20,13),(28,19),(5,24)],soot)
        oval(8,17,4,3,seal);hatch(16,15,7,5)
    elif index==9:
        poly([(3,8),(16,11),(28,7),(17,21),(16,28),(13,20)],soot)
        rect(14,12,4,6,seal)
    elif index==10:
        from math import sin,cos
        for i in range(12):
            line([(16,16),(16+round(11*cos(i*.524)),16+round(11*sin(i*.524)))],soot,3)
        oval(9,9,14,14,soot);oval(12,12,8,8,seal)
    elif index==11:
        rect(13,5,5,23,soot)
        line([(6,8),(6,16),(15,18),(24,13),(24,5)],soot,4)
        rect(12,4,7,4,seal)
    elif index==12:
        poly([(16,3),(19,12),(28,13),(21,19),(23,27),(15,22),(6,27),(10,17),(3,11),(13,11)],soot)
        oval(12,12,8,8,seal)
    elif index==13:
        line([(25,7),(13,6),(7,12),(22,18),(21,23),(6,25)],soot,5)
        rect(21,5,3,3,seal)
    elif index==14:
        oval(7,10,18,12,soot)
        for x in (4,21):oval(x,5,7,8,seal)
        for x in (7,11,20,24):line([(16,14),(x,24)],soot)
        for x in (11,19):rect(x,12,2,3,paper)
    else:
        rect(14,4,4,16,soot)
        oval(6,10,20,14,seal);rect(5,16,22,4,soot)
        line([(5,26),(13,24),(21,27),(27,25)],soot)
    keyline()
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["reefglyph."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["ink","reef","survey",name],
        theme=["ink","reef"], file=f"portable/reefglyph/{name}.png",
        preview=f"portable/reefglyph/{name}.png", version="0.1.0", style="pixel-art",
        source="source/reefglyph.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




sweeping=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    feather(frame)
    keyline()
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'sonar.png').tobytes()
    unique.add(cell.tobytes())
    sweeping.paste(cell,(32*frame,0))
assert len(unique)==8
sweeping.save(out/"sweeping.png")
records["reefglyph.sonar"]["animations"]={"feather":dict(file="portable/reefglyph/sweeping.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"reefglyph.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Ink Reef Survey Icons   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"reefglyph-v0.1.0-contact-sheet.png")

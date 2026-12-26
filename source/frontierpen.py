"""Draw sixteen frontierpen sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/frontierpen")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["spyglass","compass","lantern","pass","flag","tent","pickaxe","map","ridge","pine","trail","boot","canteen","sundial","campfire","rope"]):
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
        x=[17,18,20,22,23,21,19,16][f]
        line([(5,23),(14,16)],soot,5)
        line([(12,18),(x,11)],soot,8)
        line([(x-3,7),(x+3,14)],seal,3)
        line([(7,21),(12,17)],paper,1)
    if index==0:feather(0)
    elif index==1:
        oval(4,4,24,24,soot);oval(7,7,18,18,paper)
        poly([(21,7),(19,19),(10,25),(12,13)],seal);oval(13,13,6,6,soot)
    elif index==2:
        oval(10,3,12,12,soot);oval(12,5,8,9,paper)
        poly([(6,10),(26,10),(22,24),(25,27),(7,27),(10,24)],soot)
        poly([(16,12),(21,21),(16,24),(12,22)],seal)
    elif index==3:
        poly([(3,27),(9,5),(15,13),(21,4),(28,27)],soot)
        line([(13,27),(17,21),(14,17),(16,13)],paper)
        rect(15,7,3,6,seal)
    elif index==4:
        line([(6,26),(13,5)],soot,3)
        poly([(14,5),(28,10),(21,14),(24,20),(11,15)],seal)
        hatch(15,9,6,4)
    elif index==5:
        poly([(3,25),(16,4),(28,25)],soot)
        poly([(9,25),(16,13),(21,25)],paper)
        line([(12,4),(24,24)],seal,2)
    elif index==6:
        line([(6,27),(22,5)],soot,4)
        poly([(6,4),(19,6),(25,12),(28,22),(17,10)],soot)
        line([(11,17),(14,13)],seal,4)
    elif index==7:
        poly([(4,6),(12,4),(20,7),(28,4),(28,24),(20,27),(12,24),(4,27)],soot)
        for x in (12,20):rect(x,8,1,16,paper)
        line([(7,21),(16,12),(22,16),(25,10)],seal,2)
    elif index==8:
        poly([(3,24),(10,9),(13,14),(20,4),(28,24)],soot)
        poly([(15,14),(20,7),(24,15),(19,12)],paper)
        rect(4,25,23,3,seal)
    elif index==9:
        for i in range(3):
            poly([(16,3+5*i),(9-2*i,13+5*i),(23+2*i,13+5*i)],soot)
        rect(14,22,4,6,seal);hatch(11,16,11,4)
    elif index==10:
        for x,y in [(7,21),(14,16),(10,9),(20,5)]:
            oval(x,y,6,7,soot);rect(x+1,y+5,4,2,seal)
    elif index==11:
        poly([(6,4),(19,4),(16,16),(26,20),(27,26),(5,26)],soot)
        rect(6,6,12,3,seal);hatch(8,17,9,5)
    elif index==12:
        rect(11,3,10,9,soot);oval(6,8,20,20,soot)
        rect(12,5,8,2,paper);oval(11,13,10,11,seal)
        hatch(14,15,6,5)
    elif index==13:
        oval(3,12,26,14,soot);oval(6,14,20,9,paper)
        poly([(10,18),(19,4),(19,18)],seal)
        line([(19,18),(23,21)],soot)
    elif index==14:
        for x in [6,25]:line([(x,21),(31-x,27)],soot,3)
        poly([(8,13),(12,15),(16,3),(23,13),(21,19),(12,19)],seal)
        rect(14,14,4,5,soot)
    else:
        for i in range(3):
            oval(4+i*4,4+i*4,24-i*8,24-i*8,soot)
            oval(6+i*4,6+i*4,20-i*8,20-i*8,paper)
        line([(16,16),(25,21),(27,27)],seal,3)
    keyline()
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["frontierpen."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["ink","kingdom","expedition",name],
        theme=["ink","kingdom"], file=f"portable/frontierpen/{name}.png",
        preview=f"portable/frontierpen/{name}.png", version="0.1.0", style="pixel-art",
        source="source/frontierpen.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




scouting=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    feather(frame)
    keyline()
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'spyglass.png').tobytes()
    unique.add(cell.tobytes())
    scouting.paste(cell,(32*frame,0))
assert len(unique)==8
scouting.save(out/"scouting.png")
records["frontierpen.spyglass"]["animations"]={"feather":dict(file="portable/frontierpen/scouting.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"frontierpen.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Ink Kingdom Expedition Icons   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"frontierpen-v0.1.0-contact-sheet.png")

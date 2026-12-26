"""Draw sixteen divejournal sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/divejournal")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["oyster","pearl","flipper","mask","snorkel","tank","regulator","torch","knife","helm","gloves","belt","anchor","winch","dinghy","conch"]):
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
        h=[14,12,9,6,4,5,8,13][f]
        poly([(5,18),(7,h+2),(16,h),(25,h+2),(27,18)],soot)
        for u in (10,16,22):line([(16,18),(u,h+3)],paper,1)
        poly([(3,17),(28,17),(22,26),(10,26)],soot)
        line([(5,19),(26,19)],paper,1)
        oval(12,13,9,9,seal)
        rect(14,15,3,3,paper)
    if index==0:feather(0)
    elif index==1:
        oval(5,5,22,22,soot);oval(8,8,16,16,paper)
        oval(10,10,12,12,seal);oval(12,11,5,5,paper)
        rect(16,19,3,2,soot)
    elif index==2:
        for i in [0,12]:
            poly([(7+i,4),(13+i,5),(14+i,27),(3+i,26)],soot)
            rect(8+i,7,3,6,seal);rect(8+i,18,1,6,paper)
    elif index==3:
        rect(4,10,24,12,soot)
        for x in [6,17]:
            oval(x,12,9,8,paper);line([(x+2,16),(x+5,13)],soot,1)
        poly([(13,22),(16,15),(19,22)],seal)
    elif index==4:
        line([(21,5),(21,22),(16,26),(9,23),(9,19)],soot,5)
        rect(16,4,10,5,seal);rect(5,15,10,5,soot)
    elif index==5:
        for x in [5,16]:
            rect(x+3,3,4,6,soot)
            oval(x,6,10,12,soot);rect(x,12,10,15,soot)
            rect(x,12,10,4,seal)
            hatch(x+2,19,6,5)
    elif index==6:
        oval(5,4,22,20,soot);oval(8,7,16,14,paper)
        for j in range(4):rect(10,9+j*3,11,2,soot)
        rect(11,22,10,6,seal)
    elif index==7:
        line([(7,25),(18,14)],soot,6)
        poly([(9,11),(19,4),(27,13),(21,22)],soot)
        line([(18,7),(25,14)],seal,3)
        rect(9,18,3,3,paper)
    elif index==8:
        poly([(4,7),(22,17),(16,22),(9,17)],soot)
        line([(15,21),(21,14)],seal,3);line([(19,20),(26,25)],soot,5)
    elif index==9:
        oval(5,3,22,22,soot);rect(5,22,22,6,soot)
        oval(9,7,14,14,seal);hatch(11,10,10,7)
    elif index==10:
        for i in range(4):rect(8+i*5,4+abs(i-1)*2,4,13,soot)
        poly([(7,14),(24,13),(21,27),(10,27),(3,16)],soot)
        rect(10,22,12,4,seal)
    elif index==11:
        oval(3,6,26,19,soot);oval(6,9,20,11,paper)
        for x in (6,13,20):rect(x,16,5,10,seal)
    elif index==12:
        oval(11,3,10,10,soot);oval(14,5,4,5,paper)
        rect(14,11,4,16,soot);rect(7,12,18,3,seal)
        line([(5,18),(9,24),(16,26),(23,24),(27,18)],soot,3)
    elif index==13:
        oval(5,4,20,20,soot);oval(8,7,14,14,paper)
        line([(15,13),(25,13),(25,25)],soot,3)
        oval(12,10,7,7,seal);rect(4,25,24,3,soot)
    elif index==14:
        poly([(3,14),(28,14),(22,24),(9,24)],soot)
        rect(8,17,15,3,seal);line([(5,6),(17,17)],soot,3)
    else:
        oval(4,5,19,19,soot)
        poly([(13,19),(22,9),(28,24),(9,27)],soot)
        oval(8,9,12,12,paper);oval(11,12,7,7,seal)
        hatch(21,17,5,6)
    keyline()
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["divejournal."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["ink","reef","diving",name],
        theme=["ink","reef"], file=f"portable/divejournal/{name}.png",
        preview=f"portable/divejournal/{name}.png", version="0.1.0", style="pixel-art",
        source="source/divejournal.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




opening=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    feather(frame)
    keyline()
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'oyster.png').tobytes()
    unique.add(cell.tobytes())
    opening.paste(cell,(32*frame,0))
assert len(unique)==8
opening.save(out/"opening.png")
records["divejournal.oyster"]["animations"]={"feather":dict(file="portable/divejournal/opening.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"divejournal.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Ink Pearl Diving Icons   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"divejournal-v0.1.0-contact-sheet.png")

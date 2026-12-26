"""Draw sixteen prayerchime sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/prayerchime")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["bell","lantern","gate","flags","lion","crane","hare","turtle","ram","serpent","lotus","scroll","offering","incense","peak","shrine"]):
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
    tile,rain,brass,marble,ash="#18394d","#36b1a0","#e78e3e","#c9c7d1","#605977"
    def swing(f):
        d=[0,3,5,3,0,-3,-5,-3][f]
        t=[-2,0,2,3,2,0,-2,-3][f]
        rect(5,3,22,3,soil)
        line([(16,5),(16+d//2,12)],brass,3)
        oval(14+d+t,21,5,6,red)
        poly([(12+d//2,10),(20+d//2,10),(24+d,23),(8+d,23)],brass)
        line([(10+d,20),(22+d,20)],sun)
        rect(7+d,22,18,3,sun)
        rect(14+d//2,12,3,5,cream)
    if name=="bell": swing(0)
    elif name=="lantern":
        rect(14,5,4,23,soil)
        rect(8,9,16,13,red)
        rect(12,10,8,11,sun)
        poly([(5,10),(16,3),(27,10)],rain)
        rect(6,21,20,3,tile)
    elif name=="gate":
        for x in (7,21):
            rect(x,7,4,21,red)
            rect(x-1,22,6,6,ash)
        rect(4,10,24,4,brass)
        poly([(2,4),(16,7),(29,4),(26,10),(5,10)],rain)
        rect(13,10,6,8,sun)
    elif name=="flags":
        for x in (3,27):rect(x,4,2,24,brass)
        rect(4,8,24,2,cream)
        for i,c in enumerate((red,rain,sun,marble)):
            rect(6+i*5,9,4,10+i%2*3,c)
    elif name=="lion":
        oval(3,3,26,25,ash)
        rect(8,8,16,14,marble)
        rect(11,17,10,9,cream)
        for x in (9,19):rect(x,11,4,3,tile)
        rect(13,16,6,4,soil)
        rect(14,4,4,5,sun)
    elif name=="crane":
        line([(13,15),(16,27)],tile,3)
        poly([(3,6),(14,13),(23,5),(19,19),(10,22)],marble)
        rect(18,8,4,10,cream)
        rect(18,5,7,5,red)
        rect(23,8,7,2,brass)
    elif name=="hare":
        for x in (7,18):
            rect(x,3,6,13,marble)
            rect(x+2,5,2,9,red)
        oval(5,12,21,17,marble)
        for x in (10,19):rect(x,16,3,4,tile)
        rect(14,21,4,3,pink)
    elif name=="turtle":
        for x in (7,19):
            for y in (6,21):rect(x,y,6,6,tile)
        oval(6,7,20,19,rain)
        rect(12,3,8,6,moss)
        rect(12,13,8,8,sun)
    elif name=="ram":
        rect(9,7,14,21,ash)
        for x in (2,18):
            oval(x,4,12,15,brass)
            oval(x+3,8,6,7,sun)
        rect(12,20,8,5,tile)
        for x in (11,18):rect(x,15,3,3,rain)
    elif name=="serpent":
        oval(4,20,24,8,tile)
        line([(16,21),(20,17),(14,9)],rain,5)
        oval(7,3,17,11,rain)
        for x in (10,18):rect(x,6,3,3,sun)
        line([(15,11),(11,17)],red)
    elif name=="lotus":
        oval(3,17,26,10,rain)
        for x,h in ((5,12),(15,5),(25,12)):
            poly([(x,h),(x-3,17),(16,22),(x+3,16)],pink if x==15 else red)
        oval(12,16,8,7,sun)
    elif name=="scroll":
        rect(8,5,16,21,cream)
        for y in (4,24):rect(5,y,22,4,brass)
        for y in (11,16):rect(12,y,9,2,soil)
        rect(15,10,2,12,red)
    elif name=="offering":
        for x in (8,14,20):oval(x,8,8,10,red)
        poly([(3,14),(29,14),(21,23),(11,23)],brass)
        rect(9,22,14,4,soil)
        rect(3,14,26,3,sun)
    elif name=="incense":
        for i in range(3):
            x=8+7*i
            rect(x,11,2,12,red)
            line([(x,10),(x+3,7),(x,3)],ash)
        rect(5,20,22,7,rain)
        rect(4,20,24,2,tile)
    elif name=="peak":
        poly([(2,27),(13,3),(21,16),(24,12),(29,27)],ash)
        poly([(8,13),(13,3),(19,13),(14,11),(11,15)],marble)
        rect(3,24,26,4,rain)
    else:
        rect(6,10,20,18,red)
        rect(12,15,8,13,tile)
        for y,w in ((5,16),(10,22),(15,26)):
            rect(16-w//2,y,w,4,rain)
        rect(14,2,4,6,brass)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["prayerchime."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["cliff","monastery","guardian",name],
        theme=["cliff","monastery"], file=f"portable/prayerchime/{name}.png",
        preview=f"portable/prayerchime/{name}.png", version="0.1.0", style="pixel-art",
        source="source/prayerchime.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




chime=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    swing(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'bell.png').tobytes()
    unique.add(cell.tobytes())
    chime.paste(cell,(32*frame,0))
assert len(unique)==8
chime.save(out/"chime.png")
records["prayerchime.bell"]["animations"]={"swing":dict(file="portable/prayerchime/chime.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"prayerchime.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Cliff Monastery Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"prayerchime-v0.1.0-contact-sheet.png")

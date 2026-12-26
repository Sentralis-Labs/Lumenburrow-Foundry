"""Draw sixteen farecard sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/farecard")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["ticket","local","express","tour","mail","repair","plow","track","crossing","park","stop","signal","gantry","bell","route","token"]):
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
    violet,cyan,glass,rose,night="#6950af","#32e3db","#175788","#eb3879","#271943"
    def stamp(f):
        rect(3,11,26,15,cream)
        rect(4,13,6,11,rose)
        for y in range(12,26,3):rect(12,y,1,2,violet)
        for y in (14,18,22):rect(15,y,10,2,sun)
        y=[3,4,7,10,11,9,6,4][f]
        if f>=4:oval(16,14,9,9,night);oval(18,16,5,5,cyan)
        rect(17,y,7,7,glass)
        rect(14,y+5,13,3,violet)
    def cab(c):
        for x in (8,20):rect(x,24,4,4,night)
        rect(5,8,22,17,c)
        rect(7,10,18,8,glass)
        rect(15,10,2,8,night)
        for x in (8,20):rect(x,20,4,3,cream)
        rect(4,7,24,2,violet)
    def rail():
        for y in (5,11,17,23):rect(3,y,26,4,violet)
        for x in (7,22):rect(x,3,3,26,cyan)
    if name=="ticket":stamp(0)
    elif name=="local":
        cab(rose)
        rect(11,4,10,4,cream)
    elif name=="express":
        cab(violet)
        rect(6,3,20,4,cyan)
        for x in (11,19):rect(x,3,2,4,night)
    elif name=="tour":
        rect(4,20,24,4,cyan)
        for x in (6,15,24):
            rect(x,6,2,14,sun)
            rect(x-1,23,4,4,night)
            rect(x-2,15,5,4,rose)
        rect(3,5,26,3,violet)
    elif name=="mail":
        cab(sun)
        rect(8,10,16,10,cream)
        line([(8,10),(16,16),(23,10)],rose)
    elif name=="repair":
        rect(3,20,26,5,rose)
        rect(4,12,8,8,glass)
        line([(13,20),(25,8)],violet,3)
        line([(13,8),(25,20)],violet,3)
        rect(11,5,17,4,sun)
        for x in (6,21):oval(x,23,5,5,night)
    elif name=="plow":
        cab(cyan)
        poly([(3,18),(16,22),(28,18),(28,25),(16,29),(3,25)],rose)
        rect(15,22,2,7,violet)
    elif name=="track":rail()
    elif name=="crossing":
        rail()
        for y in (8,13,18,23):rect(4,y,24,3,cream)
    elif name=="park":
        rail()
        for x,y in ((4,10),(15,6),(21,19)):
            rect(x+2,y,2,9,moss)
            oval(x,y,7,6,sun)
    elif name=="stop":
        rect(6,6,3,22,night)
        rect(23,6,3,22,night)
        rect(3,4,26,4,rose)
        rect(9,9,14,11,glass)
        for y in (11,14,17):rect(11,y,9,1,cyan)
    elif name=="signal":
        rect(14,21,4,8,violet)
        rect(10,3,12,21,night)
        for i,c in enumerate((rose,sun,cyan)):oval(13,4+i*6,6,6,c)
    elif name=="gantry":
        for x in (4,25):rect(x,6,3,22,violet)
        rect(3,5,26,4,cyan)
        poly([(15,7),(10,18),(15,18),(12,26),(23,14),(18,14),(21,7)],sun)
    elif name=="bell":
        oval(13,21,7,7,rose)
        oval(8,6,16,18,sun)
        rect(5,20,22,4,wood)
        rect(14,3,4,6,sun)
    elif name=="route":
        line([(6,25),(6,15),(19,15),(25,6)],violet,4)
        for x,y in ((6,25),(6,15),(19,15),(25,6)):oval(x-3,y-3,7,7,rose);oval(x-1,y-1,3,3,cream)
    else:
        oval(4,4,24,24,wood)
        oval(6,5,20,20,sun)
        rect(10,9,12,4,cream)
        rect(14,12,4,10,cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["farecard."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["electric","tram","transport",name],
        theme=["electric","tram"], file=f"portable/farecard/{name}.png",
        preview=f"portable/farecard/{name}.png", version="0.1.0", style="pixel-art",
        source="source/farecard.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




stamping=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    stamp(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'ticket.png').tobytes()
    unique.add(cell.tobytes())
    stamping.paste(cell,(32*frame,0))
assert len(unique)==8
stamping.save(out/"stamping.png")
records["farecard.ticket"]["animations"]={"stamp":dict(file="portable/farecard/stamping.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"farecard.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Electric Streetcar Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"farecard-v0.1.0-contact-sheet.png")

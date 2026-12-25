"""Draw sixteen jamdrop sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/jamdrop")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["kettle","peach","blossom","espalier","ladder","stone","sling","wash","masher","ladle","jam","label","cool","funnel","toast","shelf"]):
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
    def fruit(x,y):
        oval(x-7,y-5,9,11,red)
        oval(x-3,y-5,10,11,pink)
        line([(x,y-4),(x-2,y-9)],soil)
        oval(x,y-9,6,4,moss)
        rect(x+2,y-3,3,2,cream)
    def simmer(f):
        oval(6,11,20,16,wood)
        rect(3,14,26,4,sun)
        oval(6,11,20,7,berry)
        for i in range(3):
            t=(f+3*i)%8
            x=9+i*5+t%2
            oval(x,13-t,3+(t%3),3+(t%3),pink if i==1 else red)
            rect(x+1,13-t,1,1,cream)
        rect(11,20,10,3,sun)
    if name=="kettle": simmer(0)
    elif name=="peach":
        fruit(14,17)
        fruit(20,21)
    elif name=="blossom":
        line([(6,26),(16,14),(24,5)],wood,3)
        for x,y in [(5,10),(13,5),(17,12),(10,16)]: oval(x,y,10,9,pink)
        oval(12,12,6,6,sun)
    elif name=="espalier":
        for x in (5,25): rect(x,4,3,24,wood)
        for y in (9,17): rect(5,y,22,2,sun)
        for x in (8,16,24):
            line([(16,25),(x,7)],sage,2)
            oval(x-2,6,5,6,red)
    elif name=="ladder":
        for s in (-1,1): line([(16+s*8,26),(16+s*5,4)],teal,3)
        for i in range(5): rect(11-i,6+4*i,11+i*2,2,wood)
    elif name=="stone":
        oval(7,5,18,22,soil)
        oval(8,5,15,19,wood)
        for i in range(3): line([(10+i*3,14),(14+i*3,10)],sun)
    elif name=="sling":
        oval(6,4,20,21,wood)
        oval(8,7,16,17,cream)
        fruit(16,17)
        oval(5,16,22,12,moss)
        rect(4,16,24,4,teal)
    elif name=="wash":
        rect(13,18,6,8,teal)
        oval(5,13,22,9,moss)
        fruit(13,14)
        line([(24,14),(24,5),(17,5),(17,10)],wood,3)
    elif name=="masher":
        line([(7,26),(24,8)],cream,4)
        line([(17,16),(25,7)],wood,6)
        line([(4,20),(12,28)],moss,4)
    elif name=="ladle":
        line([(10,22),(24,6)],sun,3)
        oval(4,15,13,12,wood)
        oval(5,14,11,7,berry)
        rect(8,16,4,2,pink)
    elif name=="jam":
        oval(7,8,18,19,red)
        rect(7,13,18,8,cream)
        rect(8,5,16,5,wood)
        rect(8,5,16,2,sun)
        oval(12,14,8,6,moss)
    elif name=="label":
        rect(4,8,24,17,moss)
        rect(6,10,20,13,cream)
        oval(9,12,7,9,red)
        for y in (13,17): rect(17,y,6,2,wood)
    elif name=="cool":
        rect(5,10,22,14,wood)
        for x in (7,12,17,22): rect(x,7,3,20,soil)
        for y in (9,22): rect(4,y,24,3,moss)
    elif name=="funnel":
        poly([(4,7),(28,7),(18,20),(18,26),(14,26),(14,20)],teal)
        oval(4,5,24,8,moss)
        oval(8,7,16,5,red)
    elif name=="toast":
        rect(7,11,18,16,wood)
        oval(5,5,22,14,wood)
        rect(10,11,12,13,sun)
        oval(8,8,16,13,sun)
        oval(10,11,11,11,red)
        rect(13,13,4,2,pink)
    else:
        for y in (6,14): rect(6,y,20,7,soil)
        for x in (8,14,20):
            rect(x,8,4,5,red)
            rect(x,16,4,5,moss)
        for y in (4,13,22): rect(4,y,24,3,wood)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["jamdrop."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["peach","jam","orchard",name],
        theme=["peach","preserve"], file=f"portable/jamdrop/{name}.png",
        preview=f"portable/jamdrop/{name}.png", version="0.1.0", style="pixel-art",
        source="source/jamdrop.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




bubble=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    simmer(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'kettle.png').tobytes()
    unique.add(cell.tobytes())
    bubble.paste(cell,(32*frame,0))
assert len(unique)==8
bubble.save(out/"bubble.png")
records["jamdrop.kettle"]["animations"]={"simmer":dict(file="portable/jamdrop/bubble.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"jamdrop.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Peach Preserving Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"jamdrop-v0.1.0-contact-sheet.png")

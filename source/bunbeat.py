"""Draw sixteen bunbeat sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/bunbeat")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["baker","loaf","pie","jam","mill","oven","rolling","rack","flour","egg","mixer","whisk","butter","pretzel","berries","apron"]):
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
    slate,fur,apron,wheat,cherry,ash,icing="#404057","#827785","#277965","#efa750","#d94760","#aba1a0","#fff5de"
    def push(f):
        y=[0,1,2,3,3,2,1,0][f]
        x=[0,1,2,1,0,-1,-2,-1][f]
        rect(8,11+y,16,12,apron)
        for a in (6,20):oval(a,3+y,7,7,slate)
        oval(6,4+y,21,13,icing)
        for a in (10,19):
            rect(a,7+y,4,8,slate)
            rect(a+1,9+y,2,2,icing)
        rect(14,13+y,5,3,ink)
        rect(3,24,26,5,wood)
        oval(9+x-y,17+y,14+y*2,10-y,wheat)
        oval(10+x-y,18+y,11+y*2,6-y,cream)
        for a in (6,19): oval(a+x,15+y,7,6,fur)
    if name=="baker": push(0)
    elif name=="loaf":
        oval(3,8,26,17,wood)
        oval(4,6,24,15,wheat)
        for x in range(9,24,5):line([(x,8),(x-3,14)],cream,3)
    elif name=="pie":
        oval(3,7,26,19,wood)
        oval(4,5,24,17,wheat)
        oval(7,7,18,13,cherry)
        for x in (11,16,21):line([(x,8),(x-3,18)],cream)
    elif name=="jam":
        oval(6,7,20,22,cherry)
        rect(7,5,18,6,icing)
        rect(6,15,20,8,cream)
        oval(13,16,6,6,red)
    elif name=="mill":
        rect(8,14,16,14,wood)
        poly([(5,5),(26,5),(21,15),(11,15)],wheat)
        oval(11,16,10,10,soil)
        line([(16,21),(23,15)],slate,3)
    elif name=="oven":
        oval(3,5,26,24,wood)
        oval(8,11,16,16,slate)
        poly([(10,23),(14,14),(17,19),(21,16),(21,24)],red)
        rect(3,24,26,4,soil)
    elif name=="rolling":
        line([(5,26),(26,5)],soil,4)
        line([(9,22),(22,9)],wood,10)
        line([(7,20),(20,7)],wheat,3)
    elif name=="rack":
        for x in (4,24):rect(x,4,4,24,soil)
        for y in (10,17,24):
            for x in (9,16):oval(x,y-5,7,6,wood)
            rect(5,y,22,3,apron)
    elif name=="flour":
        oval(6,8,20,21,cream)
        rect(8,4,16,8,wheat)
        rect(9,10,14,2,soil)
        line([(16,15),(16,24)],wood)
        for y in (15,19):line([(12,y),(16,y+3),(20,y)],wood)
    elif name=="egg":
        oval(3,9,26,15,wood)
        for x in (5,12,19):oval(x,6,8,12,icing)
        rect(4,15,24,9,wheat)
    elif name=="mixer":
        rect(19,6,7,21,apron)
        rect(6,5,19,7,sage)
        rect(11,10,3,10,ash)
        oval(4,16,17,11,ash)
        rect(4,24,24,4,apron)
    elif name=="whisk":
        for x in (4,9,14):
            draw.ellipse((x,4,x+10,19),outline=ash,width=2)
        rect(12,17,6,12,wood)
    elif name=="butter":
        oval(3,12,26,14,apron)
        rect(7,10,18,10,wheat)
        rect(7,7,18,7,sun)
    elif name=="pretzel":
        for x in (3,13): draw.ellipse((x,6,x+15,24),outline=wood,width=4)
        line([(9,8),(22,26)],soil,3)
        line([(23,8),(10,26)],wood,3)
    elif name=="berries":
        for x,y in ((6,13),(15,15),(12,7)):oval(x,y,11,11,cherry)
        oval(17,4,10,6,apron)
    else:
        rect(5,12,22,16,wood)
        poly([(11,12),(17,4),(25,12)],wheat)
        rect(9,12,14,16,apron)
        oval(13,14,7,7,sage)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["bunbeat."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["cozy","bakery","badger",name],
        theme=["cozy","bakery"], file=f"portable/bunbeat/{name}.png",
        preview=f"portable/bunbeat/{name}.png", version="0.1.0", style="pixel-art",
        source="source/bunbeat.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




knead=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    push(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'baker.png').tobytes()
    unique.add(cell.tobytes())
    knead.paste(cell,(32*frame,0))
assert len(unique)==8
knead.save(out/"knead.png")
records["bunbeat.baker"]["animations"]={"push":dict(file="portable/bunbeat/knead.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"bunbeat.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Badger Bakery Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"bunbeat-v0.1.0-contact-sheet.png")

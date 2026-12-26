"""Draw sixteen chillcone sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/chillcone")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["cone","counter","case","booth","fountain","stool","sign","split","floatcup","parfait","waffle","sundae","twist","spoon","cherries","menu"]):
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
    cherry,jam,vanilla,mint,steel,cola,butter="#fd5473","#a02762","#fff7cf","#7be4db","#275078","#6d3441","#f4b962"
    def melt(f):
        poly([(8,13),(23,13),(16,28)],wood)
        for j in range(3):rect(10+j,15+3*j,12-j*2,2,butter)
        oval(6,4,19,12,cherry);oval(9,5,7,4,pink)
        rect(7,12,4,4+f//2,jam);oval(8,16+f,3,4,cherry)
        oval(19,11,6,5,jam)
    def base():
        rect(5,15,22,12,teal);rect(4,14,24,3,mint)
        for v in [21,24]:rect(7,v,18,1,steel)
    def dish():
        rect(14,20,4,6,steel);rect(9,24,14,3,mint)
        poly([(4,13),(28,13),(22,21),(10,21)],teal)
    if name=="cone":melt(0)
    elif name=="counter":
        base();rect(3,10,26,5,vanilla);rect(3,14,26,1,cherry)
    elif name=="case":
        base();rect(5,5,22,10,steel);rect(3,4,26,4,teal)
        for j,c in enumerate([butter,cherry,cola,mint,pink]):rect(6+j*4,10,3,6,c)
    elif name=="booth":
        for u in (3,22):rect(u,7,7,18,jam);rect(u,17,7,6,cherry)
        rect(14,14,4,12,steel);rect(8,12,16,4,vanilla)
    elif name=="fountain":
        base();rect(7,4,18,11,jam);rect(6,4,20,5,steel)
        for j in range(4):rect(8+4*j,6,3,5,mint)
        rect(7,14,18,2,ink)
    elif name=="stool":
        rect(14,11,4,15,mint);oval(7,22,18,6,teal);oval(4,5,24,10,jam);oval(5,5,22,7,cherry)
    elif name=="sign":
        rect(14,13,4,14,steel);rect(9,25,14,2,teal)
        poly([(8,10),(23,10),(16,21)],butter)
        oval(8,3,15,10,cherry);rect(13,2,4,4,jam)
    elif name=="split":
        oval(3,14,26,10,teal);oval(4,12,24,9,butter)
        for j,c in enumerate([cola,vanilla,cherry]):
            oval(5+j*7,9,8,9,c);oval(7+j*7,6,4,4,jam)
    elif name=="floatcup":
        line([(17,16),(23,4),(28,4)],jam)
        poly([(7,11),(24,11),(21,27),(10,27)],cola)
        oval(8,6,15,10,vanilla);rect(10,19,11,2,butter)
    elif name=="parfait":
        dish()
        for j in range(4):rect(6,6+2*j,20,2,cherry if j%2 else vanilla)
        for u in (8,14,20):oval(u,3,5,5,jam)
    elif name=="waffle":
        oval(3,11,26,16,mint);rect(6,9,20,15,wood)
        for j in range(4):
            for k in range(3):rect(7+5*j,10+k*5,4,4,butter)
        oval(7,6,10,9,vanilla);oval(15,7,9,9,cola)
    elif name=="sundae":
        dish()
        for u in (5,17):oval(u,8,10,9,mint)
        oval(10,5,12,10,cola);oval(14,2,5,5,cherry)
    elif name=="twist":
        rect(8,17,16,10,teal);rect(7,17,18,3,mint)
        for j in range(5):oval(7+2*j,14-3*j,18-j*3,6,pink if j%2 else vanilla)
    elif name=="spoon":
        line([(7,25),(20,12)],steel,4);oval(14,4,12,13,mint);oval(16,6,8,8,teal)
    elif name=="cherries":
        line([(8,21),(18,5),(23,20)],teal);oval(4,14,11,11,jam);oval(16,16,12,11,cherry);oval(9,4,11,5,mint)
    else:
        rect(5,7,22,19,steel);rect(7,9,18,15,mint)
        for v in (11,16,21):rect(9,v,8,2,teal);rect(20,v,3,2,jam)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["chillcone."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["retro","dessert","parlor",name],
        theme=["retro","dessert"], file=f"portable/chillcone/{name}.png",
        preview=f"portable/chillcone/{name}.png", version="0.1.0", style="pixel-art",
        source="source/chillcone.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




dripping=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    melt(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'cone.png').tobytes()
    unique.add(cell.tobytes())
    dripping.paste(cell,(32*frame,0))
assert len(unique)==8
dripping.save(out/"dripping.png")
records["chillcone.cone"]["animations"]={"melt":dict(file="portable/chillcone/dripping.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"chillcone.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Ice Cream Parlor Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"chillcone-v0.1.0-contact-sheet.png")

"""Draw sixteen otterloot sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/otterloot")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["float","pup","sleep","angler","lookout","creel","trout","rod","worm","bucket","reed","pearl","hook","shelter","rack","paw"]):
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
    dark,fur,belly,water,reed="#432935","#975234","#efbe79","#41bbc0","#bad458"
    def bobber(f):
        y=[6,7,9,11,12,11,9,7][f]
        rect(15,y-3,2,12,dark)
        oval(10,y+3,12,12,red)
        rect(10,y+8,12,3,cream)
        rect(13,y+4,3,2,pink)
        for x,k in ((4,0),(11,1),(19,2)):
            rect(x,20+((f+k)%3),7,2,water)
        rect(9+f,25,7,2,sky)
    def face(x,y,sleep):
        for j in (x,x+14):oval(j,y,6,7,dark)
        oval(x,y+1,20,15,fur)
        oval(x+3,y+8,14,7,belly)
        for j in (x+4,x+13):
            rect(j,y+6,3,1 if sleep else 3,dark)
            if not sleep:rect(j,y+6,1,1,cream)
        rect(x+8,y+9,4,2,dark)
        for j in (x,x+15):
            rect(j,y+10,5,1,cream)
            rect(j,y+12,5,1,cream)
    if name=="float": bobber(0)
    elif name=="pup":
        oval(7,13,18,16,fur)
        face(6,3,False)
        oval(10,19,12,9,"#817681")
        for x in (6,21):oval(x,19,5,6,dark)
    elif name=="sleep":
        oval(5,12,23,14,fur)
        oval(12,15,13,8,belly)
        face(3,6,True)
        rect(6,25,19,2,water)
    elif name=="angler":
        face(6,3,False)
        oval(4,18,18,9,water)
        poly([(19,22),(27,17),(27,27)],teal)
        rect(7,20,2,2,dark)
        for x in (9,17):oval(x,16,5,5,dark)
    elif name=="lookout":
        oval(9,8,14,21,fur)
        oval(12,14,8,14,belly)
        face(6,2,False)
        for x in (7,20):oval(x,19,5,8,dark)
    elif name=="creel":
        oval(6,3,20,20,dark)
        oval(9,6,14,14,cream)
        oval(4,11,24,18,wood)
        for i in range(3):rect(6,15+i*4,20,2,belly)
        for x in (10,19):rect(x,12,2,14,soil)
        oval(7,9,18,5,dark)
    elif name=="trout":
        poly([(16,16),(26,7),(25,23)],teal)
        oval(3,10,20,13,water)
        oval(6,16,14,6,sky)
        rect(6,14,3,3,dark)
        for x in (12,16):rect(x,13,2,2,cream)
        poly([(10,11),(16,6),(17,12)],teal)
    elif name=="rod":
        line([(5,27),(17,5),(23,4)],wood,3)
        line([(23,4),(25,24)],teal,1)
        oval(5,19,9,9,dark)
        oval(7,21,5,5,sun)
        oval(22,17,6,7,red)
    elif name=="worm":
        line([(5,23),(9,12),(16,21),(23,8)],berry,6)
        line([(5,23),(9,12),(16,21),(23,8)],pink,3)
        oval(19,4,9,9,pink)
        rect(24,6,2,3,dark)
    elif name=="bucket":
        oval(6,4,20,18,soil)
        oval(8,6,16,14,cream)
        poly([(4,12),(27,12),(24,27),(7,27)],wood)
        for y in (15,22):rect(6,y,20,3,dark)
        oval(4,9,24,6,belly)
        oval(6,10,20,4,water)
    elif name=="reed":
        for x,y in [(6,11),(14,3),(22,7)]:
            rect(x+1,y,2,27-y,moss)
            oval(x-1,y,6,10,soil)
            line([(x+2,26),(x-3,18)],reed,2)
        rect(4,26,23,2,water)
    elif name=="pearl":
        oval(4,4,24,20,plum)
        for x in (7,13,19,25):line([(16,21),(x,8)],pink,2)
        oval(3,18,26,10,berry)
        oval(10,12,12,12,cream)
        rect(12,14,4,3,"#ffffff")
    elif name=="hook":
        oval(17,3,9,9,teal)
        oval(20,6,3,3,sky)
        line([(21,10),(21,22),(17,26),(11,26),(7,22),(7,16)],teal,4)
        poly([(4,19),(6,12),(12,19)],water)
    elif name=="shelter":
        for x in (6,22):rect(x,13,4,15,soil)
        for j in range(3):
            poly([(3+j,16-j*4),(9+j,7-j*2),(22-j,7-j*2),(28-j,16-j*4)],belly if j==1 else wood)
        rect(10,4,12,2,sun)
    elif name=="rack":
        for x in (5,24):rect(x,4,3,24,wood)
        rect(3,7,26,3,soil)
        for x in (9,14,19):
            rect(x,9,2,12,cream)
            oval(x-1,13,4,10,water)
            rect(x,20,2,2,dark)
    else:
        for x in (6,14,22):oval(x,6 if x==14 else 9,5,7,soil)
        oval(8,16,17,11,fur)
        oval(11,17,11,7,belly)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["otterloot."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["otter","river","fishing",name],
        theme=["otter","river"], file=f"portable/otterloot/{name}.png",
        preview=f"portable/otterloot/{name}.png", version="0.1.0", style="pixel-art",
        source="source/otterloot.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




bob=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    bobber(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'float.png').tobytes()
    unique.add(cell.tobytes())
    bob.paste(cell,(32*frame,0))
assert len(unique)==8
bob.save(out/"bob.png")
records["otterloot.float"]["animations"]={"bobber":dict(file="portable/otterloot/bob.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"otterloot.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"River Otter Fishing Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"otterloot-v0.1.0-contact-sheet.png")

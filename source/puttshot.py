"""Draw sixteen puttshot sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/puttshot")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["putt","tee","bend","aim","bridge","slalom","cup","mill","loop","castle","rotor","tunnel","gate","club","score","ball"]):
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
    white="#fffdf3"
    def shot(f):
        rect(3,20,26,7,moss)
        rect(3,20,26,2,sage)
        oval(20,20,8,4,ink)
        rect(23,5,2,16,soil)
        poly([(23,4),(13,8),(23,11)],red)
        x=[4,7,11,15,18,20,21,22][f]
        oval(x,16+max(f-4,0),5,5-max(f-5,0),white)
    if name=="putt": shot(0)
    elif name=="tee":
        rect(3,5,26,22,moss)
        rect(9,16,14,8,teal)
        for x in (5,24): rect(x,14,3,4,sun)
        oval(14,16,5,5,white)
    elif name=="bend":
        line([(10,27),(10,10),(28,10)],sage,11)
        line([(10,27),(10,10),(28,10)],moss,8)
        line([(6,14),(14,6)],red,3)
    elif name=="aim":
        rect(6,3,20,26,moss)
        for y in (5,12,19): line([(11,y+4),(16,y),(21,y+4)],white)
    elif name=="bridge":
        rect(3,19,26,8,moss)
        line([(4,22),(14,13),(18,13),(27,22)],wood,5)
        line([(5,18),(5,10),(26,10),(26,18)],red,2)
    elif name=="slalom":
        rect(6,3,20,26,moss)
        for x,y in [(9,5),(17,13),(9,20)]:
            oval(x,y,7,7,red)
            oval(x+2,y+2,3,3,sun)
    elif name=="cup":
        oval(3,19,26,9,moss)
        oval(12,21,8,5,ink)
        rect(15,5,2,18,teal)
        poly([(17,4),(28,8),(17,13)],red)
    elif name=="mill":
        poly([(7,27),(11,10),(20,10),(24,27)],wood)
        rect(13,21,6,6,ink)
        for a in (5,25): line([(a,5),(30-a,22)],red,4)
        oval(12,10,7,7,sun)
    elif name=="loop":
        oval(5,4,22,23,red)
        oval(8,7,16,17,sun)
        oval(10,9,12,13,(0,0,0,0))
        rect(3,24,26,4,soil)
    elif name=="castle":
        rect(4,17,24,5,teal)
        for x in (4,21):
            rect(x,11,7,16,teal)
            poly([(x-2,12),(x+3,4),(x+8,12)],red)
            rect(x+2,14,3,5,ink)
    elif name=="rotor":
        for x,y in [(16,5),(5,22),(26,22)]:
            line([(16,15),(x,y)],sun,3)
            oval(x-3,y-3,7,7,red)
        oval(12,11,9,9,wood)
    elif name=="tunnel":
        oval(3,6,26,22,moss)
        rect(3,16,26,11,moss)
        oval(8,11,16,16,teal)
        rect(8,18,16,10,teal)
        oval(14,21,5,5,white)
    elif name=="gate":
        for x in (4,24): rect(x,7,4,20,teal)
        for x in range(9,24,3): rect(x,10,2,5+abs(15-x),sun)
        rect(3,6,26,6,red)
    elif name=="club":
        line([(7,25),(23,5)],teal,3)
        line([(18,11),(24,4)],wood,4)
        rect(5,23,12,5,ink)
    elif name=="score":
        rect(6,4,20,24,teal)
        rect(8,6,16,20,white)
        for y in (9,14,19):
            rect(10,y,6,2,wood)
            rect(19,y,3,2,red)
    else:
        oval(5,5,22,22,teal)
        oval(6,6,19,19,white)
        for x,y in [(10,15),(13,20),(18,17),(20,12)]: oval(x,y,3,3,"#aac2cc")
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["puttshot."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["golf","sport","course",name],
        theme=["golf","sport"], file=f"portable/puttshot/{name}.png",
        preview=f"portable/puttshot/{name}.png", version="0.1.0", style="pixel-art",
        source="source/puttshot.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




putting=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    shot(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'putt.png').tobytes()
    unique.add(cell.tobytes())
    putting.paste(cell,(32*frame,0))
assert len(unique)==8
putting.save(out/"putting.png")
records["puttshot.putt"]["animations"]={"shot":dict(file="portable/puttshot/putting.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"puttshot.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Mini Golf Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"puttshot-v0.1.0-contact-sheet.png")

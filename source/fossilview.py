"""Draw sixteen fossilview sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/fossilview")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["lens","footprint","skull","spine","wing","tusks","amber","shell","arch","rope","map","pass","torch","brush","tray","time"]):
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
    bone,blue,brass,stone="#fff5cc","#31506b","#cf8842","#856e63"
    def glass(f):
        rect(5,7,21,18,stone)
        line([(7,18),(13,11),(20,17),(23,12)],bone,2)
        x=[9,10,13,16,19,18,15,12][f]
        y=[15,12,10,10,13,16,18,18][f]
        line([(x+4,y+4),(x+8,y+8)],brass,4)
        oval(x-6,y-6,13,13,teal)
        oval(x-4,y-4,9,9,sage)
        line([(x-3,y+2),(x+3,y-2)],bone,3)
    if name=="lens": glass(0)
    elif name=="footprint":
        oval(5,5,22,22,stone)
        oval(12,13,9,10,ink)
        for x in (9,16,23): line([(16,19),(x,10)],ink,3)
    elif name=="skull":
        oval(4,6,19,14,bone)
        rect(15,12,13,7,bone)
        rect(9,18,3,7,brass)
        rect(10,22,17,3,bone)
        oval(8,9,7,7,blue)
        rect(23,14,3,2,soil)
    elif name=="spine":
        for i in range(4):
            x=7+i*6
            line([(x,17),(x-2,6+i*2)],bone,3)
            oval(x-4,15,8,8,brass)
            oval(x-3,15,6,5,bone)
    elif name=="wing":
        for s in (-1,1):
            line([(16,16),(16+s*9,6),(16+s*12,19)],teal,3)
            line([(16,16),(16+s*9,6),(16+s*12,19)],bone,1)
            line([(16+s*9,6),(16+s*5,21)],blue,2)
        rect(14,10,5,15,wood)
    elif name=="tusks":
        oval(8,4,16,13,blue)
        for s in (-1,1):
            line([(16+4*s,14),(16+6*s,25),(16+11*s,22),(16+12*s,17)],wood,3)
            oval(14+s*4,7,4,5,cream)
    elif name=="amber":
        poly([(12,4),(22,7),(27,18),(17,28),(6,24),(5,12)],wood)
        oval(8,8,15,16,sun)
        line([(13,12),(18,20)],ink,3)
        line([(19,13),(11,19)],soil)
    elif name=="shell":
        oval(4,4,23,23,teal)
        line([(24,20),(19,24),(10,22),(7,13),(14,7),(22,10),(21,17),(15,19),(12,15),(16,13)],cream,3)
    elif name=="arch":
        for x in (5,21):
            rect(x,6,6,19,stone)
            rect(x-1,23,8,4,bone)
            rect(x+2,8,2,15,cream)
        rect(3,4,26,5,brass)
        rect(13,5,6,6,teal)
    elif name=="rope":
        line([(6,10),(15,17),(26,10)],red,3)
        for x in (6,25):
            rect(x-1,10,3,14,stone)
            oval(x-3,6,7,7,sun)
            rect(x-4,23,9,3,cream)
    elif name=="map":
        for x,y in [(5,6),(12,9),(19,5)]:
            rect(x,y,7,18,cream if x!=12 else sun)
        line([(8,17),(14,14),(20,18),(23,10)],teal)
    elif name=="pass":
        rect(9,4,14,4,sage)
        rect(7,8,18,19,teal)
        rect(9,10,14,15,bone)
        oval(13,11,7,7,brass)
        rect(11,20,10,2,soil)
    elif name=="torch":
        line([(8,25),(22,11)],blue,7)
        line([(7,23),(21,9)],teal,3)
        oval(15,5,12,12,brass)
        oval(18,6,9,8,sun)
    elif name=="brush":
        line([(6,26),(21,11)],wood,5)
        poly([(14,10),(20,3),(28,12),(21,18)],teal)
        line([(14,10),(21,17)],soil,3)
    elif name=="tray":
        rect(4,8,24,16,wood)
        for x in (6,13,20):
            rect(x,10,6,12,soil)
            oval(x,13,6,7,bone)
    else:
        rect(6,4,20,23,teal)
        for i in range(4):
            oval(8,7+5*i,4,4,sun)
            rect(14,8+5*i,9,2,cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["fossilview."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["museum","fossil","nature",name],
        theme=["museum","history"], file=f"portable/fossilview/{name}.png",
        preview=f"portable/fossilview/{name}.png", version="0.1.0", style="pixel-art",
        source="source/fossilview.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




scan=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    glass(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'lens.png').tobytes()
    unique.add(cell.tobytes())
    scan.paste(cell,(32*frame,0))
assert len(unique)==8
scan.save(out/"scan.png")
records["fossilview.lens"]["animations"]={"glass":dict(file="portable/fossilview/scan.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"fossilview.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Natural History Museum Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"fossilview-v0.1.0-contact-sheet.png")

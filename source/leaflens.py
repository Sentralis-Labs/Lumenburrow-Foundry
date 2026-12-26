"""Draw sixteen leaflens sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/leaflens")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["binoculars","notebook","tracker","canister","spoor","fern","beetle","camera","telescope","pith","orchid","net","battery","tent","sample","compass"]):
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
    pine,fern,brass,glass,slate,ivory="#11504a","#5ab56f","#dd9031","#7eeddf","#323254","#fff7d5"
    def search(f):
        x=[0,1,2,1,0,-1,-2,-1][f]
        y=[0,0,1,2,2,2,1,0][f]
        rect(9+x,12+y,14,6,slate)
        for a in (4+x,17+x):
            rect(a+2,6+y,7,12,pine)
            rect(a+2,7+y,7,3,brass)
            oval(a,13+y,11,11,slate)
            oval(a+2,15+y,7,7,teal)
            rect(a+3,16+y,3,2,glass)
    if name=="binoculars": search(0)
    elif name=="notebook":
        rect(7,4,19,24,wood)
        rect(7,4,18,21,ivory)
        for i in range(4):rect(5,6+5*i,5,2,slate)
        oval(13,8,9,10,fern)
        line([(13,21),(18,13)],pine)
    elif name=="tracker":
        rect(9,3,3,10,slate)
        rect(6,9,20,19,pine)
        rect(8,11,16,9,glass)
        line([(9,16),(12,16),(15,13),(19,17),(22,14)],pine)
        for i in range(3):rect(9+i*5,22,3,3,brass)
    elif name=="canister":
        oval(8,15,16,13,slate)
        rect(8,9,16,13,teal)
        rect(7,6,18,5,brass)
        rect(11,13,4,9,glass)
    elif name=="spoor":
        oval(9,15,14,12,wood)
        for a,b in [(3,10),(9,5),(16,4),(23,8)]: oval(a,b,5,8,soil)
    elif name=="fern":
        line([(6,28),(23,5)],pine)
        for i in range(4):
            a,b=8+i*4,24-i*4
            poly([(a,b),(a-5,b-2),(a-4,b-8),(a,b-5)],fern)
            poly([(a,b),(a+4,b-3),(a+9,b-2),(a+5,b+1)],teal)
    elif name=="beetle":
        for y in (9,15,21):line([(4,y-3),(7,y+1),(24,y+1),(27,y-3)],slate)
        oval(11,4,10,9,slate)
        oval(7,9,18,19,pine)
        oval(9,10,14,16,fern)
        rect(15,10,2,17,pine)
        rect(11,12,3,4,glass)
    elif name=="camera":
        rect(9,6,12,5,slate)
        rect(3,10,26,16,pine)
        oval(10,11,14,14,slate)
        oval(12,13,10,10,teal)
        rect(14,14,4,3,glass)
        rect(5,12,4,3,brass)
    elif name=="telescope":
        for x in (7,25):line([(16,15),(x,27)],wood,3)
        line([(6,17),(24,8)],pine,7)
        line([(19,5),(24,14)],brass,4)
    elif name=="pith":
        oval(6,6,20,20,brass)
        oval(8,7,16,15,ivory)
        rect(6,16,20,4,pine)
        oval(3,19,26,6,cream)
    elif name=="orchid":
        for x,y in [(4,8),(11,3),(18,8),(7,16),(15,16)]:oval(x,y,10,11,pink)
        oval(11,10,10,12,berry)
        oval(13,12,6,6,sun)
    elif name=="net":
        line([(5,27),(16,16)],wood,4)
        oval(10,3,18,18,teal)
        oval(12,5,14,14,glass)
        for i in range(3):
            rect(14+4*i,6,1,11,teal)
            rect(13,7+4*i,12,1,teal)
    elif name=="battery":
        rect(12,4,8,5,slate)
        rect(8,7,16,21,pine)
        for i in range(3):rect(10,13+5*i,12,4,fern)
    elif name=="tent":
        poly([(3,25),(13,6),(20,6),(29,25)],pine)
        poly([(3,25),(13,6),(23,25)],brass)
        poly([(8,25),(13,14),(17,25)],slate)
    elif name=="sample":
        rect(11,4,10,5,wood)
        oval(7,10,18,18,glass)
        rect(10,8,12,8,glass)
        oval(10,16,12,10,pine)
        oval(12,17,6,6,fern)
    else:
        oval(4,4,24,24,brass)
        oval(6,6,20,20,ivory)
        poly([(9,23),(13,13),(23,9),(19,19)],red)
        poly([(9,23),(13,13),(19,19)],slate)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["leaflens."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["canopy","expedition","research",name],
        theme=["canopy","expedition"], file=f"portable/leaflens/{name}.png",
        preview=f"portable/leaflens/{name}.png", version="0.1.0", style="pixel-art",
        source="source/leaflens.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




scan=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    search(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'binoculars.png').tobytes()
    unique.add(cell.tobytes())
    scan.paste(cell,(32*frame,0))
assert len(unique)==8
scan.save(out/"scan.png")
records["leaflens.binoculars"]["animations"]={"search":dict(file="portable/leaflens/scan.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"leaflens.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Treetop Research Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"leaflens-v0.1.0-contact-sheet.png")

"""Draw sixteen loomtrim tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/loomtrim")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["spool","basket","leaves","chevron","button","check","pocket","stitch","bow","tulip","windmill","argyle","heart","mittens","acorn","braid"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    base,peach,cream,sky,teal,red,gold="#7e4c49","#dc8d63","#ffe8bb","#78c7b1","#23666c","#bb4952","#f5bd52"
    def patch(x,y,w,h,c):draw.rectangle((x,y,x+w-1,y+h-1),fill=c)
    def path(p,c=cream,w=2):draw.line(p,fill=c,width=w)
    def disk(x,y,r,c):draw.ellipse((x-r,y-r,x+r,y+r),fill=c)
    def shape(p,c):draw.polygon(p,fill=c)
    patch(0,0,32,32,base)
    patch(1,1,30,30,(red,sky,teal,peach)[i%4])
    for j in (2,29):
        for k in range(4,28,4):
            patch(k,j,2,1,cream)
            patch(j,k,1,2,cream)
    if i==0:
        patch(10,8,12,16,cream)
        for k in range(5):path([(10,12+2*k),(21,9+2*k)],gold if k%2 else peach)
        for j in (6,23):patch(7,j,18,3,base)
    elif i==1:
        for v in range(4):
            for u in range(4):
                x,y=4+6*u,4+6*v
                for k in (0,2,4):
                    if (u+v)%2:patch(x,y+k,6,2,gold if k==2 else cream)
                    else:patch(x+k,y,2,6,base if k==2 else peach)
    elif i==2:
        path([(15,26),(15,6)],cream)
        for j in range(3):
            for s in (-1,1):
                x,y=15+s*9,5+j*6
                shape([(15,y+6),(x,y+4),(x,y),(15,y+3)],gold if s>0 else sky)
    elif i==3:
        for j in range(4):
            y=4+j*5
            path([(4,y),(10,y+5),(16,y),(22,y+5),(27,y)],red if j%2 else cream,3)
    elif i==4:
        disk(16,16,11,base)
        disk(16,16,9,gold)
        for u in (13,19):
            for v in (13,19):disk(u,v,2,base)
        path([(13,13),(19,19)])
        path([(19,13),(13,19)])
    elif i==5:
        for v in range(6):
            for u in range(6):patch(4+4*u,4+4*v,4,4,[[teal,sky],[sky,cream]][v%2][u%2])
    elif i==6:
        shape([(6,8),(25,8),(25,22),(15,27),(6,22)],peach)
        patch(6,7,20,4,gold)
        for k in range(9,22,4):patch(k,13,2,1,cream)
        disk(16,18,2,red)
    elif i==7:
        for u in range(5,27,5):
            for v in range(5,27,5):
                path([(u,v),(u+3,v+3)],base,1)
                path([(u,v+3),(u+3,v)],cream,1)
    elif i==8:
        for s in (-1,1):
            shape([(16,15),(16+s*10,6),(16+s*10,20)],cream)
            path([(16,15),(16+s*6,25)],gold,4)
        disk(16,15,4,peach)
    elif i==9:
        patch(14,10,4,17,teal)
        shape([(7,6),(12,11),(16,5),(20,11),(25,6),(21,17),(11,17)],red)
        shape([(7,19),(17,24),(17,27),(8,24)],teal)
    elif i==10:
        for j,c in enumerate([cream,gold,red,sky]):
            pts=[(16,16),(6,7),(16,7)]
            for k in range(j):pts=[(32-y,x) for x,y in pts]
            shape(pts,c)
        disk(16,16,2,base)
    elif i==11:
        for x,y in [(10,10),(22,10),(10,22),(22,22)]:
            shape([(x-5,y),(x,y-6),(x+5,y),(x,y+5)],teal if x==y else cream)
        path([(4,16),(16,4),(27,16),(16,27),(4,16)],red,1)
    elif i==12:
        for x in (11,20):disk(x,12,6,cream)
        shape([(5,13),(26,13),(16,26)],cream)
        path([(9,12),(13,9)],gold)
    elif i==13:
        for x,y in [(5,6),(17,10)]:
            disk(x+4,y+5,4,red)
            patch(x,y+5,9,9,red)
            patch(x+8,y+6,3,5,red)
            patch(x,y+13,9,3,cream)
    elif i==14:
        disk(16,17,8,peach)
        patch(7,10,18,6,base)
        path([(15,11),(17,6)],gold,3)
        patch(12,18,2,4,cream)
    else:
        for j in range(4):
            y=4+5*j
            path([(6,y),(16,y+6),(26,y)],teal,4)
            path([(7,y+1),(16,y+5),(25,y+1)],cream,1)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["loomtrim."+name] = dict(
        name=name.title(), description=f"Repeatable weave pattern with {name} motif",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["material","tile","weave",name],
        theme=["quilt","weave"], file=f"portable/loomtrim/{name}.png",
        preview=f"portable/loomtrim/{name}.png", version="0.1.0", style="pixel-art",
        source="source/loomtrim.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"loomtrim.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Cozy Patchwork Fabric Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"loomtrim-v0.1.0-contact-sheet.png")

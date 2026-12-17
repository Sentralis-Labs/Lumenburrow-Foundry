"""Draw sixteen datewell sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/datewell")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["palm","shoots","dates","hook","sling","hammock","cakes","basin","rill","bend","split","gate","lift","basket","jug","grower"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    soil,umber,ruby,brick,clay,sand,cream,pine,olive,leaf,bud,pool,water,foam,berry="#402333","#66312a","#974737","#b9653b","#cf8851","#e8a963","#f4cd85","#294a3e","#4a693c","#6d903e","#a1b555","#1a5d71","#21888f","#5cbfb1","#9e3d47"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def crown(x,y,r):
        for s in (-1,1):
            for j,c in [(0,pine),(1,leaf),(2,olive)]:
                a=x+s*(r-2*j)
                b=y+6-5*j
                poly([(x,y),(a-4*s,b-4),(a,b-3),(a,b+2),(a-3*s,b-1)],c)
        rect(x-1,y-5,3,6,bud)
    def fruit(x,y):
        oval(x-2,y-3,5,7,umber)
        oval(x-1,y-3,4,6,ruby)
        rect(x,y-2,2,2,clay)
    if name=="palm":
        line([(12,28),(16,17),(16,10)],brick,5)
        for j in range(3):rect(11+j,25-j*4,5,2,sand)
        crown(16,11,13)
        for x in [10,21]:fruit(x,16)
    elif name=="shoots":
        oval(5,23,22,5,brick)
        crown(11,18,8)
        crown(20,14,9)
        crown(17,21,9)
    elif name=="dates":
        for x in (8,15,22):line([(14,4),(x,16)],leaf)
        for x,y in [(8,15),(14,10),(20,13),(11,20),(17,17),(23,20),(16,25)]:
            fruit(x,y)
    elif name=="hook":
        line([(5,27),(21,9)],clay,4)
        line([(16,13),(23,6),(27,7),(27,12),(23,16)],foam,3)
        line([(6,24),(12,18)],umber,4)
    elif name=="sling":
        oval(4,8,24,18,umber)
        oval(7,10,18,13,clay)
        oval(9,12,14,9,soil)
        rect(6,19,20,7,berry)
        rect(14,20,5,5,cream)
    elif name=="hammock":
        for x in (4,26):rect(x,10,3,18,umber)
        poly([(5,13),(16,18),(27,13),(22,24),(11,24)],clay)
        for x,y in [(10,16),(16,18),(22,16)]:fruit(x,y)
        line([(5,14),(16,21),(27,14)],sand)
    elif name=="cakes":
        rect(3,9,26,19,brick)
        rect(4,10,24,16,sand)
        for x in (8,16,24):
            for y in (14,22):
                oval(x-3,y-3,7,7,umber)
                rect(x-1,y-1,3,1,cream)
    elif name=="basin":
        oval(3,11,26,17,brick)
        oval(3,9,26,16,sand)
        oval(5,11,22,12,water)
        oval(10,13,12,8,umber)
        rect(13,21,6,7,water)
    elif name in ("rill","bend","split"):
        rect(3,12,16,15,clay)
        rect(10,12,12,15,clay)
        if name!="bend":rect(16,12,13,15,clay)
        if name!="rill":rect(10,5,12,14,clay)
        rect(3,15,16,8,pool)
        if name!="bend":rect(16,15,13,8,pool)
        if name!="rill":rect(13,5,6,14,pool)
        rect(5,17,7,2,foam)
    elif name=="gate":
        for x in (5,23):rect(x,9,4,19,umber)
        rect(5,8,22,4,brick)
        rect(9,17,14,7,brick)
        rect(15,5,2,17,water)
        rect(10,4,12,2,sand)
    elif name=="lift":
        line([(8,28),(11,10),(14,28)],umber,3)
        line([(4,15),(25,5)],clay,3)
        oval(3,13,6,7,soil)
        rect(24,6,1,15,brick)
        poly([(20,20),(28,20),(26,27),(22,27)],ruby)
    elif name=="basket":
        line([(6,17),(9,8),(21,8),(26,17)],umber)
        for x in [8,14,21]:fruit(x,16)
        poly([(4,16),(28,16),(23,27),(9,27)],clay)
        for y in (18,23):rect(7,y,18,2,umber)
    elif name=="jug":
        oval(16,13,11,11,brick)
        oval(18,15,7,7,umber)
        oval(6,11,16,17,clay)
        rect(10,7,8,7,clay)
        rect(8,6,12,3,ruby)
        rect(6,17,16,3,water)
    else:
        for x in (10,17):rect(x,21,5,7,umber)
        rect(9,12,13,12,pool)
        oval(10,5,12,11,brick)
        rect(18,10,2,2,soil)
        oval(6,3,16,7,cream)
        rect(8,7,15,3,berry)
        line([(9,15),(14,20),(23,17)],water,4)
        fruit(24,15)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["datewell."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["date","harvest","irrigation",name],
        theme=["desert","rural"], file=f"portable/datewell/{name}.png",
        preview=f"portable/datewell/{name}.png", version="0.1.0", style="pixel-art",
        source="source/datewell.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"datewell.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Datewell   /   Palm gardens     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"datewell-v0.1.0-contact-sheet.png")

"""Draw sixteen lureflight sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/lureflight")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["falcon","eagle","owl","kite","hawk","kestrel","hood","glove","lure","perch","bath","whistle","mews","jesses","banner","feather"]):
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
    pine,dusk,silver,bronze,navy,cloud="#12746e","#623349","#92afbd","#d47735","#223250","#ecfffb"
    def flap(f):
        h=(3,6,12,18,24,21,14,7)[f]
        z=(14,14,13,12,11,12,13,14)[f]
        poly([(11,z+3),(5,z+10),(16,z+6),(23,z-1),(14,z-2)],silver)
        for s in (-1,1):
            x=15+s*12
            poly([(15,z),(15+6*s,(z+h)//2-3),(x,h),(x-3*s,h+4),(15,z+5)],silver if s==1 else '#21bba9')
            line([(15,z),(x-2*s,h+1)],bronze)
        oval(14,z-4,10,8,pine)
        rect(20,z-2,2,2,cream)
        rect(23,z,5,2,sun)
    if name=="falcon": flap(0)
    elif name=="eagle":
        poly([(2,5),(13,10),(19,10),(29,5),(24,18),(19,20),(17,27),(11,26),(12,18),(6,16)],soil)
        oval(12,8,10,10,cloud)
        rect(16,11,3,3,navy)
        rect(20,13,6,3,sun)
    elif name=="owl":
        poly([(6,3),(12,7),(20,7),(26,3),(23,23),(9,23)],bronze)
        oval(8,12,16,17,bronze)
        for x in (6,16):
            oval(x,8,10,11,sun)
            oval(x+3,10,5,7,navy)
    elif name=="kite":
        poly([(3,8),(14,12),(21,5),(27,6),(22,14),(28,26),(15,21),(8,26),(10,15)],red)
        line([(8,20),(21,9)],navy,4)
        rect(20,6,6,4,sun)
    elif name=="hawk":
        oval(8,7,16,19,navy)
        oval(11,11,12,12,silver)
        oval(9,3,16,10,navy)
        rect(18,6,4,3,sun)
        rect(22,9,6,3,bronze)
        line([(11,11),(5,27)],pine,5)
    elif name=="kestrel":
        oval(9,9,14,14,bronze)
        rect(11,19,6,9,soil)
        oval(11,4,12,11,silver)
        rect(18,7,3,3,navy)
        rect(21,11,5,3,sun)
        poly([(7,12),(15,15),(4,23)],soil)
    elif name=="hood":
        oval(6,7,20,19,red)
        rect(5,18,22,6,dusk)
        rect(15,4,3,18,bronze)
        oval(12,2,8,7,pine)
        rect(13,20,6,7,sun)
    elif name=="glove":
        rect(9,11,15,17,soil)
        rect(5,12,6,8,bronze)
        for x in range(9,24,4):rect(x,4+x%3,3,12,bronze)
        rect(7,22,19,5,sun)
    elif name=="lure":
        line([(5,4),(22,8),(16,19)],silver)
        oval(9,12,13,11,bronze)
        for x in (6,14,22):line([(16,18),(x,27)],red,4)
    elif name=="perch":
        rect(13,9,6,18,bronze)
        rect(5,6,22,6,pine)
        rect(6,25,20,4,silver)
        for x in (6,23):rect(x,5,3,8,sun)
    elif name=="bath":
        oval(6,21,20,8,pine)
        rect(12,11,8,14,silver)
        oval(3,4,26,14,bronze)
        oval(5,5,22,10,pine)
        rect(9,8,12,2,cloud)
    elif name=="whistle":
        oval(4,10,18,17,sun)
        rect(15,10,14,8,bronze)
        oval(9,14,8,8,dusk)
        for x in (8,15):line([(x,3),(x+2,7)],silver)
    elif name=="mews":
        rect(6,12,20,16,soil)
        poly([(2,13),(15,3),(29,13)],pine)
        rect(11,15,10,13,navy)
        for x in range(12,21,3):rect(x,16,1,12,silver)
    elif name=="jesses":
        for x in (4,16):
            draw.ellipse((x,4,x+11,15),outline=bronze,width=3)
            line([(x+6,14),(x+3,23),(x+9,27)],soil,3)
            rect(x+3,13,6,4,sun)
    elif name=="banner":
        rect(6,4,3,25,soil)
        poly([(9,5),(28,5),(23,12),(28,19),(9,19)],pine)
        poly([(12,9),(17,12),(22,8),(18,16)],sun)
    else:
        poly([(5,23),(8,11),(17,4),(26,3),(20,15),(14,20)],silver)
        line([(4,28),(22,7)],navy)
        for i in range(3):line([(9+i*4,16-i*4),(14+i*4,17-i*4)],pine)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["lureflight."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["castle","falconry","bird",name],
        theme=["castle","falconry"], file=f"portable/lureflight/{name}.png",
        preview=f"portable/lureflight/{name}.png", version="0.1.0", style="pixel-art",
        source="source/lureflight.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flight=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    flap(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'falcon.png').tobytes()
    unique.add(cell.tobytes())
    flight.paste(cell,(32*frame,0))
assert len(unique)==8
flight.save(out/"flight.png")
records["lureflight.falcon"]["animations"]={"flap":dict(file="portable/lureflight/flight.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"lureflight.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Castle Falconry Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"lureflight-v0.1.0-contact-sheet.png")

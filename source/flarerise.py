"""Draw sixteen flarerise sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/flarerise")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["burner","balloon","sock","flags","beacon","pad","cart","tank","wind","chart","winch","rope","altimeter","goggles","ticket","valve"]):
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
    def flare(f):
        for x in (10,20):
            rect(x,12,2,11,wood)
        rect(8,21,16,6,soil)
        rect(7,21,18,2,sun)
        rect(12,23,7,3,wood)
        h=[3,5,7,9,10,8,6,4][f]
        poly([(12,20),(16,20-h),(20,20)],red)
        rect(15,19-h//2,3,2+h//2,sun)
        rect(5,7,22,5,berry)
        rect(9,5,14,7,red)
        rect(13,4,6,7,pink)
    if name=="burner": flare(0)
    elif name=="balloon":
        rect(11,16,10,11,soil)
        rect(13,18,6,5,cream)
        rect(7,5,18,12,berry)
        rect(5,8,22,6,red)
        rect(10,4,12,14,red)
        rect(13,4,6,15,sun)
        rect(11,23,10,4,wood)
    elif name=="sock":
        rect(5,4,3,23,cream)
        for i in range(5): rect(8+4*i,6+i*2,4,9-i,red if not i%2 else cream)
        rect(4,24,8,3,wood)
    elif name=="flags":
        line([(3,7),(16,11),(29,7)],cream)
        for x,y,c in [(4,9,red),(13,11,sun),(22,9,moss)]:
            poly([(x,y),(x+6,y),(x+3,y+10)],c)
    elif name=="beacon":
        rect(7,24,18,4,teal)
        for i in range(3): rect(12,12+i*4,8,4,cream if i==1 else red)
        rect(9,10,14,4,soil)
        rect(11,4,10,6,sun)
        rect(13,5,6,3,red)
    elif name=="pad":
        rect(4,5,24,22,teal)
        rect(6,7,20,18,sage)
        rect(8,9,16,14,moss)
        for s in (1,-1): line([(16-5*s,11),(16+5*s,20)],cream,3)
    elif name=="cart":
        rect(4,15,20,7,soil)
        for x in (5,12,19): rect(x,9,5,9,sun)
        for x in (5,17):
            oval(x,19,8,8,ink)
            rect(x+3,22,2,2,cream)
        line([(23,17),(28,10)],wood,3)
    elif name=="tank":
        rect(10,8,12,19,teal)
        for y in (10,19): rect(8,y,16,5,moss)
        rect(14,5,4,4,soil)
        rect(11,4,10,3,red)
    elif name=="wind":
        rect(15,6,3,20,wood)
        rect(5,9,22,3,cream)
        for x in (4,20): rect(x,6,8,8,red)
        rect(12,14,8,5,sun)
        rect(11,24,11,3,cream)
    elif name=="chart":
        for x in (6,22): rect(x,7,3,21,wood)
        rect(4,5,24,18,soil)
        rect(6,7,20,14,cream)
        line([(8,17),(13,12),(18,15),(24,9)],teal)
        rect(21,8,4,4,red)
    elif name=="winch":
        rect(5,11,17,10,sun)
        for x in (8,12,16): rect(x,11,2,10,wood)
        for x in (4,19): rect(x,7,4,18,teal)
        line([(21,16),(26,16),(26,6)],cream,3)
        rect(24,5,5,4,red)
    elif name=="rope":
        for x in (4,10):
            oval(x,5,17,20,wood)
            oval(x+3,8,11,14,ink)
        rect(7,13,17,5,sun)
        line([(21,16),(27,26)],wood,3)
    elif name=="altimeter":
        oval(4,4,24,24,teal)
        oval(7,7,18,18,cream)
        line([(11,12),(16,16),(19,9)],red)
        rect(12,19,9,3,soil)
    elif name=="goggles":
        rect(3,12,26,7,wood)
        for x in (4,17):
            oval(x,10,11,12,soil)
            oval(x+1,11,9,9,moss)
            rect(x+3,12,4,2,cream)
    elif name=="ticket":
        rect(3,9,26,14,red)
        rect(5,11,22,10,cream)
        for y in (11,15,19): rect(20,y,2,2,berry)
        oval(8,12,8,7,sun)
    else:
        rect(4,11,23,4,teal)
        rect(9,7,12,12,moss)
        rect(14,18,4,5,soil)
        rect(7,23,18,3,wood)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["flarerise."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["flight","balloon","festival",name],
        theme=["flight","festival"], file=f"portable/flarerise/{name}.png",
        preview=f"portable/flarerise/{name}.png", version="0.1.0", style="pixel-art",
        source="source/flarerise.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flame=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    flare(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'burner.png').tobytes()
    unique.add(cell.tobytes())
    flame.paste(cell,(32*frame,0))
assert len(unique)==8
flame.save(out/"flame.png")
records["flarerise.burner"]["animations"]={"flare":dict(file="portable/flarerise/flame.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"flarerise.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Balloon Flight Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"flarerise-v0.1.0-contact-sheet.png")

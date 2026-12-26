"""Draw sixteen tasselrun sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/tasselrun")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["camel","bactrian","donkey","kid","rug","indigo","saffron","madder","bolt","yarn","saddle","harness","water","tassel","tent","oasis"]):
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
    gold,clay,dusk,blue,aqua,wine,rose="#ffb735","#b55d2d","#291937","#414197","#198d87","#8d2050","#db4064"
    def amble(f):
        stride=(0,2,3,2,0,-2,-3,-2)
        h=f%4//2
        for k in range(4):
            x=9+(k//2)*10+k%2
            i=(f+k*2)%8
            line([(x,16+h),(x+stride[i],26-(i in (2,3,4))*2)],clay if k%2 else "#e0a255",2)
        oval(6,8+h,12,11,clay)
        oval(5,12+h,18,8,clay)
        line([(20,16+h),(23,7+h)],clay,4)
        rect(21,5+h,8,5,clay)
        rect(23,6+h,2,2,dusk)
        rect(9,12+h,9,6,wine)
        rect(10,13+h,7,3,gold)
        line([(6,14+h),(3,19-stride[f])],soil)
    if name=="camel": amble(0)
    elif name=="bactrian":
        for x in (7,16):
            oval(x,7,8,13,"#cd8253")
            rect(x,16,4,11,"#cd8253")
        rect(5,13,19,8,"#cd8253")
        rect(21,6,4,11,"#cd8253")
        rect(21,4,8,6,clay)
        rect(23,5,2,2,dusk)
        for x in (9,16): rect(x,13,5,7,aqua)
    elif name=="donkey":
        rect(5,11,19,9,"#ad8073")
        for x in (6,19): rect(x,16,4,11,"#cd8253")
        rect(19,7,10,9,"#ad8073")
        for x in (19,24): rect(x,3,3,5,"#ad8073")
        rect(23,9,2,2,dusk)
        rect(23,13,6,3,cream)
        rect(8,10,9,10,blue)
        rect(11,10,2,10,gold)
    elif name=="kid":
        oval(4,12,18,10,cream)
        for x in (7,16): rect(x,18,3,9,cream)
        for x in (17,22): line([(x,10),(x-2,5),(x-5,4)],clay,2)
        oval(15,8,12,10,clay)
        rect(22,11,2,2,dusk)
        rect(20,16,3,5,cream)
    elif name=="rug":
        for x in range(6,27,4): rect(x,3,2,26,clay)
        rect(5,6,22,20,wine)
        rect(7,8,18,16,rose)
        poly([(16,8),(24,16),(16,23),(8,16)],gold)
        rect(13,13,6,6,blue)
    elif name=="indigo":
        oval(5,9,22,20,blue)
        rect(4,8,24,5,dusk)
        rect(7,17,18,4,gold)
        for x in (9,15,21): rect(x,16,2,6,aqua)
        line([(16,10),(24,3)],wood,3)
    elif name=="saffron":
        for x in range(6,27,4): line([(16,19),(x,5+x%3)],red,2)
        oval(4,12,24,16,clay)
        rect(3,13,26,4,gold)
        rect(10,21,12,3,wine)
    elif name=="madder":
        for x in (8,16,24):
            line([(16,14),(x,24)],wine,4)
            line([(x,24),(x-2,28)],rose,2)
            oval(x-4,4,8,10,teal)
        rect(9,12,14,4,gold)
    elif name=="bolt":
        rect(8,4,16,24,blue)
        for y in (6,20): rect(8,y,16,3,gold)
        oval(8,3,16,7,aqua)
        oval(12,4,8,4,dusk)
        rect(20,10,6,17,rose)
    elif name=="yarn":
        oval(4,5,24,23,rose)
        for x in (7,12,17): line([(x,10),(x+6,23)],wine,2)
        line([(6,23),(25,11)],gold,4)
    elif name=="saddle":
        oval(4,8,24,15,clay)
        rect(4,15,24,9,wine)
        rect(9,12,14,10,gold)
        rect(12,11,8,9,blue)
        rect(6,6,5,7,wood)
        rect(21,6,5,7,wood)
    elif name=="harness":
        oval(5,4,22,23,clay)
        oval(8,7,16,17,dusk)
        rect(6,13,20,4,gold)
        rect(13,13,6,7,rose)
        rect(14,17,4,11,rose)
    elif name=="water":
        oval(7,10,18,18,aqua)
        rect(12,5,8,9,aqua)
        rect(10,4,12,4,soil)
        rect(8,18,16,4,gold)
        rect(14,17,4,6,wine)
    elif name=="tassel":
        oval(9,3,14,14,blue)
        oval(12,6,8,8,gold)
        for i in range(5): line([(16,14),(6+i*5,27)],rose if i%2 else wine,3)
        rect(10,14,12,4,gold)
    elif name=="tent":
        poly([(3,26),(16,4),(29,26)],wine)
        poly([(10,26),(16,12),(22,26)],dusk)
        rect(6,14,20,4,rose)
        rect(15,3,9,5,gold)
    else:
        oval(4,20,24,8,aqua)
        line([(13,22),(17,9)],clay,4)
        for x,y in ((4,10),(7,5),(23,4),(27,11)):
            line([(16,9),(x,y),(x,y+3)],teal,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["tasselrun."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["desert","caravan","textiles",name],
        theme=["desert","caravan"], file=f"portable/tasselrun/{name}.png",
        preview=f"portable/tasselrun/{name}.png", version="0.1.0", style="pixel-art",
        source="source/tasselrun.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




walk=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    amble(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'camel.png').tobytes()
    unique.add(cell.tobytes())
    walk.paste(cell,(32*frame,0))
assert len(unique)==8
walk.save(out/"walk.png")
records["tasselrun.camel"]["animations"]={"amble":dict(file="portable/tasselrun/walk.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"tasselrun.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Camel Caravan Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"tasselrun-v0.1.0-contact-sheet.png")

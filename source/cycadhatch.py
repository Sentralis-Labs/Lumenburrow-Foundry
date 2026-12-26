"""Draw sixteen cycadhatch sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/cycadhatch")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["egg","fern","cycad","nest","log","tracks","spring","horn","rex","longneck","plates","club","crest","tooth","amber","fossil"]):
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
    clay,pine,sea="#bb5740","#23494c","#388da8"
    def hatch(f):
        h=[0,1,2,4,7,9,10,11][f]
        oval(6,7,20,21,wood)
        oval(7,8,18,19,cream)
        rect(5,5,22,13,(0,0,0,0))
        if f>1:
            rect(11,18-h,11,h,sage)
            rect(7,18-h,8,min(5,h),moss)
            rect(15,18-h,3,3,ink)
        y=7-round(h*.45)
        poly([(6,16-h),(11,y),(20,y),(25,16-h)],wood)
        poly([(8,15-h),(12,y+1),(19,y+1),(23,15-h)],cream)
        for x in (10,16,21): rect(x,16,2,3,wood)
        rect(11,22,3,3,wood)
        rect(18,20,2,2,wood)
    if name=="egg": hatch(0)
    elif name=="fern":
        rect(13,10,6,18,wood)
        for i in range(3):
            rect(5+4*i,10-i*3,22-i*8,4,moss)
            rect(4+5*i,13-i*3,3,4,sage)
            rect(24-5*i,13-i*3,3,4,sage)
    elif name=="cycad":
        rect(10,20,12,7,soil)
        rect(13,7,6,15,sun)
        for i in range(4):
            for x in (10-2*i,17+2*i):
                rect(x,17-3*i,5,5,moss if i<2 else sage)
    elif name=="nest":
        rect(4,14,24,12,wood)
        rect(5,15,22,6,soil)
        for x in (6,13,20): oval(x,9,6,10,cream)
    elif name=="log":
        rect(4,11,23,13,soil)
        rect(8,6,5,6,wood)
        rect(20,12,8,11,wood)
        rect(22,14,4,7,sun)
    elif name=="tracks":
        rect(9,14,14,11,soil)
        for i in range(3): rect(9+i*5,4+abs(i-1)*4,4,12,soil)
    elif name=="spring":
        rect(3,16,26,11,sea)
        for i in range(5): rect(6+i*4,5+abs(i-2)*3,4,13-abs(i-2)*3,pine)
        rect(14,6,5,16,sky)
        rect(10,22,12,2,cream)
    elif name=="horn":
        rect(5,6,22,15,clay)
        rect(9,11,14,14,wood)
        for x in (10,20):
            rect(x-1,3,5,11,soil)
            rect(x,4,3,9,cream)
            rect(x,15,2,2,ink)
        rect(15,19,3,8,cream)
    elif name=="rex":
        rect(4,6,23,10,moss)
        rect(20,14,7,13,moss)
        rect(7,20,14,4,sage)
        rect(17,8,3,3,ink)
        for x in (6,11,16): rect(x,16,3,3,cream)
    elif name=="longneck":
        rect(7,5,12,6,sea)
        rect(16,7,5,17,sea)
        rect(11,19,16,7,sky)
        rect(11,6,2,2,ink)
    elif name=="plates":
        rect(5,14,22,8,moss)
        for x in (8,20): rect(x,22,4,5,pine)
        for i in range(4): rect(8+i*5,6+abs(i-2)*2,4,9-abs(i-2)*2,red)
        rect(3,18,6,5,sage)
    elif name=="club":
        rect(4,14,17,10,wood)
        rect(19,15,8,3,wood)
        rect(23,10,6,9,clay)
        for x in (6,11,16): rect(x,10,4,6,soil)
        rect(5,17,2,2,ink)
    elif name=="crest":
        rect(5,15,13,6,wood)
        rect(13,11,9,16,clay)
        for i in range(4): rect(13+i*4,10-i*2,5,4,sun)
        rect(14,14,3,3,ink)
    elif name=="tooth":
        poly([(7,5),(24,5),(21,18),(11,28),(13,14)],cream)
        rect(6,5,19,6,wood)
        line([(7,6),(13,14),(11,28),(21,18),(24,6)],wood)
    elif name=="amber":
        poly([(4,21),(9,5),(21,3),(28,19),(17,28)],wood)
        poly([(7,20),(12,7),(20,6),(25,18),(17,25)],sun)
        rect(13,12,5,6,soil)
    else:
        rect(4,6,24,21,wood)
        line([(8,22),(8,11),(21,11),(21,19),(13,19),(13,15),(17,15)],cream,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["cycadhatch."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["cycad","dinosaur","valley",name],
        theme=["cycad","dinosaur"], file=f"portable/cycadhatch/{name}.png",
        preview=f"portable/cycadhatch/{name}.png", version="0.1.0", style="pixel-art",
        source="source/cycadhatch.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




hatching=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    hatch(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'egg.png').tobytes()
    unique.add(cell.tobytes())
    hatching.paste(cell,(32*frame,0))
assert len(unique)==8
hatching.save(out/"hatching.png")
records["cycadhatch.egg"]["animations"]={"hatch":dict(file="portable/cycadhatch/hatching.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"cycadhatch.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Cycad Valley Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"cycadhatch-v0.1.0-contact-sheet.png")

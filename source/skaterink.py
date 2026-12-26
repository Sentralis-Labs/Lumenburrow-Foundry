"""Draw sixteen skaterink sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/skaterink")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["skate","blade","laces","ribbon","rink","boards","light","judges","podium","bouquet","spin","leap","star","gloves","costume","sound"]):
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
    night,violet,pink,ice,foam,blue,amber,white="#242552","#784baa","#f94985","#40cced","#8efcfa","#3365a4","#ffb546","#fff3dd"
    def spin(f):
        from math import sin,cos,pi
        a=f*pi/4
        x,y=round(3*cos(a)),round(2*sin(a))
        rect(8+x,7+y,9,13,violet)
        oval(8+x,14+y,17,7,pink)
        for u in (10,19):rect(u+x,19+y,2,4,white)
        line([(6+x,23+y),(22+x,23+y),(25+x,21+y)],ice)
        for j in range(3):rect(13+x,9+y+3*j,5,1,white)
    if name=="skate":spin(0)
    elif name=="blade":
        line([(5,20),(20,20),(27,14)],white,3)
        for u in (8,18):rect(u,12,3,9,ice)
        rect(6,9,18,4,violet)
    elif name=="laces":
        for u in (8,20):rect(u,5,4,22,blue)
        for v in range(6,23,6):
            line([(10,v),(21,v+4)],foam);line([(10,v+4),(21,v)],pink)
    elif name=="ribbon":
        for j in range(3):line([(5,6+6*j),(14,11+6*j),(24,7+6*j)],pink,3)
        line([(9,25),(27,5)],amber)
    elif name=="rink":
        rect(4,7,24,18,blue);rect(6,9,20,14,foam)
        oval(11,11,10,10,ice);rect(15,9,2,14,pink)
    elif name=="boards":
        rect(4,7,24,18,night);rect(4,7,24,4,pink)
        for u in (6,12,18):line([(u,21),(u+5,14)],ice,3)
    elif name=="light":
        poly([(7,8),(14,8),(26,24),(13,24)],ice)
        oval(5,5,12,12,night);oval(7,7,8,8,pink)
    elif name=="judges":
        rect(5,6,22,21,violet);rect(8,9,16,9,night)
        for u in (10,15,20):rect(u,10,2,6,foam)
        rect(11,21,10,3,pink)
    elif name=="podium":
        for j,v in enumerate((15,9,19)):
            rect(4+8*j,v,8,26-v,(ice,pink,violet)[j])
            rect(6+8*j,v+2,4,3,white)
    elif name=="bouquet":
        poly([(4,12),(27,12),(17,27)],foam)
        for u,v,c in ((6,8,pink),(12,5,amber),(18,10,violet)):oval(u,v,9,9,c)
        rect(11,20,11,3,pink)
    elif name=="spin":
        oval(4,6,24,20,blue);oval(6,8,20,15,foam);oval(8,10,16,11,blue)
        poly([(13,13),(21,16),(13,20)],white)
    elif name=="leap":
        line([(5,23),(12,17),(14,8),(18,17),(26,11)],pink,3)
        oval(12,4,6,6,amber)
    elif name=="star":
        poly([(16,3),(20,11),(28,13),(21,19),(23,27),(16,22),(8,27),(10,19),(4,12),(12,11)],violet)
        oval(12,12,8,8,pink)
    elif name=="gloves":
        for u,v in ((5,9),(17,5)):
            oval(u,v,10,15,blue);rect(u,v+11,10,6,violet);rect(u,v+13,10,2,pink)
    elif name=="costume":
        poly([(6,6),(12,6),(16,13),(21,6),(26,6),(21,17),(27,26),(5,26),(11,17)],violet)
        rect(10,16,12,4,pink)
    else:
        oval(5,5,22,22,night);oval(7,7,18,18,blue)
        for k in range(4):rect(10+3*k,11,2,11-k*2,foam)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["skaterink."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["skating","rink","sports",name],
        theme=["skating","rink"], file=f"portable/skaterink/{name}.png",
        preview=f"portable/skaterink/{name}.png", version="0.1.0", style="pixel-art",
        source="source/skaterink.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




rotating=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    spin(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'skate.png').tobytes()
    unique.add(cell.tobytes())
    rotating.paste(cell,(32*frame,0))
assert len(unique)==8
rotating.save(out/"rotating.png")
records["skaterink.skate"]["animations"]={"spin":dict(file="portable/skaterink/rotating.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"skaterink.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Figure Skating Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"skaterink-v0.1.0-contact-sheet.png")

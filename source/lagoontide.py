"""Draw sixteen lagoontide sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/lagoontide")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["boat","skiff","taxi","bench","fork","seat","pontoon","steps","jetty","posts","shelter","bridge","lamp","oar","ticket","anchor"]):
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
    night,sea,ivory="#202138","#3f999f","#fff2cc"
    def rock(f):
        y=[18,17,16,15,16,17,18,19][f]
        a=[0,1,2,1,0,-1,-2,-1][f]
        poly([(3,y-a),(8,y+3),(24,y+3),(28,y+a),(23,y+7),(9,y+7)],night)
        line([(3,y-a),(8,y+3),(24,y+3),(28,y+a)],sun,1)
        line([(25,y+2),(27,y+a-6)],sky)
        rect(12,y-3,3,7,red)
        rect(12,y+1,8,3,red)
        for x in (4,16): rect(x+a,27,10,2,sea)
    if name=="boat": rock(0)
    elif name=="skiff":
        poly([(3,17),(28,17),(24,24),(8,24)],soil)
        rect(3,17,26,2,wood)
        for x in (7,16):
            rect(x,10,8,8,wood)
            rect(x+2,10,2,8,sun)
    elif name=="taxi":
        for x in (9,21): rect(x,8,2,13,wood)
        for i in range(5): rect(6+4*i,7,4,5,sea if i%2 else ivory)
        poly([(3,17),(10,20),(21,20),(28,17),(23,25),(8,25)],night)
        line([(3,17),(10,20),(21,20),(28,17)],sun,1)
    elif name=="bench":
        for x in (7,22): rect(x,14,3,11,wood)
        rect(4,13,24,5,soil)
        line([(4,11),(27,6)],sun)
        rect(20,5,8,4,wood)
    elif name=="fork":
        rect(13,14,6,14,wood)
        line([(7,8),(10,15),(20,15),(24,4)],soil,4)
        rect(12,20,8,3,red)
    elif name=="seat":
        rect(6,7,20,16,red)
        rect(6,17,20,6,berry)
        for x in (5,23): rect(x,15,4,12,night)
        for x in (10,15,20): rect(x,11,2,2,sun)
    elif name=="pontoon":
        rect(3,18,26,6,wood)
        for x in (6,22):
            rect(x-1,4,6,24,soil)
            rect(x,5,4,22,red)
            for y in (7,14,21): rect(x,y,4,3,ivory)
    elif name=="steps":
        for i in range(4):
            rect(5+i*2,23-5*i,22-i*4,5,wood)
            rect(5+i*2,23-5*i,22-i*4,2,sun)
    elif name=="jetty":
        rect(7,4,18,24,soil)
        for y in range(5,27,4): rect(6,y,20,3,wood)
        for x in (9,20): rect(x,20,3,6,night)
    elif name=="posts":
        line([(5,13),(16,20),(26,12)],sun)
        for x in (4,23):
            rect(x,5,5,23,sea)
            for y in (8,15,22): rect(x,y,5,3,cream)
    elif name=="shelter":
        for x in (6,23): rect(x,12,3,15,wood)
        for i in range(6): rect(4+4*i,6,4,9,red if i%2 else cream)
        rect(4,24,24,3,soil)
    elif name=="bridge":
        line([(4,22),(11,16),(21,16),(27,22)],wood,5)
        for x in (9,21):
            rect(x,8,2,10,sea)
            rect(x-1,5,4,5,sun)
    elif name=="lamp":
        rect(10,9,12,13,sun)
        rect(14,13,4,7,red)
        poly([(6,10),(16,4),(26,10)],night)
        rect(8,22,16,4,night)
    elif name=="oar":
        line([(27,4),(9,22)],soil,3)
        poly([(4,22),(12,15),(17,20),(9,28),(4,28)],wood)
    elif name=="ticket":
        rect(3,8,26,16,sea)
        rect(5,10,16,12,ivory)
        for y in (12,16): rect(7,y,11,2,wood)
        rect(23,11,3,9,night)
    else:
        rect(4,19,24,4,sea)
        rect(14,5,4,15,night)
        line([(5,12),(8,22),(16,27),(24,22),(27,12)],night,3)
        oval(11,3,10,8,wood)
        oval(14,5,4,4,(0,0,0,0))
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["lagoontide."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["lagoon","gondola","canal",name],
        theme=["lagoon","gondola"], file=f"portable/lagoontide/{name}.png",
        preview=f"portable/lagoontide/{name}.png", version="0.1.0", style="pixel-art",
        source="source/lagoontide.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




rocking=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    rock(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'boat.png').tobytes()
    unique.add(cell.tobytes())
    rocking.paste(cell,(32*frame,0))
assert len(unique)==8
rocking.save(out/"rocking.png")
records["lagoontide.boat"]["animations"]={"rock":dict(file="portable/lagoontide/rocking.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"lagoontide.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Gondola Landing Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"lagoontide-v0.1.0-contact-sheet.png")

"""Draw sixteen waxlace sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/waxlace")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["bee","entry","comb","timber","planks","roof","gable","shelf","bed","chair","lamp","desk","chest","candle","quilt","jar"]):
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
    gold,bark,peach,leaf,mint="#ffb72c","#83423f","#ed8847","#1e6558","#75c279"
    def hexagon(x,y,r,c):
        draw.regular_polygon((x,y,r),n_sides=6,rotation=0,fill=c)
    def buzz(f):
        from math import cos,sin,pi
        x,y=round(3*cos(f*pi/4)),round(2*sin(f*pi/4))
        for u in (7,15):oval(u+x,7+y-f%2*2,10,9,cream)
        oval(6+x,13+y,20,11,gold)
        for u in (10,15):rect(u+x,14+y,3,9,bark)
        rect(21+x,16+y,2,3,ink)
    def frame():
        rect(5,6,22,21,gold)
        for x in (4,25):rect(x,5,3,23,bark)
        rect(3,4,26,4,peach)
    if name=="bee":buzz(0)
    elif name=="entry":
        for x in (4,21):rect(x,6,7,21,bark)
        rect(3,5,26,5,peach)
        hexagon(16,8,5,gold)
        rect(15,6,2,4,ink)
    elif name=="comb":
        frame()
        for x,y in [(11,13),(16,16),(21,13),(11,19),(21,19),(16,10),(16,22)]:hexagon(x,y,3,leaf)
    elif name=="timber":
        frame()
        line([(7,8),(16,20),(24,8)],bark,3)
        for y in (20,24):rect(6,y,19,2,peach)
    elif name=="planks":
        for j in range(6):rect(4+j*4,5,4,22,bark if j%2 else peach)
    elif name=="roof":
        rect(21,4,5,13,bark)
        for j in range(5):rect(11-j*2,6+j*4,10+j*4,5,leaf if j%2 else mint)
    elif name=="gable":
        poly([(3,23),(16,6),(28,23)],bark)
        poly([(7,22),(16,11),(24,22)],gold)
        hexagon(16,18,4,leaf)
    elif name=="shelf":
        rect(4,24,24,4,bark)
        for x,y in [(8,10),(8,20),(16,6),(16,15),(16,24),(24,10),(24,20)]:
            hexagon(x,y,5,gold)
            hexagon(x,y,3,leaf if x==16 and y==15 else bark)
    elif name=="bed":
        rect(4,5,24,22,bark)
        for x in (6,17):rect(x,8,9,6,cream)
        rect(6,14,20,10,leaf)
        rect(6,15,20,2,gold)
    elif name=="chair":
        for x in (10,20):rect(x,12,3,16,bark)
        hexagon(16,11,9,peach)
        hexagon(16,11,6,leaf)
        rect(6,18,20,5,mint)
    elif name=="lamp":
        rect(14,10,4,17,bark)
        for j in range(4):rect(11-j*2,5+j*3,10+4*j,3,peach if j%2 else gold)
        rect(9,25,14,3,bark)
    elif name=="desk":
        for x in (5,24):rect(x,16,3,12,bark)
        rect(3,14,26,5,peach)
        for j in range(3):rect(6,5+j*3,10,3,[mint,leaf,gold][j])
        rect(20,9,5,5,leaf)
    elif name=="chest":
        rect(4,9,24,16,bark)
        rect(3,6,26,6,peach)
        for x in (7,22):rect(x,6,3,19,leaf)
        hexagon(16,15,4,gold)
    elif name=="candle":
        rect(11,13,10,13,gold)
        oval(13,4,6,10,peach)
        oval(6,24,20,4,bark)
    elif name=="quilt":
        for j in range(4):
            for k in range(4):rect(4+j*6,4+k*6,6,6,(leaf,mint,gold)[(j+k)%3])
    else:
        oval(7,9,18,18,peach)
        rect(9,6,14,6,bark)
        rect(7,15,18,7,cream)
        hexagon(16,18,3,gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["waxlace."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["cottage","honey","furniture",name],
        theme=["cottage","honey"], file=f"portable/waxlace/{name}.png",
        preview=f"portable/waxlace/{name}.png", version="0.1.0", style="pixel-art",
        source="source/waxlace.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




buzzing=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    buzz(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'bee.png').tobytes()
    unique.add(cell.tobytes())
    buzzing.paste(cell,(32*frame,0))
assert len(unique)==8
buzzing.save(out/"buzzing.png")
records["waxlace.bee"]["animations"]={"buzz":dict(file="portable/waxlace/buzzing.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"waxlace.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Honey Cottage Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"waxlace-v0.1.0-contact-sheet.png")

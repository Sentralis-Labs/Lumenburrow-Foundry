"""Draw sixteen tradegust sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/tradegust")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["sloop","brig","raft","dhow","pier","winch","anchor","buoy","wheel","chart","scope","bell","crane","gull","net","pennant"]):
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
    navy,sea,foam,blue="#193655","#12828c","#b1f9e0","#4686ba"
    def hull(y):
        poly([(3,y),(29,y),(23,y+6),(8,y+6)],navy)
        rect(5,y+1,21,2,wood)
        rect(9,y+4,14,1,sun)
    def underway(f):
        y=19+[0,1,1,1,0,-1,-1,-1][f]
        hull(y)
        rect(15,y-16,2,17,soil)
        poly([(16,y-16),(22,y-15+f%3),(16,y-13)],red)
        poly([(14,y-14),(14,y-2),(4+f%3,y-2)],cream)
        poly([(17,y-11),(26,y-2),(17,y-2)],sea)
        rect(12,y-7,3,3,red)
        for x in range(3,29):
            rect(x,26+(x+f)%8//4,1,2,sea if (x+f)%8<6 else foam)
    if name=="sloop": underway(0)
    elif name=="brig":
        hull(21)
        for x in (9,21):
            rect(x,4,2,18,soil)
            for y in (6,13):
                rect(x-4,y,10,5,red)
                rect(x-3,y,7,2,cream)
    elif name=="raft":
        for i in range(5):
            rect(4,11+i*3,24,3,soil)
            rect(5,11+i*3,21,2,wood)
        for x in (8,21): rect(x,10,3,17,cream)
        line([(4,5),(25,21)],navy)
        rect(3,4,7,5,sun)
    elif name=="dhow":
        hull(20)
        line([(7,3),(22,21)],soil)
        poly([(8,4),(20,18),(3,14)],sea)
        poly([(12,10),(17,15),(5,12)],foam)
        rect(21,15,5,5,red)
    elif name=="pier":
        for x in (6,22): rect(x,5,4,23,soil)
        for y in (7,12,17,22): rect(3,y,26,4,wood)
        for x in (6,22): oval(x-1,4,6,6,cream)
    elif name=="winch":
        rect(3,23,26,5,navy)
        rect(8,6,16,16,wood)
        for x in (5,23): rect(x,5,4,19,soil)
        for x in range(10,23,3): rect(x,8,2,12,sun)
        rect(14,4,3,21,cream)
    elif name=="anchor":
        oval(11,3,10,10,navy)
        oval(14,6,4,4,foam)
        rect(14,10,4,16,navy)
        rect(7,13,18,3,sun)
        line([(5,20),(9,24),(16,27),(23,24),(27,20)],navy,4)
        for x in (3,23): poly([(x,23),(x+2,17),(x+6,21)],sea)
    elif name=="buoy":
        oval(6,14,20,14,red)
        rect(13,5,6,14,berry)
        rect(6,20,20,4,cream)
        rect(12,4,8,5,sun)
        rect(4,26,24,3,blue)
    elif name=="wheel":
        for dx,dy in ((0,13),(13,0),(9,9),(-9,9)): line([(16-dx,16-dy),(16+dx,16+dy)],wood,3)
        draw.ellipse((5,5,26,26),outline=soil,width=3)
        oval(12,12,8,8,sun)
    elif name=="chart":
        poly([(3,6),(12,3),(20,7),(28,5),(28,25),(19,28),(11,24),(3,27)],cream)
        poly([(3,8),(10,6),(15,13),(8,20),(3,19)],sea)
        line([(17,14),(24,21)],red,3)
        line([(24,14),(17,21)],red,3)
    elif name=="scope":
        for i,c in enumerate((navy,wood,sun)):
            rect(4+i*7,13-3*i,8,6+i*6,c)
        rect(23,5,5,22,navy)
        rect(24,8,4,10,foam)
    elif name=="bell":
        rect(14,3,4,5,soil)
        oval(7,6,18,19,sun)
        oval(13,22,6,7,soil)
        poly([(7,14),(24,14),(28,24),(3,24)],sun)
        rect(6,20,20,2,wood)
        rect(10,10,3,7,cream)
    elif name=="crane":
        rect(6,4,5,24,soil)
        line([(9,19),(22,6)],wood,3)
        rect(3,4,25,4,wood)
        rect(23,7,2,11,navy)
        rect(18,17,11,11,sun)
        line([(18,17),(28,27)],soil)
    elif name=="gull":
        poly([(3,5),(11,7),(15,13),(23,9),(28,10),(20,19),(13,22),(6,18)],navy)
        poly([(3,6),(12,9),(16,16),(22,11),(27,12),(19,21),(4,24),(10,17)],cream)
        rect(22,13,2,2,navy)
        rect(25,15,5,2,sun)
    elif name=="net":
        for x in range(5,27,5):
            line([(x,6),(16+(x-15)//2,26)],sea)
        for i in range(5): rect(4+i,6+i*5,24-i*2,2,navy)
        for x in range(3,27,5): oval(x,4,5,5,sun)
    else:
        rect(14,5,4,24,soil)
        for i,c in enumerate((red,sea,sun)):
            poly([(16,3+i*7),(28-i*2,6+i*7),(16,10+i*7)],c)
        rect(7,26,18,3,navy)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["tradegust."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["coastal","harbor","sailing",name],
        theme=["coastal","harbor"], file=f"portable/tradegust/{name}.png",
        preview=f"portable/tradegust/{name}.png", version="0.1.0", style="pixel-art",
        source="source/tradegust.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




tack=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    underway(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'sloop.png').tobytes()
    unique.add(cell.tobytes())
    tack.paste(cell,(32*frame,0))
assert len(unique)==8
tack.save(out/"tack.png")
records["tradegust.sloop"]["animations"]={"underway":dict(file="portable/tradegust/tack.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"tradegust.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Coastal Sailing Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"tradegust-v0.1.0-contact-sheet.png")

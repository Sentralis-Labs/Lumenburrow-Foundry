"""Draw sixteen plumefan sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/plumefan")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["peacock","flamingo","cockatoo","duck","crane","dove","gateway","screen","pavilion","pool","wall","feather","lotus","nest","key","crown"]):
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
    navy,blue,jade,lagoon,lime,coral="#16233c","#3458a3","#138c80","#3ac1a5","#a1e586","#f26755"
    def fanout(f):
        width=[3,5,8,10,12,11,9,6][f]
        for i in range(-3,4):
            x=16+round(width*i/3)
            y=5+abs(i)*width//4
            line([(16,23),(x,y)],jade,4)
            oval(x-2,y-2,4,6,lagoon)
            oval(x-2,y,4,4,sun)
            rect(x-1,y+1,2,2,navy)
        oval(11,17,10,11,blue)
        rect(14,12,4,10,blue)
        oval(12,10,8,8,navy)
        rect(16,12,2,2,cream)
        rect(18,15,4,2,sun)
        for x in (12,18): rect(x,27,3,2,sun)
    if name=="peacock": fanout(0)
    elif name=="flamingo":
        for x in (10,15): rect(x,19,2,10,coral)
        oval(4,11,16,10,pink)
        oval(7,13,10,6,coral)
        line([(18,17),(22,13),(18,7),(22,5)],pink,3)
        oval(19,3,8,6,pink)
        rect(23,5,2,2,navy)
        rect(26,7,3,4,navy)
    elif name=="cockatoo":
        for x in (5,9,13): line([(16,11),(x,4)],sun,3)
        oval(7,10,15,18,sun)
        oval(10,7,15,12,cream)
        oval(6,15,11,11,cream)
        rect(19,10,3,3,navy)
        poly([(23,12),(28,15),(24,19)],navy)
    elif name=="duck":
        oval(4,12,21,14,wood)
        oval(15,5,12,13,jade)
        poly([(3,9),(14,18),(8,21)],sun)
        oval(9,16,11,7,coral)
        rect(20,8,3,3,navy)
        rect(24,12,5,3,sun)
        rect(5,26,21,2,lagoon)
    elif name=="crane":
        for x in (9,13): rect(x,19,2,10,navy)
        poly([(3,21),(11,11),(19,13),(16,21)],navy)
        oval(7,10,15,12,blue)
        rect(16,5,6,11,blue)
        oval(15,3,10,9,blue)
        oval(8,11,13,10,cream)
        rect(17,5,4,12,cream)
        oval(16,4,8,7,cream)
        rect(17,3,5,3,red)
        rect(20,6,2,2,navy)
        rect(22,8,7,2,wood)
    elif name=="dove":
        for i in range(4):
            line([(13,22),(4+i*3,13-i*3)],sun,4)
        oval(9,14,15,13,lagoon)
        oval(16,8,11,11,lime)
        rect(22,11,2,2,navy)
        rect(25,15,4,2,sun)
        oval(10,17,10,6,jade)
    elif name=="gateway":
        rect(3,4,26,7,jade)
        for x in (4,22):
            rect(x,11,6,17,blue)
            rect(x-1,24,8,4,navy)
            rect(x-1,12,8,2,sun)
        for x in (6,14,22): oval(x,5,4,5,sun)
    elif name=="screen":
        rect(4,4,24,24,navy)
        for x in (6,12,18):
            line([(x,8),(x+6,23)],sun)
            line([(x+6,8),(x,23)],sun)
        for y in (5,22): rect(5,y,22,5,jade)
    elif name=="pavilion":
        for x in (6,23): rect(x,13,3,14,wood)
        oval(5,5,22,18,jade)
        rect(3,16,26,9,navy)
        rect(9,16,14,9,lagoon)
        rect(3,13,26,3,sun)
        rect(4,25,24,4,blue)
        rect(14,2,4,5,sun)
    elif name=="pool":
        oval(3,18,26,11,blue)
        oval(5,18,22,8,lagoon)
        rect(13,11,6,12,navy)
        oval(7,9,18,7,sun)
        oval(9,8,14,5,jade)
        poly([(12,9),(16,3),(20,9),(16,12)],sun)
    elif name=="wall":
        rect(5,3,22,26,wood)
        for x in (7,17):
            rect(x,6,8,19,jade)
            for y in (7,16):
                oval(x+1,y,6,7,sun)
                rect(x+3,y+2,2,4,blue)
        for y in (3,25): rect(4,y,24,4,navy)
    elif name=="feather":
        line([(5,28),(21,11)],navy)
        poly([(9,23),(10,10),(18,3),(28,4),(27,14),(20,21)],jade)
        oval(14,5,12,13,lagoon)
        oval(16,7,9,9,sun)
        oval(18,9,5,6,navy)
    elif name=="lotus":
        oval(3,19,26,8,jade)
        for x in (4,18): oval(x,11,10,12,coral)
        poly([(11,17),(16,5),(21,17),(16,23)],pink)
        oval(12,17,8,6,sun)
    elif name=="nest":
        for x,y in ((6,10),(13,6),(19,10)): oval(x,y,8,12,lime)
        oval(3,15,26,12,soil)
        for i in range(3): line([(4+i,16+3*i),(18,19+3*i),(26-i,16+3*i)],wood)
    elif name=="key":
        oval(14,3,14,14,sun)
        oval(17,6,8,8,blue)
        line([(19,13),(5,27)],sun,4)
        line([(8,24),(12,28)],wood,3)
        line([(11,20),(16,25)],wood,3)
    else:
        poly([(4,8),(11,16),(16,4),(21,16),(28,8),(25,26),(7,26)],sun)
        rect(6,21,20,3,wood)
        oval(12,13,8,10,jade)
        oval(14,15,4,5,lagoon)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["plumefan."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["palace","peacock","aviary",name],
        theme=["palace","peacock"], file=f"portable/plumefan/{name}.png",
        preview=f"portable/plumefan/{name}.png", version="0.1.0", style="pixel-art",
        source="source/plumefan.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




display=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    fanout(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'peacock.png').tobytes()
    unique.add(cell.tobytes())
    display.paste(cell,(32*frame,0))
assert len(unique)==8
display.save(out/"display.png")
records["plumefan.peacock"]["animations"]={"fanout":dict(file="portable/plumefan/display.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"plumefan.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Peacock Palace Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"plumefan-v0.1.0-contact-sheet.png")

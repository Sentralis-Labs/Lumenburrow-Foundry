"""Draw sixteen clothyard sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/clothyard")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["stocks","teasel","nap","tenter","flock","scour","rinse","clips","croppers","folds","bale","cambelt","sheaf","rack","measure","token"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    dark,oak,honey,chalk,blue,claret,glint="#362537","#8e4431","#d28844","#fff1c9","#375883","#932f49","#88e1d9"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def timber(x,y,w,h):
        rect(x,y,w,h,oak)
        rect(x,y,w,1,honey)
        rect(x,y+h-1,w,1,dark)
    def stocks(f):
        for x in (4,24):
            timber(x,4,4,24)
        timber(3,4,26,4)
        for j,x in enumerate((10,21)):
            h=[0,2,5,7,8,6,3,1][(f+j*4)%8]
            rect(x-1,6,3,11-h,wood)
            rect(x-3,14-h,7,6,honey)
            rect(x-3,17-h,7,2,dark)
            rect(x,15-h,2,1,chalk)
            if h<=1:
                rect(x-5,15+h,1,3,glint)
                rect(x+4,16-h,2,2,glint)
        rect(5,20,22,5,teal)
        rect(8,20,15,2,glint)
        timber(3,22,26,5)
        for x in (6,22): rect(x,23,3,3,blue)
    if name=="stocks":
        stocks(0)
    elif name=="teasel":
        line([(7,26),(21,8)],oak,4)
        for i in range(3):
            x,y=9+5*i,11+3*i
            line([(16,14),(x,y)],oak,3)
            oval(x-3,y-6,9,10,honey)
            for z in range(3):
                rect(x+z*2-2,y-4+(z%2)*3,2,2,claret)
    elif name=="nap":
        rect(5,15,22,11,blue)
        rect(7,17,20,3,teal)
        for i in range(7): rect(8+3*i,14-i%3,1,5,chalk)
        line([(5,6),(23,9)],oak,4)
        for x in range(11,23,3): rect(x,9,2,4,honey)
    elif name=="tenter":
        for x in (4,25): timber(x,4,3,24)
        for y in (5,21): timber(3,y,26,3)
        rect(7,9,18,11,claret)
        for x in (8,13,18,23):
            for y in (7,19): rect(x,y,1,4,chalk)
        rect(9,10,2,9,red)
        rect(22,10,1,9,gold)
    elif name=="flock":
        oval(5,16,22,10,honey)
        for x,y in [(4,13),(18,11),(9,6),(11,15)]:
            oval(x,y,11,10,honey)
            oval(x+1,y+1,9,7,"#ffe096")
        rect(16,18,3,2,honey)
    elif name=="scour":
        rect(6,13,20,14,oak)
        rect(8,15,16,9,honey)
        for y in (14,22): rect(5,y,22,3,blue)
        for x,y in [(6,9),(17,8),(12,5),(13,11)]:
            oval(x,y,8,7,glint)
            rect(x+2,y+1,3,2,chalk)
    elif name=="rinse":
        timber(3,18,26,9)
        rect(5,16,22,5,teal)
        rect(8,10,7,15,blue)
        rect(9,10,2,14,sky)
        line([(12,15),(19,11),(23,5)],blue,4)
        for x,y in ((18,17),(23,13),(6,7)): rect(x,y,2,3,glint)
    elif name=="clips":
        for i in range(3):
            x=6+8*i
            y=8+2*(i%2)
            line([(x+2,y),(x-2,y+4),(x-2,y+14),(x+2,y+12),(x+2,y+8)],blue)
            rect(x,y-2,4,5,honey)
    elif name=="croppers":
        oval(3,17,12,11,honey)
        draw.ellipse((6,20,11,24),fill=(0,0,0,0))
        for j in range(2):
            line([(5+j*8,21),(10+j*9,14)],honey,3)
            poly([(8+j*9,15),(16+j*9,4),(19+j*9,4),(14+j*9,16)],blue)
            line([(13+j*9,15),(18+j*9,5)],glint)
    elif name=="folds":
        for i,c in enumerate((claret,blue,teal)):
            y=20-i*6
            rect(5,y,22,7,dark)
            rect(5,y-1,20,6,c)
            rect(8,y+1,9,2,chalk)
            rect(20,y-1,2,6,gold)
    elif name=="bale":
        rect(6,10,21,16,claret)
        poly([(6,10),(11,5),(27,5),(27,10)],red)
        for x in (10,21): rect(x,7,3,19,gold)
        rect(6,15,21,3,honey)
        rect(14,13,5,7,chalk)
        rect(15,15,3,2,red)
    elif name=="cambelt":
        rect(14,4,4,24,oak)
        for x,y in ((10,6),(15,16)):
            oval(x-2,y,12,9,blue)
            rect(x+1,y+2,5,4,glint)
        rect(14,11,4,3,honey)
    elif name=="sheaf":
        for i in range(5):
            x=5+5*i
            line([(15+i%3,26),(x,9)],honey)
            oval(x-2,4+i%2*3,5,8,claret)
            rect(x,6+i%2*3,2,3,red)
        rect(11,18,10,3,teal)
    elif name=="rack":
        for x in (7,24): line([(x-3,26),(x,9),(x+3,26)],oak)
        timber(4,8,24,3)
        for x,c in [(8,claret),(16,teal)]:
            rect(x,8,7,15,c)
            rect(x,19,7,2,chalk)
    elif name=="measure":
        line([(5,23),(24,5)],oak,6)
        line([(4,22),(23,4)],honey,3)
        for i in range(5): rect(6+4*i,20-4*i,2,3,dark)
        rect(14,22,13,4,blue)
        rect(15,23,8,1,glint)
    elif name=="token":
        line([(10,11),(7,7),(13,4),(21,4),(22,10)],claret)
        oval(6,9,20,19,dark)
        oval(6,8,20,19,honey)
        oval(8,10,16,15,gold)
        for x in (11,15,19): rect(x,14,2,7,oak)
        rect(11,16,10,2,oak)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["clothyard."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["cloth","wool","fulling",name],
        theme=["medieval","textiles"], file=f"portable/clothyard/{name}.png",
        preview=f"portable/clothyard/{name}.png", version="0.1.0", style="pixel-art",
        source="source/clothyard.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




pound=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    stocks(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    assert cell.crop((0,25,20,32)).tobytes()==Image.open(out/"stocks.png").crop((0,25,20,32)).tobytes()
    if frame in (0,4):
        hit,raised=(10,21) if frame==0 else (21,10)
        assert cell.getpixel((hit,19))[3]==255 and cell.getpixel((raised,19))[3]==0
    unique.add(cell.tobytes())
    pound.paste(cell,(32*frame,0))
assert len(unique)==8
pound.save(out/"pound.png")
records["clothyard.stocks"]["animations"]={"beat":dict(file="portable/clothyard/pound.png",region=[0,0,256,32],frames=8,fps=10,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"clothyard.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Fulling Yard Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"clothyard-v0.1.0-contact-sheet.png")

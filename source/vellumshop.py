"""Draw sixteen vellumshop sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/vellumshop")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["folio","entry","bay","brace","upper","boards","sign","rack","shelf","lectern","chest","scroll","stand","quill","seal","bookmark"]):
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
    pine,blue,oak,tan,vermilion="#195450","#396996","#713737","#d99355","#d94446"
    def page(f):
        rect(3,7,26,19,oak)
        for x in (5,17):
            rect(x,8,10,16,cream)
            for j in range(5):rect(x+2,11+j*2,6,1,tan)
        x=25-round(f*19/7)
        y=8-min(f,7-f)
        poly([(15,9),(x,y),(x,y+14),(15,23)],sun)
        line([(x,y),(x,y+14)],tan,1)
    def books(x,y,n):
        for j in range(n):
            h=6+j%3
            rect(x+j*3,y-h,3,h,[vermilion,pine,blue,tan][j%4])
            rect(x+j*3,y-h+2,2,1,sun)
    def house():
        rect(5,6,22,21,cream)
        for x in (4,25):rect(x,4,3,24,oak)
        for y in (4,24):rect(4,y,24,3,oak)
    if name=="folio":page(0)
    elif name=="entry":
        for x in (5,21):rect(x,5,6,23,oak)
        rect(4,4,24,8,pine)
        for x in (10,17):rect(x,6,5,4,cream)
        for x in (7,22):rect(x,14,3,5,sun)
    elif name=="bay":
        house()
        rect(7,7,18,15,pine)
        for j in range(5):rect(8+3*j,8,2,6,blue)
        books(8,23,5)
        rect(3,22,26,3,tan)
    elif name=="brace":
        house()
        for j in range(3):
            rect(7+j*6,7,2,17,oak)
            line([(8+j*6,19),(13+j*6,9)],tan)
        rect(6,19,21,2,oak)
    elif name=="upper":
        house()
        for j in range(3):
            rect(8+6*j,10,5,10,blue)
            rect(10+6*j,10,1,10,pine)
        rect(7,14,18,2,oak)
    elif name=="boards":
        for i in range(5):
            for j in range(5):rect(3+i*5,3+j*5,5,5,tan if (i+j)%2 else oak)
    elif name=="sign":
        for x in (8,21):rect(x,4,3,12,oak)
        rect(3,11,26,15,vermilion)
        for x in (8,17):rect(x,14,7,9,cream)
    elif name=="rack":
        rect(14,6,4,20,oak)
        for j in (13,22):
            books(7,j,6)
            rect(5,j,22,3,tan)
        rect(10,25,12,2,oak)
    elif name=="shelf":
        rect(4,4,24,24,oak)
        for j in (14,24):
            books(7,j,6)
            rect(6,j,20,2,tan)
    elif name=="lectern":
        rect(13,12,6,14,oak)
        oval(7,23,18,5,tan)
        rect(4,7,24,11,vermilion)
        for x in (6,17):rect(x,8,9,8,cream)
    elif name=="chest":
        rect(6,6,20,20,oak)
        rect(7,8,18,7,pine)
        books(9,19,5)
        rect(4,18,24,8,tan)
        rect(14,17,4,6,sun)
    elif name=="scroll":
        rect(6,9,20,18,oak)
        for j in range(4):
            rect(8+4*j,6+j%2*3,3,17,cream)
            rect(8+4*j,16,3,3,vermilion)
    elif name=="stand":
        for j in range(3):
            rect(4,6+j*7,24,7,oak)
            for i in range(3):rect(6+i*7,6+j*7,6,6,[blue,tan,vermilion][(i+j)%3])
    elif name=="quill":
        oval(5,17,14,10,blue)
        rect(8,16,8,4,pine)
        poly([(13,18),(18,6),(27,3),(24,13)],tan)
        line([(12,19),(26,5)],oak)
    elif name=="seal":
        oval(6,7,20,20,vermilion)
        oval(9,10,14,14,berry)
        poly([(16,9),(20,18),(16,22),(12,18)],sun)
    else:
        poly([(10,5),(22,5),(22,27),(16,21),(10,27)],pine)
        rect(13,10,6,6,sun)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["vellumshop."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["tudor","book","shop",name],
        theme=["tudor","book"], file=f"portable/vellumshop/{name}.png",
        preview=f"portable/vellumshop/{name}.png", version="0.1.0", style="pixel-art",
        source="source/vellumshop.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




turning=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    page(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'folio.png').tobytes()
    unique.add(cell.tobytes())
    turning.paste(cell,(32*frame,0))
assert len(unique)==8
turning.save(out/"turning.png")
records["vellumshop.folio"]["animations"]={"page":dict(file="portable/vellumshop/turning.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"vellumshop.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Tudor Bookshop Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"vellumshop-v0.1.0-contact-sheet.png")

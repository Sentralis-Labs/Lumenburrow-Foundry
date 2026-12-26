"""Draw sixteen rinkrush sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/rinkrush")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["skater","goalie","referee","puck","stick","net","skate","helmet","glove","whistle","siren","score","rink","trophy","flag","resurfacer"]):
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
    night,indigo,ice,steel,trim,lemon="#17213d","#3455c0","#90e3ff","#778fa3","#ed3e62","#ffbf27"
    def stride(f):
        j=(0,2,4,2,0,-2,-4,-2)[f]
        z=int(f%4 in (1,2))
        for s in (-1,1):
            x=14+s*4+j*s
            line([(14+s*2,17+z),(x,24)],indigo if s==1 else night,3)
            rect(x-2,24,6,2,night)
            rect(x-2,26,7,1,ice)
        rect(9,10+z,11,9,trim)
        rect(9,16+z,11,2,cream)
        oval(10,3+z,11,10,cream)
        rect(10,3+z,11,5,indigo)
        rect(17,8+z,2,2,night)
        line([(9,11+z),(20,16+z),(24,22+j//2),(28,22+j//2)],night,2)
        rect(17,13+z,5,5,lemon)
        rect(11,4,4,2,ice)
        rect(17,8+z,2,2,night)
        rect(21+f%5,27,4,2,night)
    if name=="skater": stride(0)
    elif name=="goalie":
        for x in (6,17):
            rect(x,17,9,11,ice)
            for y in (19,24): rect(x,y,9,2,indigo)
        rect(6,10,20,9,trim)
        oval(9,3,14,13,cream)
        rect(10,7,12,4,night)
        for x in (12,15,18): rect(x,6,1,8,steel)
        for x in (3,21): rect(x,11,8,10,indigo)
    elif name=="referee":
        rect(4,7,24,9,night)
        rect(9,9,14,18,night)
        for x in (10,14,18): rect(x,9,2,17,cream)
        rect(13,7,6,4,steel)
        for x in (4,23): rect(x,10,5,4,trim)
    elif name=="puck":
        oval(4,10,24,14,night)
        rect(4,12,24,6,night)
        oval(4,7,24,12,steel)
        oval(6,8,20,9,night)
        rect(10,11,12,2,indigo)
    elif name=="stick":
        line([(24,4),(12,25),(4,25)],night,4)
        line([(24,4),(21,10)],trim,4)
        for x in (5,8): rect(x,23,2,5,steel)
    elif name=="net":
        for x in range(7,27,4): rect(x,9,2,14,steel)
        for y in (11,16,21): rect(6,y,20,2,steel)
        line([(4,25),(4,7),(27,7),(27,25)],trim,4)
    elif name=="skate":
        rect(6,4,11,16,night)
        rect(6,13,20,8,night)
        for y in (6,10,14): rect(12,y,6,2,cream)
        for x in (8,20): rect(x,21,3,5,steel)
        line([(5,26),(23,26),(27,24)],steel,3)
    elif name=="helmet":
        oval(5,5,22,21,indigo)
        rect(11,13,17,10,night)
        rect(12,14,15,5,ice)
        rect(16,19,2,7,steel)
        rect(10,8,9,2,cream)
    elif name=="glove":
        rect(7,7,16,21,trim)
        for x in (7,13,19): rect(x,5,5,12,indigo)
        rect(4,12,5,9,indigo)
        rect(7,21,17,5,cream)
    elif name=="whistle":
        oval(4,10,16,16,steel)
        oval(8,14,8,8,night)
        rect(12,9,16,7,steel)
        rect(17,9,4,4,night)
        for x in (17,23): rect(x,4,2,3,lemon)
    elif name=="siren":
        oval(8,6,16,20,trim)
        rect(8,14,16,9,trim)
        rect(5,22,22,6,steel)
        rect(11,10,4,8,cream)
        for x in (4,16,27): rect(x,3,2,4,lemon)
    elif name=="score":
        rect(3,6,26,20,steel)
        rect(5,8,22,16,night)
        rect(8,11,3,10,lemon)
        rect(17,11,7,10,trim)
        rect(19,13,3,6,night)
    elif name=="rink":
        oval(3,6,26,20,ice)
        rect(8,6,16,20,ice)
        for x in (9,22): rect(x,7,2,18,indigo)
        rect(15,6,2,20,trim)
        oval(12,12,8,8,trim)
        oval(14,14,4,4,ice)
    elif name=="trophy":
        oval(3,6,26,12,wood)
        oval(6,8,20,8,cream)
        rect(14,15,4,10,wood)
        oval(8,5,16,16,lemon)
        rect(8,4,16,9,lemon)
        rect(11,6,3,8,cream)
        rect(8,24,16,4,night)
    elif name=="flag":
        rect(5,3,3,26,night)
        poly([(8,4),(29,11),(8,19)],trim)
        rect(11,9,5,5,cream)
    else:
        rect(4,13,24,10,indigo)
        rect(5,5,11,9,steel)
        rect(7,6,7,6,teal)
        rect(16,10,11,6,trim)
        for x in (6,18): oval(x,19,8,8,night)
        rect(3,25,9,3,steel)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["rinkrush."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["hockey","ice","sports",name],
        theme=["hockey","ice"], file=f"portable/rinkrush/{name}.png",
        preview=f"portable/rinkrush/{name}.png", version="0.1.0", style="pixel-art",
        source="source/rinkrush.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




glide=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    stride(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'skater.png').tobytes()
    unique.add(cell.tobytes())
    glide.paste(cell,(32*frame,0))
assert len(unique)==8
glide.save(out/"glide.png")
records["rinkrush.skater"]["animations"]={"stride":dict(file="portable/rinkrush/glide.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"rinkrush.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Ice Hockey Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"rinkrush-v0.1.0-contact-sheet.png")

"""Draw sixteen stardross sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/stardross")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["tug","drill","tank","probe","magnet","freight","crusher","furnace","sorter","belt","laser","fan","asteroid","ore","ingot","hatch"]):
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
    shade,hull,plasma,glow,amber,rose="#161633","#585392","#199cd6","#66f9ed","#ffad47","#f64e81"
    def boost(f):
        rise=(0,-1,-1,-1,0,1,1,1)[f]
        poly([(15,4+rise),(26,19+rise),(5,19+rise)],hull)
        rect(12,8+rise,7,12,rose)
        rect(13,9+rise,5,5,glow)
        for j in (0,1):
            x=6+13*j
            rect(x,13+rise,6,9,shade)
            rect(x,15+rise,6,3,amber)
            h=(f+3*j)%5+3
            poly([(x,21+rise),(x+5,21+rise),(x+2,21+h+rise)],plasma)
            rect(x+1,21+rise,4,h-2,glow)
    if name=="tug": boost(0)
    elif name=="drill":
        for i in range(5):
            rect(14-i,3+3*i,4+2*i,3,amber if i%2 else rose)
        rect(6,17,20,9,hull)
        rect(10,18,12,4,glow)
        for x in (8,20):rect(x,25,4,4,plasma)
    elif name=="tank":
        rect(5,11,22,12,hull)
        for x in (3,20):
            oval(x,5,9,22,plasma)
            for y in (11,20):rect(x,y,9,3,glow)
        rect(13,7,6,18,rose)
    elif name=="probe":
        for x in (2,20):
            for y in (7,14,21):rect(x,y,10,6,hull)
        rect(10,12,12,9,amber)
        rect(14,5,4,13,glow)
        oval(12,3,8,7,plasma)
    elif name=="magnet":
        draw.arc((5,4,26,28),0,180,fill=rose,width=6)
        for x in (5,21):
            rect(x,6,6,11,rose)
            rect(x,3,6,6,hull)
    elif name=="freight":
        rect(12,4,8,23,shade)
        rect(14,6,4,5,glow)
        for x in (4,20):
            for y in range(8,26,6):rect(x,y,8,5,amber if y!=14 else rose)
    elif name=="crusher":
        poly([(3,6),(28,6),(21,18),(11,18)],plasma)
        rect(5,17,22,11,hull)
        for x in (7,17):oval(x,13,9,9,shade)
        rect(5,5,22,4,glow)
    elif name=="furnace":
        oval(6,6,20,21,hull)
        for y in (8,21):rect(4,y,24,5,rose)
        for x in (10,15,20):rect(x,12,3,10,amber)
        rect(10,4,12,5,shade)
    elif name=="sorter":
        for i,c in enumerate((rose,plasma,glow)):
            x=4+i*9
            rect(x,6,7,19,c)
            rect(x+1,4,5,5,hull)
            rect(x+1,13,5,3,shade)
        rect(3,23,26,5,hull)
    elif name=="belt":
        rect(3,18,26,9,hull)
        for x in (5,12,19):oval(x,19,7,7,shade)
        rect(9,6,14,12,rose)
        rect(14,6,4,12,amber)
    elif name=="laser":
        rect(6,4,20,6,shade)
        rect(22,6,5,22,hull)
        poly([(6,10),(18,10),(12,16)],plasma)
        rect(11,14,2,12,rose)
        rect(4,24,24,4,shade)
    elif name=="fan":
        oval(3,3,26,26,hull)
        for x,y in ((15,6),(24,14),(15,24),(6,14)):
            line([(15,15),(x,y)],glow,5)
        oval(11,11,9,9,shade)
    elif name=="asteroid":
        poly([(4,11),(14,3),(25,6),(29,17),(17,28),(6,24)],hull)
        oval(10,10,9,8,shade)
        oval(19,16,6,6,plum)
        rect(11,20,5,3,rose)
    elif name=="ore":
        for x,y in ((3,15),(12,6),(19,13)):
            poly([(x,y+5),(x+6,y),(x+10,y+6),(x+3,y+13)],plasma)
            rect(x+4,y+3,4,4,glow)
    elif name=="ingot":
        for x,y in ((3,16),(16,16),(9,7)):
            poly([(x,y+9),(x+3,y),(x+10,y),(x+13,y+9)],amber)
            rect(x+2,y+6,10,4,wood)
    else:
        rect(6,5,20,22,hull)
        rect(11,9,10,9,shade)
        rect(14,12,4,4,glow)
        for x in (3,24):rect(x,10,5,12,rose)
        rect(10,21,12,3,amber)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["stardross."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["retro","mining","asteroid",name],
        theme=["retro","mining"], file=f"portable/stardross/{name}.png",
        preview=f"portable/stardross/{name}.png", version="0.1.0", style="pixel-art",
        source="source/stardross.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




thrust=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    boost(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'tug.png').tobytes()
    unique.add(cell.tobytes())
    thrust.paste(cell,(32*frame,0))
assert len(unique)==8
thrust.save(out/"thrust.png")
records["stardross.tug"]["animations"]={"boost":dict(file="portable/stardross/thrust.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"stardross.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Asteroid Refinery Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"stardross-v0.1.0-contact-sheet.png")

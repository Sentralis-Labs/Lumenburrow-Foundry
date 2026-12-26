"""Draw sixteen puffinpin sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/puffinpin")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["puffin","gull","gannet","shag","tern","auk","arch","steps","spire","ridge","nest","skerry","scope","guide","feather","binoculars"]):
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
    dark,sea,slate,foam,grass="#18243e","#228484","#6584a2","#e2f3eb","#98bd51"
    def bill(f):
        x=(0,1,2,2,1,0,-1,-1)[f]
        tuck=(0,0,0,1,2,2,1,0)[f]
        for i in (9,17):rect(i,25,6,3,wood)
        oval(5,12+tuck,19,14-tuck,dark)
        oval(11,14,12,12,foam)
        oval(7+x,4+tuck,16,15,dark)
        oval(11+x,6+tuck,11,11,foam)
        if f in (3,4):rect(14+x,11+tuck,5,1,dark)
        else:oval(15+x,9+tuck,3,4,dark)
        poly([(20+x,10+tuck),(27+x,15+tuck),(20+x,17+tuck)],red)
        rect(19+x,10+tuck,3,7,sun)
    def seabird(x,y,c,b):
        oval(5,15,20,10,c)
        oval(3,16,14,6,slate)
        line([(18,19),(x,y)],c,6)
        oval(x-4,y-4,8,8,c)
        rect(x+1,y-2,2,2,ink if c!=dark else sun)
        poly([(x+2,y),(29,y+2),(x+2,y+3)],b)
        for i in (12,18):rect(i,24,2,4,wood)
    def stack(x,y,w,h):
        rect(x,y,w,h,dark)
        rect(x,y,w//2,h,slate)
        rect(x,y,w,3,grass)
    if name=="puffin":bill(0)
    elif name=="gull":seabird(22,12,foam,sun)
    elif name=="gannet":
        seabird(20,7,foam,slate)
        rect(18,3,5,2,sun)
        rect(3,17,5,3,dark)
    elif name=="shag":
        seabird(21,8,dark,wood)
        line([(21,6),(24,3)],sea);line([(18,12),(15,18),(8,18)],sea,2);rect(22,6,2,2,sun)
    elif name=="tern":
        seabird(20,14,foam,red)
        rect(16,10,8,2,dark);rect(21,12,2,2,dark)
        line([(8,17),(3,13)],slate)
        line([(8,21),(3,24)],slate)
    elif name=="auk":
        seabird(19,10,dark,dark)
        oval(10,19,13,7,foam)
        rect(24,11,1,3,foam)
    elif name=="arch":
        stack(3,9,7,18);stack(21,6,8,21);stack(8,7,15,7)
    elif name=="steps":
        for j in range(5):stack(3+j*5,21-4*j,5,6+4*j)
    elif name=="spire":
        for i,h in enumerate([12,18,24,14]):stack(5+i*6,27-h,6,h)
    elif name=="ridge":
        for i in range(6):stack(4+i*4,6+abs(i-2)*5,4,21-abs(i-2)*5)
    elif name=="nest":
        oval(3,11,26,15,wood)
        oval(5,11,22,11,soil)
        for x,y in ((7,10),(13,6),(18,11)):oval(x,y,7,10,foam)
    elif name=="skerry":
        oval(3,15,26,12,sea)
        oval(6,12,20,10,slate)
        for i in range(4):line([(15,17),(7+i*5,8+i%2*4)],grass,3)
    elif name=="scope":
        line([(6,21),(24,9)],dark,10)
        line([(20,6),(27,16)],sea,4)
        line([(22,5),(28,13)],slate,2)
    elif name=="guide":
        rect(6,3,20,26,sea);rect(8,5,3,22,dark)
        line([(13,11),(18,15),(23,10)],foam)
        rect(13,21,10,2,sun)
    elif name=="feather":
        poly([(5,26),(9,13),(18,4),(27,3),(26,13),(19,21)],slate)
        line([(4,28),(23,8)],foam)
        line([(14,18),(14,10)],foam)
    else:
        for x in (3,17):
            rect(x+2,5,8,17,dark)
            oval(x,14,13,13,slate);oval(x+2,16,9,9,sea);rect(x+4,18,3,3,foam)
        rect(12,10,8,5,dark)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["puffinpin."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["birds","fjord","coast",name],
        theme=["birds","fjord"], file=f"portable/puffinpin/{name}.png",
        preview=f"portable/puffinpin/{name}.png", version="0.1.0", style="pixel-art",
        source="source/puffinpin.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




blinking=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    bill(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'puffin.png').tobytes()
    unique.add(cell.tobytes())
    blinking.paste(cell,(32*frame,0))
assert len(unique)==8
blinking.save(out/"blinking.png")
records["puffinpin.puffin"]["animations"]={"bill":dict(file="portable/puffinpin/blinking.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"puffinpin.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Fjord Birdwatching Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"puffinpin-v0.1.0-contact-sheet.png")

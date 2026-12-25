"""Draw sixteen shellrock sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/shellrock")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["egg","nest","flame","cradle","pool","briar","brook","crest","hatch","wing","claw","scale","perch","roost","treat","wyrm"]):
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
    coal,ash,gem,ice,violet="#232037","#676584","#258993","#71ecd3","#ac59aa"
    def rock(f):
        x=[16,18,20,19,16,14,12,13][f]
        y=[5,4,6,7,6,5,6,7][f]
        oval(4,21,24,7,coal)
        poly([(x-3,y),(x+3,y),(22,12),(24,20),(20,25),(11,25),(8,20),(10,12)],gem)
        line([(x-2,y+2),(12,13),(11,17)],ice)
        poly([(14,18),(17,13),(20,18),(17,22)],sun)
        rect(x-1,y+3,3,2,cream)
    def drake(x,y,c):
        oval(x,y,15,13,c)
        rect(x+7,y+6,13,7,c)
        rect(x+7,y+4,4,4,cream)
        rect(x+9,y+5,2,3,coal)
        rect(x+16,y+7,2,2,coal)
        poly([(x+2,y+4),(x-3,y-4),(x+6,y+1)],sun)
    if name=="egg": rock(0)
    elif name=="nest":
        oval(3,12,26,15,ash)
        for x,y,c in [(11,4,violet),(6,10,red),(17,10,gem)]: oval(x,y,9,12,c)
        for i in range(4): oval(4+i*6,18+i%2,7,8,coal)
    elif name=="flame":
        poly([(3,24),(6,7),(11,14),(17,3),(19,15),(24,9),(28,24),(15,28)],red)
        poly([(9,24),(15,12),(22,24),(16,27)],sun)
    elif name=="cradle":
        oval(9,4,14,18,violet)
        rect(14,8,4,6,sun)
        for x in (4,24): rect(x,14,4,13,ash)
        poly([(5,15),(26,15),(20,23),(11,23)],wood)
        rect(4,14,24,3,sun)
    elif name=="pool":
        oval(4,9,24,16,coal)
        oval(4,7,24,13,gem)
        oval(7,9,18,8,ice)
        for i in range(3): rect(11-i,18+i*3,9+2*i,3,[ash,coal,ash][i])
    elif name=="briar":
        for i in range(4): poly([(4+i*4,16),(5+i*4,6+i),(9+i*4,15)],sage)
        drake(8,12,moss)
    elif name=="brook":
        for i in range(3): line([(12,16),(4,7+i*8)],ice,4)
        drake(9,10,gem)
    elif name=="crest":
        drake(8,11,red)
        poly([(14,11),(13,4),(18,8),(23,4),(21,12)],sun)
        rect(10,22,12,4,wood)
    elif name=="hatch":
        drake(8,8,violet)
        poly([(4,15),(10,20),(14,15),(20,20),(26,15),(23,26),(10,27)],ash)
        line([(6,16),(10,20),(14,16),(20,20),(25,16)],cream)
    elif name=="wing":
        poly([(4,26),(8,9),(26,4),(22,12),(28,17),(19,18),(19,25),(12,21)],red)
        for p in [(25,5),(26,17),(19,24)]: line([(5,25),(10,10),p],sun)
    elif name=="claw":
        oval(5,6,21,14,ash)
        for x in (6,13,20): poly([(x,15),(x+6,15),(x+2,27)],sun)
    elif name=="scale":
        poly([(5,10),(16,4),(26,10),(24,19),(16,28),(7,19)],gem)
        line([(8,11),(16,17),(24,11)],ice,3)
        rect(14,7,4,5,cream)
    elif name=="perch":
        line([(15,26),(17,8)],soil,4)
        line([(16,21),(8,15)],wood,3)
        oval(3,12,12,6,sun)
        oval(10,4,18,7,gem)
        oval(8,23,16,5,ash)
    elif name=="roost":
        rect(6,14,20,14,ash)
        oval(11,16,10,12,coal)
        poly([(3,15),(16,4),(28,15)],gem)
        for x in (8,20): rect(x,5,4,6,sun)
    elif name=="treat":
        line([(6,26),(18,14)],soil,6)
        line([(6,26),(18,14)],cream,3)
        oval(11,4,17,17,wood)
        oval(14,5,13,12,red)
        oval(17,8,7,6,cream)
    else:
        line([(6,18),(10,25),(22,25),(26,18),(23,9),(13,9),(10,15),(17,20)],gem,5)
        drake(7,7,ice)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["shellrock."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["dragon","nursery","fantasy",name],
        theme=["dragon","nursery"], file=f"portable/shellrock/{name}.png",
        preview=f"portable/shellrock/{name}.png", version="0.1.0", style="pixel-art",
        source="source/shellrock.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




wobble=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    rock(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'egg.png').tobytes()
    unique.add(cell.tobytes())
    wobble.paste(cell,(32*frame,0))
assert len(unique)==8
wobble.save(out/"wobble.png")
records["shellrock.egg"]["animations"]={"rock":dict(file="portable/shellrock/wobble.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"shellrock.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Emberwing Nursery Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"shellrock-v0.1.0-contact-sheet.png")

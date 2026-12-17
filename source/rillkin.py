"""Draw sixteen rillkin sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/rillkin")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["mosskip","riftfin","flamelid","sudshell","reedbat","opalisk","sprayer","mudkite","oreling","fogtail","plumewing","crowncoil","rillbird","amberpod","purl","bellcap"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    plum,night,stone,sky,deep,lagoon,mint,sun,red,fire,foam="#623665","#241e3b","#8564a6","#72d9ff","#215088","#14837c","#67ebc4","#ffbd46","#b73561","#fa7544","#fff3b6"
    def line(points,c,w=2):
        draw.line(points,c,width=w)
    def eye(x,y):
        rect(x,y,3,4,night);rect(x+1,y,2,1,foam)
    def gem(x,y,c):
        poly([(x,y-4),(x+3,y),(x,y+4),(x-3,y)],c)
        rect(x-1,y-2,1,3,foam)
    def pad(x,y):
        oval(x-4,y,9,4,deep);rect(x-2,y,4,1,sky)
    if name=="mosskip":
        for x in [9,21]:pad(x,24)
        oval(6,12,21,14,lagoon);oval(7,15,16,10,mint)
        for x in [11,20]:
            oval(x-3,9,8,10,lagoon);eye(x,12)
        line([(11,20),(15,21),(19,20)],deep,1)
        gem(16,8,sun)
    elif name=="riftfin":
        poly([(12,17),(4,7),(6,17),(3,24)],stone)
        oval(8,11,20,13,deep);oval(15,13,13,10,sky)
        for j in range(3):
            x=11+j*3
            poly([(x,13),(x-2,5),(x+4,11)],fire)
            rect(x,14,2,5,lagoon)
        eye(22,14);poly([(17,20),(12,27),(21,23)],mint)
    elif name=="flamelid":
        oval(5,14,22,14,red)
        oval(7,13,17,11,fire);eye(16,16)
        for x in [9,16,23]:
            line([(x,16),(x-3,11),(x+1,6)],sun)
            rect(x,4,3,4,foam)
        line([(9,14),(16,12),(23,14)],plum,3)
    elif name=="sudshell":
        oval(3,21,24,7,lagoon);oval(19,15,9,10,mint)
        line([(21,18),(21,12),(26,9)],sky);oval(23,6,6,6,stone);eye(24,7)
        oval(4,8,17,17,stone);oval(6,9,11,13,plum)
        line([(10,20),(8,16),(11,13),(14,16),(12,17)],sky)
        oval(6,3,6,6,mint);rect(7,4,2,2,foam)
    elif name=="reedbat":
        for s in [-1,1]:
            poly([(16,17),(16+s*8,7),(16+s*13,4),(16+s*11,17),(16+s*6,14),(16+s*4,22)],plum)
            line([(16+s*4,15),(16+s*9,10),(16+s*11,13)],stone)
        oval(11,11,11,13,deep);eye(13,14);eye(18,14)
        rect(13,22,2,6,red);rect(18,22,2,6,red)
        gem(16,9,fire)
    elif name=="opalisk":
        line([(7,10),(5,16),(8,22),(16,19)],deep,4)
        for x in [9,18]:rect(x,20,4,8,lagoon)
        oval(6,13,18,11,lagoon);oval(16,9,13,10,deep)
        for x,y in [(9,13),(14,11),(19,8)]:gem(x,y,stone)
        eye(22,12);rect(24,17,5,1,fire)
    elif name=="sprayer":
        for s in [-1,1]:
            for j in [0,4,8]:
                line([(16+5*s,18+j//2),(16+s*(12-j//2),18+j)],red)
            oval(4 if s<0 else 21,10,8,9,fire)
        oval(8,14,17,11,red);eye(11,16);eye(19,16)
        for s in [-1,1]:line([(16,15),(16,8),(16+5*s,5),(16+7*s,7)],lagoon)
    elif name=="mudkite":
        line([(16,17),(18,23),(24,26)],plum,2)
        poly([(3,12),(12,11),(16,6),(20,11),(28,12),(18,22),(14,22)],deep)
        poly([(6,13),(16,13),(26,13),(16,19)],lagoon)
        eye(11,11);eye(18,11);gem(16,19,sun)
    elif name=="oreling":
        pad(10,24);pad(21,24)
        poly([(8,22),(10,11),(20,9),(25,21),(21,25),(12,25)],stone)
        rect(11,15,10,6,night);rect(13,17,2,2,mint);rect(18,17,2,2,mint)
        for x,y in [(9,11),(15,7),(21,10)]:gem(x,y,mint)
        oval(3,17,6,7,sky);oval(23,16,6,7,sky)
    elif name=="fogtail":
        oval(4,15,12,12,sky);oval(6,17,8,7,deep);oval(10,11,16,13,lagoon)
        for x in [13,20]:rect(x,21,3,7,stone)
        oval(15,9,13,11,mint)
        poly([(16,11),(15,4),(21,10),(26,4),(26,12)],sky)
        eye(21,12)
        for j in range(3):oval(4+j*2,14-j*4,6-j,6-j,sky)
    elif name=="plumewing":
        for s in [-1,1]:
            oval(4 if s==-1 else 17,6,11,13,fire)
            oval(6 if s==-1 else 17,17,9,9,red)
            gem(9 if s==-1 else 22,12,sun)
            line([(16,11),(16+s*4,4)],mint)
        oval(12,10,8,17,deep);eye(15,12);rect(14,20,5,2,mint)
    elif name=="crowncoil":
        line([(7,20),(5,24),(8,25),(21,24),(15,19),(10,17),(15,11),(22,12)],mint,4)
        oval(15,9,13,10,lagoon);eye(21,11)
        poly([(15,10),(14,5),(18,8),(21,3),(23,8),(27,5),(26,10)],sun)
        rect(25,17,4,1,fire)
    elif name=="rillbird":
        for x in [13,18]:rect(x,18,2,9,red);rect(x-2,26,5,2,red)
        oval(8,11,17,12,deep);oval(13,9,9,13,lagoon)
        oval(9,5,11,9,stone);eye(11,7)
        poly([(4,13),(10,9),(11,12)],fire)
        poly([(14,15),(28,10),(21,19)],mint)
    elif name=="amberpod":
        oval(8,9,16,18,red)
        for s in [-1,1]:
            line([(16+s*6,16),(16+s*10,12),(16+s*11,21)],plum)
            line([(16+s*5,19),(16+s*9,22),(16+s*9,26)],plum)
        oval(10,12,12,13,fire)
        gem(16,18,sun);rect(13,7,6,4,night)
        rect(14,8,4,1,sky)
    elif name=="purl":
        line([(8,25),(7,20),(12,17),(11,22),(16,25),(22,22),(22,11)],plum,4)
        oval(12,6,15,12,deep);oval(9,11,12,7,lagoon)
        line([(25,12),(27,20),(24,25)],stone)
        eye(15,9);rect(9,16,5,2,mint);gem(20,7,red)
    else:
        for j in range(4):
            line([(9+j*5,16),(7+j*5,21),(10+j*5,26)],deep)
        oval(5,7,22,14,lagoon);oval(7,5,18,12,stone)
        eye(11,11);eye(18,11)
        for x in [8,16,24]:oval(x-2,17,5,5,red)
        rect(14,7,5,2,sky)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["rillkin."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["creature","spring","spirit",name],
        theme=["cavern","fantasy"], file=f"portable/rillkin/{name}.png",
        preview=f"portable/rillkin/{name}.png", version="0.1.0", style="pixel-art",
        source="source/rillkin.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"rillkin.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Rillkin   /   Spring dwellers     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"rillkin-v0.1.0-contact-sheet.png")

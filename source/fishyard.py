"""Draw sixteen fishyard sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/fishyard")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["stall","balance","block","oysters","cod","icebox","lobster","squid","kelp","board","sardines","tuna","pail","skewers","knife","bell"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    plum,indigo,blue,pool,wave,ice,reed,leaf,peach,coral,brick,bark="#382c56","#4e4b89","#497fb8","#339ca3","#60d6bc","#c4edeb","#b6ca68","#598658","#ffc389","#fa784f","#a75550","#644253"
    def d(x,y,r,c):
        oval(x-r,y-r,2*r+1,2*r+1,c)
    def ln(p,c,w=2):
        draw.line(p,c,width=w)
    def eye(x,y):
        d(x,y,2,plum);rect(x,y-1,1,1,ice)
    def crate():
        rect(5,18,22,10,bark)
        for y in (19,24):
            rect(6,y,20,3,brick)
            rect(6,y,20,1,peach)
        for x in (6,23):
            rect(x,17,3,11,coral)
            rect(x+1,20,1,2,plum)
    if name=="stall":
        for x in (6,23):
            rect(x,7,3,21,brick)
        for j in range(5):
            x=3+j*5
            poly([(x+2,5),(x+6,5),(x+4,12),(x,12)],ice if j%2 else coral)
            rect(x,12,5,2,blue if j%2 else brick)
        rect(3,19,26,4,brick);rect(4,19,24,2,peach)
        for x in range(7,25,6):
            oval(x-1,15,6,4,pool);rect(x,16,2,1,ice)
    elif name=="balance":
        rect(14,9,4,18,brick);rect(7,25,18,3,brick)
        ln([(5,13),(25,9)],peach,3);d(15,11,3,coral)
        for x,y in [(7,14),(24,10)]:
            ln([(x-4,y+6),(x,y),(x+4,y+6)],blue,1)
            poly([(x-5,y+6),(x+5,y+6),(x+2,y+10),(x-2,y+10)],pool)
            rect(x-4,y+6,9,1,ice)
    elif name=="block":
        rect(7,18,18,10,bark)
        for x in (10,16,21):
            rect(x,19,2,8,brick)
        oval(4,14,24,9,coral);oval(7,15,18,6,peach)
        poly([(9,9),(18,6),(21,14),(12,18)],blue)
        ln([(12,17),(21,14)],ice);ln([(18,7),(25,4)],coral,3)
    elif name=="oysters":
        for y in (12,16):
            for x in (9,15,21):
                oval(x-4+(y%3),y-3,8,8,indigo)
                oval(x-3+(y%3),y-2,6,5,ice)
                rect(x,y,3,2,peach)
        crate()
    elif name=="cod":
        for x in (5,25):
            rect(x,8,2,20,bark)
        rect(4,8,24,3,brick)
        for x in (10,16,22):
            poly([(x-2,9),(x+2,9),(x,13),(x+3,18),(x+1,24),(x-2,22),(x-3,18),(x,13)],brick)
            ln([(x,13),(x,22)],peach,2)
    elif name=="icebox":
        rect(5,13,22,15,indigo);rect(7,16,18,9,blue)
        rect(5,9,21,5,pool);rect(6,9,19,2,wave)
        rect(13,14,6,5,ice)
        ln([(4,14),(3,21),(27,21),(28,14)],plum)
    elif name=="lobster":
        for x in (7,23):
            ln([(x,14),(16,19)],brick,3)
            oval(x-4,8,9,10,coral)
            rect(x,7,2,6,plum)
        for y in (15,19,23):
            ln([(7,y+3),(15,y),(24,y+3)],coral)
        oval(11,11,10,16,brick);eye(13,13);eye(18,13)
        for y in (17,21,25):
            rect(13,y,6,2,coral)
        rect(11,26,10,2,coral)
    elif name=="squid":
        for x in (7,12,17,22):
            ln([(15,18),(x,23),(x+3,27)],brick,3)
        poly([(16,5),(24,14),(21,20),(10,20),(7,14)],coral)
        poly([(16,7),(19,16),(12,16)],peach)
        eye(12,18);eye(19,18)
    elif name=="kelp":
        for j in range(5):
            x=8+4*j
            ln([(15,26),(x,17),(x+2,10+j%3),(x,6+j%2)],leaf if j%2 else pool,4)
            ln([(x,15),(x+2,11)],wave,1)
        rect(9,19,14,4,peach);rect(11,23,10,5,pool)
    elif name=="board":
        for x in (6,23):
            rect(x,8,3,20,bark)
        rect(4,5,24,19,brick);rect(6,7,20,15,plum)
        oval(9,10,10,6,ice)
        poly([(17,13),(22,10),(22,16)],ice)
        rect(11,11,2,2,plum)
        for x in (9,14,19):
            rect(x,18,3,2,peach)
    elif name=="sardines":
        for x in (9,16,23):
            poly([(x-3,7),(x,10),(x+3,7),(x+1,12),(x+3,17),(x+1,22),(x-3,22),(x-3,15),(x-1,12)],blue)
            rect(x-1,13,2,6,ice)
        crate()
    elif name=="tuna":
        poly([(3,22),(10,15),(20,16),(28,12),(26,20),(29,26),(20,23),(12,27),(5,25)],indigo)
        poly([(4,23),(14,19),(24,20),(14,26),(6,25)],ice)
        poly([(10,16),(12,10),(18,16)],blue)
        poly([(12,21),(17,20),(18,25)],pool)
        eye(8,21)
        rect(7,26,14,2,bark)
    elif name=="pail":
        oval(6,6,19,21,bark);oval(8,8,15,17,ice)
        poly([(5,13),(27,13),(24,27),(9,27)],pool)
        rect(4,12,24,4,blue);rect(5,12,22,2,wave)
        rect(11,17,3,8,wave);rect(9,26,15,2,indigo)
    elif name=="skewers":
        for x in (6,16,25):
            ln([(x,26),(x+2,7)],bark)
            for y in (10,15,20):
                oval(x-2,y-2,7,5,coral);rect(x,y-1,3,2,peach)
        rect(3,24,26,4,bark);rect(5,24,22,2,brick)
    elif name=="knife":
        rect(6,20,20,8,brick);rect(8,20,16,3,peach)
        for j in range(3):
            x=9+j*6
            rect(x,12-j*2,4,9+j*2,blue);rect(x,14-j*2,1,6+j*2,ice)
            rect(x+1,8-j*2,2,6,bark)
    elif name=="bell":
        rect(14,7,3,20,bark);rect(8,25,16,3,brick)
        ln([(6,14),(6,6),(24,6),(24,14)],bark,3)
        for x in (7,23):
            dotx=x-5
            oval(dotx+2,11,7,10,coral);rect(dotx,18,11,3,peach)
            rect(x-1,21,3,2,brick)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["fishyard."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["market","fish","harbor",name],
        theme=["coastal","village"], file=f"portable/fishyard/{name}.png",
        preview=f"portable/fishyard/{name}.png", version="0.1.0", style="pixel-art",
        source="source/fishyard.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"fishyard.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Fishyard   /   Quayside market     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"fishyard-v0.1.0-contact-sheet.png")

"""Draw sixteen harpbeat sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/harpbeat")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["drummer","lutenist","herald","piper","ringer","lyrist","lute","harp","flutes","bell","horn","tabour","hat","standard","platform","curtain"]):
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
    gold,navy,jade,ruby,silk,oak,skin="#ffbe48","#273051","#13877a","#cb3456","#fff3cf","#994830","#e59157"
    def bard(c,hat,face):
        rect(9,13,14,12,c)
        rect(9,22,14,3,gold)
        for x in (10,18): rect(x,25,5,4,navy)
        oval(10,5,12,11,face)
        for x in (12,18): rect(x,10,2,2,navy)
        rect(8,6,16,3,hat)
        rect(12,3,10,4,c)
        line([(20,6),(25,3)],gold if hat==navy else silk,2)
    def beat(f):
        bard(ruby,ruby,skin)
        rect(8,17,16,9,oak)
        for x in (9,15,21): rect(x,19,2,6,gold)
        rect(8,17,16,3,silk)
        for s in (-1,1):
            h=(0,2,5,7,8,6,4,1)[(f+(4 if s>0 else 0))%8]
            x=16+s*10
            line([(16+s*6,15),(x,15+h//2)],ruby,3)
            line([(x,15+h//2),(16+s*5,11+h)],gold,2)
            rect(x-1,14+h//2,3,3,skin)
    if name=="drummer": beat(0)
    elif name=="lutenist":
        bard(jade,jade,cream)
        oval(5,15,13,12,"#c87542")
        line([(13,21),(28,11)],oak,4)
        oval(9,18,5,5,navy)
    elif name=="herald":
        bard(navy,ruby,"#c87542")
        rect(19,15,8,9,ruby)
        line([(16,14),(27,14)],gold,2)
        poly([(22,14),(29,10),(29,18)],gold)
    elif name=="piper":
        bard(jade,navy,skin)
        for i in range(5): rect(9+i*3,14,2,11-i,gold)
        rect(9,17,14,2,oak)
    elif name=="ringer":
        bard(ruby,jade,skin)
        for x in (5,26):
            line([(x,14),(16,18)],oak,2)
            oval(x-3,12,7,8,sun)
    elif name=="lyrist":
        bard(navy,navy,skin)
        line([(8,14),(11,24),(21,24),(24,14)],gold,3)
        for x in (13,16,19): rect(x,15,1,9,silk)
        rect(7,14,18,2,"#c87542")
    elif name=="lute":
        oval(4,11,18,17,oak)
        oval(5,11,16,15,"#c87542")
        line([(13,18),(27,5)],soil,4)
        oval(9,15,7,7,navy)
    elif name=="harp":
        line([(6,6),(10,25),(25,25),(26,5),(6,6)],oak,4)
        for x in range(11,25,4): rect(x,8,2,16,gold)
    elif name=="flutes":
        for j in range(6):
            rect(4+j*4,4,3,24-j*2,gold)
            rect(4+j*4,4,3,2,soil)
        rect(3,9,25,3,ruby)
    elif name=="bell":
        rect(14,4,4,10,oak)
        oval(7,10,18,16,gold)
        rect(5,21,22,4,"#c87542")
        rect(14,25,4,3,oak)
        rect(11,13,3,6,silk)
    elif name=="horn":
        line([(4,22),(24,12)],gold,4)
        poly([(16,13),(24,4),(29,18),(17,16)],gold)
        rect(8,20,9,8,ruby)
    elif name=="tabour":
        rect(5,8,22,18,ruby)
        for x in (5,13,21): line([(x,11),(x+4,23),(x+6,11)],gold,2)
        oval(5,4,22,10,silk)
        rect(5,24,22,3,oak)
    elif name=="hat":
        oval(6,10,19,14,jade)
        rect(3,19,26,5,teal)
        line([(18,17),(27,4)],ruby,4)
        oval(15,15,6,6,gold)
    elif name=="standard":
        rect(5,6,22,3,oak)
        poly([(8,9),(24,9),(24,21),(16,28),(8,21)],jade)
        poly([(16,11),(21,17),(16,23),(11,17)],gold)
    elif name=="platform":
        poly([(3,14),(10,6),(23,6),(29,14)],wood)
        rect(3,14,26,10,oak)
        for x in range(5,28,5): rect(x,17,3,4,gold)
    else:
        rect(4,4,24,24,ruby)
        for x in (6,12,18,24): rect(x,6,2,21,berry)
        poly([(16,8),(23,16),(16,24),(9,16)],gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["harpbeat."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["musician","medieval","court",name],
        theme=["musician","medieval"], file=f"portable/harpbeat/{name}.png",
        preview=f"portable/harpbeat/{name}.png", version="0.1.0", style="pixel-art",
        source="source/harpbeat.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




drum=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    beat(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'drummer.png').tobytes()
    unique.add(cell.tobytes())
    drum.paste(cell,(32*frame,0))
assert len(unique)==8
drum.save(out/"drum.png")
records["harpbeat.drummer"]["animations"]={"beat":dict(file="portable/harpbeat/drum.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"harpbeat.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Court Musician Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"harpbeat-v0.1.0-contact-sheet.png")

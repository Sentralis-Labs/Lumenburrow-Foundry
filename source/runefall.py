"""Draw sixteen runefall sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/runefall")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["sentinel","kilner","oracle","mason","striker","borer","arch","kiln","press","core","glyph","ingot","shards","tongs","seal","anvil"]):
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
    rock,ash,silver,ember,coal,fire,glow,gem="#574b6b","#867795","#b7a9c5","#f65732","#251c38","#ffa529","#a2ffe6","#299f9a"
    def face(y,c):
        rect(9,y,14,8,ash)
        rect(7,y-1,18,3,silver)
        rect(10,y+3,12,4,coal)
        for x in (12,18): rect(x,y+4,2,2,c)
    def pulsecore(f):
        colors=("#16636b","#218c83","#28b695","#6de6bd","#afffe4","#84f3d7","#47d4bc","#22968c")
        for x in (8,18):
            rect(x,19,6,10,ash)
            rect(x,26,6,3,rock)
        for x in (3,23):
            rect(x,11,6,13,rock)
            rect(x,11,6,5,silver)
            rect(x,18,6,2,gem)
        rect(9,11,14,11,coal)
        face(4,colors[f])
        rect(11,13,10,8,gem)
        rect(13,14,6,6,colors[f])
        rect(15,16,2,2,glow)
    if name=="sentinel": pulsecore(0)
    elif name=="kilner":
        for x in (5,23): rect(x,4,4,19,rock)
        face(6,fire)
        rect(8,14,16,13,ash)
        rect(4,19,24,6,coal)
        for x in range(7,26,4): rect(x,15-x%3,3,6,ember)
    elif name=="oracle":
        rect(10,13,12,14,rock)
        for y in (16,20,24): rect(12,y,8,2,glow)
        for x in range(8,25,4): rect(x,3+abs(x-16)//3,2,7,gem)
        rect(6,8,20,7,ash)
        rect(12,8,8,7,glow)
        rect(15,9,2,5,coal)
    elif name=="mason":
        face(4,fire)
        rect(7,11,18,17,rock)
        for i in range(3):
            rect(5+2*i,20-3*i,22-4*i,3,[soil,wood,ember][i])
    elif name=="striker":
        face(6,ember)
        rect(9,14,14,14,rock)
        rect(5,10,3,18,wood)
        rect(3,4,10,9,ash)
        rect(4,4,2,9,fire)
        rect(12,17,8,6,ember)
    elif name=="borer":
        face(5,glow)
        rect(8,13,16,14,ash)
        for x in (4,21):
            rect(x,11,7,6,rock)
            for i in range(3): rect(x+i,17+3*i,7-2*i,3,gem if i%2 else teal)
    elif name=="arch":
        for x in (4,22):
            rect(x,6,6,22,rock)
            for y in (10,17,24): rect(x+1,y,4,3,fire)
        rect(3,4,26,6,ash)
        rect(14,5,4,4,ember)
    elif name=="kiln":
        rect(11,4,10,9,rock)
        rect(5,10,22,18,ash)
        rect(8,14,16,12,coal)
        for x in (10,14,18): rect(x,18-x%3,4,7,ember)
        rect(14,20,5,5,fire)
    elif name=="press":
        for x in (4,24): rect(x,4,4,24,rock)
        rect(6,4,20,5,ash)
        rect(13,8,6,7,rock)
        rect(9,13,14,5,coal)
        rect(6,23,20,5,ash)
        rect(11,21,10,3,ember)
    elif name=="core":
        poly([(16,3),(27,14),(16,28),(5,14)],gem)
        poly([(16,7),(22,14),(16,23),(10,14)],glow)
        rect(14,12,4,5,coal)
    elif name=="glyph":
        rect(5,5,22,22,rock)
        rect(14,7,4,18,glow)
        rect(8,14,16,4,gem)
        for x in (8,21): rect(x,9,3,6,gem)
    elif name=="ingot":
        poly([(4,21),(9,10),(28,10),(24,22)],ember)
        poly([(8,18),(10,10),(28,10),(25,18)],fire)
        rect(11,11,14,2,cream)
    elif name=="shards":
        for x,y in ((3,11),(20,9),(11,4)):
            poly([(x,y+6),(x+5,y),(x+9,y+7),(x+6,27)],gem)
            rect(x+4,y+4,2,10,glow)
    elif name=="tongs":
        for s in (-1,1):
            line([(16+s*3,5),(16+s*8,11),(16-s*6,27)],rock,3)
        rect(14,17,5,5,fire)
    elif name=="seal":
        for x in (4,21): rect(x,6,7,21,ash)
        rect(9,10,14,11,coal)
        rect(12,13,8,5,ember)
    else:
        rect(4,6,24,7,rock)
        rect(10,13,12,9,ash)
        rect(6,22,20,5,rock)
        rect(11,6,10,4,ember)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["runefall."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["rune","dungeon","golem",name],
        theme=["rune","dungeon"], file=f"portable/runefall/{name}.png",
        preview=f"portable/runefall/{name}.png", version="0.1.0", style="pixel-art",
        source="source/runefall.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




pulse=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    pulsecore(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'sentinel.png').tobytes()
    unique.add(cell.tobytes())
    pulse.paste(cell,(32*frame,0))
assert len(unique)==8
pulse.save(out/"pulse.png")
records["runefall.sentinel"]["animations"]={"pulsecore":dict(file="portable/runefall/pulse.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"runefall.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Rune Golem Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"runefall-v0.1.0-contact-sheet.png")

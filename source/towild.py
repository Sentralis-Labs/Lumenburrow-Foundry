"""Draw sixteen towild sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/towild")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["pilgrim","saddle","pavilion","watch","driver","cook","hammock","rungs","cistern","fodder","chest","pad","bell","larder","awning","stove"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    brown,leather,red,peach,ivory,dark,fern,lime,deep,cool,sea,iron="#5c3333","#aa6036","#bf4339","#ef8051","#ffebae","#224638","#638648","#b4c64b","#145961","#2e958c","#80d6a2","#42324a"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def dot(x,y,r,c):oval(x-r,y-r,r*2+1,r*2+1,c)
    def timber(x,y):rect(x,y,3,28-y,brown);rect(x,y,1,27-y,leather)
    def head(x,y):
        oval(x-4,y-4,9,10,peach)
        rect(x-5,y-6,10,5,deep);rect(x-6,y-3,12,2,gold)
        rect(x-3,y,2,2,iron);rect(x+1,y,2,2,iron)
    if name=="pilgrim":
        for x in (10,23):rect(x,21,4,7,dark)
        oval(8,10,21,15,brown)
        for x in [10,16,22]:oval(x,14,6,8,leather)
        rect(10,11,17,3,red)
        oval(3,15,9,8,fern);rect(5,17,2,2,iron)
        rect(13,7,9,4,deep);rect(12,5,11,3,gold)
    elif name=="saddle":
        for x in (6,22):timber(x,16)
        rect(3,10,26,9,brown)
        for i in range(6):
            rect(4+i*4,10,3,6,leather)
        for x in (9,20):
            rect(x,10,3,15,red);rect(x-1,22,5,4,gold)
    elif name=="pavilion":
        rect(5,14,22,14,cool)
        rect(11,16,10,12,iron)
        poly([(3,14),(16,4),(28,14)],red)
        for j in range(6):rect(4+j*4,14,4,3,gold if j%2 else peach)
        rect(15,3,3,5,gold)
    elif name=="watch":
        for x in (6,23):timber(x,11)
        rect(5,22,22,3,brown)
        rect(3,10,26,4,deep)
        for j in range(4):rect(4+j*6,10,3,4,sea)
        rect(11,3,2,8,leather)
        rect(13,3,10,5,red);rect(15,3,2,5,gold)
    elif name=="driver":
        for x in (10,17):rect(x,22,5,6,brown)
        rect(9,13,13,11,cool);rect(9,19,13,3,red)
        head(15,9)
        timber(24,10);dot(25,8,3,leather)
        line([(18,16),(22,19),(25,16)],peach,3)
    elif name=="cook":
        rect(9,21,14,7,iron);rect(7,13,17,12,red)
        head(16,10)
        rect(11,15,10,10,ivory)
        rect(6,18,19,5,deep);rect(8,17,15,2,gold)
        line([(17,18),(25,11)],leather)
        dot(26,10,2,brown)
    elif name=="hammock":
        for x in [4,25]:timber(x,8)
        poly([(5,10),(15,16),(26,10),(21,21),(12,23),(7,20)],red)
        line([(6,11),(12,18),(19,18),(25,12)],gold)
    elif name=="rungs":
        for x in (8,21):rect(x,5,2,23,leather)
        for j in range(5):rect(7,8+j*4,18,2,brown)
        for x in (9,22):dot(x,5,2,deep)
    elif name=="cistern":
        oval(7,15,19,13,deep)
        rect(12,11,8,6,cool)
        poly([(4,6),(27,6),(18,16),(13,16)],leather)
        oval(4,4,24,6,gold);oval(7,5,18,4,cool)
        rect(10,20,13,2,sea)
    elif name=="fodder":
        for j in range(5):
            line([(15,20),(5+j*5,10-j%3*3)],fern,3)
            oval(3+j*5,5+j%2,6,9,lime)
        poly([(4,15),(27,15),(23,27),(9,27)],brown)
        for y in (16,20,24):rect(8,y,16,2,leather)
    elif name=="chest":
        rect(4,12,24,16,brown)
        for j in range(3):rect(6,14+j*5,20,3,leather)
        for x in (8,21):rect(x,12,3,16,deep)
        rect(13,17,6,6,gold);rect(15,19,2,3,brown)
    elif name=="pad":
        rect(4,19,24,9,deep)
        rect(5,14,22,7,red)
        rect(4,11,24,5,peach)
        for i in range(3):
            line([(5+7*i,18),(8+7*i,14),(11+7*i,18)],gold)
        rect(8,23,16,2,sea)
    elif name=="bell":
        timber(8,6)
        rect(6,6,19,3,brown)
        rect(18,8,2,6,iron)
        dot(19,23,3,red)
        poly([(16,12),(22,12),(26,22),(12,22)],leather)
        rect(14,19,10,2,gold)
    elif name=="larder":
        for x in [6,23]:rect(x,5,2,23,brown)
        for j in range(3):
            y=9+j*8
            for x in [9,17]:
                rect(x,y-4,6,5,cool if x==9 else red);rect(x+1,y-6,4,2,gold)
            rect(5,y,22,3,leather)
    elif name=="awning":
        for x in [4,25]:timber(x,9)
        poly([(3,10),(11,6),(27,9),(27,14),(18,19),(10,17),(4,13)],cool)
        line([(4,12),(12,16),(18,17),(26,13)],deep)
        rect(12,6,4,10,sea)
    else:
        oval(5,23,22,5,brown)
        rect(8,20,16,5,iron)
        rect(10,17,11,5,red)
        oval(6,9,20,10,deep);rect(5,10,22,3,cool)
        rect(10,7,12,3,leather);rect(14,5,4,3,brown)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["towild."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["traveler","caravan","saddle",name],
        theme=["fantasy","travel"], file=f"portable/towild/{name}.png",
        preview=f"portable/towild/{name}.png", version="0.1.0", style="pixel-art",
        source="source/towild.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"towild.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Towild   /   Tortoise caravan     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"towild-v0.1.0-contact-sheet.png")

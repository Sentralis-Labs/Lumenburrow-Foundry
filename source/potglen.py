"""Draw sixteen potglen sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/potglen")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["tomato","trailer","bamboo","aloe","geranium","lemon","runner","strawberry","pepper","sunflower","cactus","basil","lotus","cucumber","rose","vertical"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,dark,slate,tin,glass,lagoon,ivory,red,pink,sun,orange,clay,umber,moss,leaf,lime,plum="#383043","#23484a","#456883","#8cb4bd","#65d1bb","#1d8b7a","#ffde99","#d32f43","#ff8172","#ffbd37","#ee7a2b","#b35433","#783739","#407142","#7ca833","#bddd4e","#904487"
    def stroke(p,c,w=2):
        draw.line(p,c,width=w)
    def pot(x,y,w,h,c,r):
        poly([(x,y),(x+w,y),(x+w-2,y+h-1),(x+2,y+h-1)],c)
        rect(x-1,y,w+3,3,r)
        rect(x+2,y+3,2,h-4,ivory)
    def flower(x,y,c):
        for a,b in [(1,0),(0,-1),(-1,0),(0,1)]:oval(x+2*a-1,y+2*b-1,3,3,c)
        rect(x-1,y-1,3,3,sun)
    def sprig(x,y,c):
        poly([(x,y),(x-6,y-2),(x-7,y-6),(x-2,y-5)],c)
        poly([(x,y),(x+7,y-4),(x+5,y+1),(x,y+2)],leaf)
    if name=="tomato":
        rect(15,4,2,18,umber)
        for j in range(3):
            y=8+4*j
            sprig(16,y,moss)
        for j in range(3):
            y=6+4*j
            x=8 if j%2 else 18
            oval(x,y,6,6,red);rect(x+1,y+1,2,2,pink)
        pot(7,19,18,9,clay,orange)
    elif name=="trailer":
        for x in (7,23):stroke([(15,3),(x,13)],tin)
        pot(7,12,16,7,lagoon,glass)
        for j in range(4):
            x=8+j*5
            for k in range(2+j%3):
                oval(x-2+k%2,10+4*k,6,6,leaf if k%2 else moss)
        flower(14,18,pink);rect(18,22,2,6,moss)
    elif name=="bamboo":
        for j in range(3):
            x=10+j*5
            y=4+(j-1)**2*5
            rect(x,y,3,21-y,leaf)
            for i in range(y+2,20,5):rect(x-1,i,5,1,lime)
            stroke([(x,y+5),(x-4,y)],moss)
        pot(6,18,20,10,slate,tin)
    elif name=="aloe":
        for x,y in [(4,11),(10,6),(16,3),(22,8),(28,12)]:
            poly([(14,23),(x,y),(18,22)],lagoon)
            stroke([(16,21),(x,y)],glass,1)
        pot(9,19,14,9,umber,clay)
        rect(12,24,9,2,sun)
    elif name=="geranium":
        for x in [7,16,25]:
            oval(x-4,13,8,11,moss)
            flower(x,13 if x!=16 else 9,red)
        rect(3,19,26,9,slate);rect(3,19,26,3,tin)
        for x in [6,22]:rect(x,17,3,10,ink)
    elif name=="lemon":
        rect(14,9,4,15,umber)
        for x,y in [(6,8),(11,3),(15,8)]:oval(x,y,12,11,moss)
        for x,y in [(9,12),(15,6),(20,12)]:oval(x,y,5,6,sun)
        pot(10,21,12,7,glass,lagoon)
    elif name=="runner":
        for x in [8,22]:rect(x,5,2,21,clay)
        for y in [6,12,18]:rect(6,y,20,2,umber)
        stroke([(14,23),(19,17),(12,13),(19,5)],moss,3)
        for x,y in [(11,11),(18,6),(15,17)]:flower(x,y,plum)
        pot(5,21,22,7,tin,slate)
    elif name=="strawberry":
        for j in range(2):
            x=5+4*j
            pot(x,21-j*9,22-j*8,7,clay,orange)
            sprig(16,12-j*4,moss)
            for t in [x+2,24-j*6]:
                poly([(t-2,18-j*9),(t+3,18-j*9),(t,25-j*9)],red)
                rect(t,19-j*9,1,2,sun)
    elif name=="pepper":
        stroke([(16,21),(12,10),(18,4)],moss)
        for y in [9,16]:sprig(15,y,moss)
        for x,y in [(8,9),(17,11),(21,6)]:
            stroke([(x,y),(x,y+4),(x+3,y+7)],red,3)
            rect(x-1,y,3,2,leaf)
        pot(7,19,18,9,slate,glass)
    elif name=="sunflower":
        rect(14,9,3,14,moss);sprig(15,17,leaf)
        for x,y in [(8,5),(15,3),(18,8),(10,11)]:oval(x,y,7,7,sun)
        oval(12,6,8,8,umber);rect(14,8,3,3,orange)
        pot(10,21,12,7,clay,umber)
    elif name=="cactus":
        oval(12,3,8,19,lagoon)
        stroke([(6,9),(6,16),(23,16),(23,8)],lagoon,5)
        rect(14,7,2,12,glass);flower(23,7,pink)
        pot(8,19,16,9,orange,red)
    elif name=="basil":
        for j in range(3):
            x=4+8*j
            rect(x+3,11,2,10,leaf)
            rect(x,18,7,10,tin);rect(x,18,7,3,slate)
            rect(x+2,22,3,3,lagoon)
            for i in range(2):
                oval(x-1+i*3,10-j*2+3*i,6,7,moss if i else leaf)
        rect(3,26,26,2,ink)
    elif name=="lotus":
        oval(4,17,24,11,slate);oval(3,14,26,9,glass)
        oval(6,15,10,6,leaf)
        for x in [10,16,22]:
            poly([(14,18),(x,6+abs(x-16)//2),(20,18)],pink)
        oval(13,14,8,5,sun)
    elif name=="cucumber":
        stroke([(6,24),(15,4),(25,24)],umber)
        stroke([(9,22),(18,16),(12,10),(17,6)],leaf)
        for x,y in [(7,15),(15,7),(19,14)]:
            oval(x,y,5,10,lagoon);rect(x+1,y+2,1,6,lime)
        pot(4,22,23,6,clay,orange)
    elif name=="rose":
        rect(15,8,2,17,moss)
        for y in [10,16]:sprig(16,y,leaf)
        for x,y in [(8,11),(20,8),(14,4)]:
            oval(x-2,y,8,8,red);oval(x,y+1,5,4,pink);rect(x+2,y+2,2,2,plum)
        oval(8,19,16,9,plum);rect(10,19,12,3,pink)
    else:
        rect(6,9,20,2,slate);rect(9,4,2,23,ink);rect(21,4,2,23,ink)
        for x,y,c in [(7,12,tin),(17,12,clay),(11,22,lagoon)]:
            oval(x,y-5,9,6,leaf);flower(x+4,y-3,red)
            pot(x,y,9,6,c,orange)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["potglen."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["container","plant","balcony",name],
        theme=["urban","garden"], file=f"portable/potglen/{name}.png",
        preview=f"portable/potglen/{name}.png", version="0.1.0", style="pixel-art",
        source="source/potglen.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"potglen.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Potglen   /   Balcony garden     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"potglen-v0.1.0-contact-sheet.png")

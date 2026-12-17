"""Draw sixteen loomvale sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/loomvale")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["mulberry","cane","leaves","picker","grubs","tray","cocoons","swift","skeins","scale","cart","bolts","weaver","vat","screen","shuttle"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    berry,rose,pink,bark,clay,tan,leaf,bud,pine="#6b2440","#96284d","#cf5864","#563039","#c87842","#dfaf66","#608c38","#9bb64a","#376140"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def fruit(x,y):
        oval(x,y,5,7,berry)
        rect(x+1,y+1,2,3,pink)
    def branch(x,y):
        oval(x-6,y-2,13,9,pine)
        oval(x-5,y-5,11,9,leaf)
        rect(x-3,y-3,4,2,bud)
    def frame():
        for x in [5,24]:rect(x,6,3,22,bark)
        rect(3,6,26,3,clay)
    def basket():
        poly([(4,17),(27,17),(24,27),(7,27)],clay)
        rect(4,17,24,3,tan)
        for x in range(8,25,4):rect(x,20,2,6,wood)
    if name=="mulberry":
        line([(15,27),(16,14),(10,10)],bark,4)
        line([(16,19),(22,12)],wood,3)
        for x,y in [(9,13),(21,12),(16,8)]:branch(x,y)
        for x,y in [(6,14),(19,12),(12,8)]:fruit(x,y)
    elif name=="cane":
        line([(8,27),(10,16),(18,11),(22,4)],bark)
        poly([(11,16),(4,12),(4,6),(10,9)],pine)
        poly([(17,12),(23,8),(28,11),(23,14)],bud)
        fruit(11,13)
        fruit(19,14)
    elif name=="leaves":
        for j in range(5):
            x=7+4*j
            poly([(x-4,9-j),(x+3,13-j),(x+1,20),(x-3,16)],leaf if j%2 else bud)
        basket()
    elif name=="picker":
        for x in (10,17):rect(x,22,4,6,bark)
        oval(10,6,11,10,clay)
        rect(17,10,2,2,ink)
        rect(10,5,10,4,tan)
        rect(6,8,19,2,wood)
        rect(10,15,11,9,pine)
        line([(12,16),(6,16),(6,12)],bud,3)
        line([(18,17),(23,19),(26,12)],leaf,3)
    elif name=="grubs":
        poly([(3,26),(9,11),(18,9),(28,13),(21,25)],leaf)
        line([(4,27),(24,14)],pine)
        for j,y in enumerate((17,16,13,12,9)):
            oval(6+3*j,y-1,8,9,wood)
            oval(7+3*j,y,6,7,light)
        rect(22,11,2,2,bark)
    elif name=="tray":
        for y in (10,16,22):
            rect(4,y,24,5,wood)
            for x in (6,12,18):
                oval(x,y-4,7,6,bark)
                oval(x+1,y-3,5,4,light)
        for x in [4,26]:rect(x,6,2,22,tan)
    elif name=="cocoons":
        for x,y in [(8,12),(15,8),(19,13),(12,14)]:
            oval(x-1,y-2,9,11,bark)
            oval(x,y,7,8,tan)
            oval(x+1,y,4,5,light)
        basket()
    elif name=="swift":
        rect(6,25,20,3,wood)
        rect(14,13,4,13,bark)
        oval(6,3,20,20,tan)
        oval(9,6,14,14,berry)
        for p in [[(8,8),(23,17)],[(8,18),(23,8)],[(16,4),(16,21)]]:line(p,clay)
        rect(14,11,4,4,light)
    elif name=="skeins":
        frame()
        for x,h,c in [(7,15,pink),(13,19,light),(19,16,bud)]:
            oval(x,6,6,h,c)
            oval(x+2,8,2,h-4,(0,0,0,0))
            rect(x,12,6,3,rose)
    elif name=="scale":
        rect(8,25,16,3,bark)
        rect(15,5,3,21,tan)
        line([(7,10),(24,6)],wood,3)
        for x,y in [(7,10),(24,6)]:
            line([(x-4,y+10),(x,y),(x+4,y+10)],clay,1)
            oval(x-5,y+9,11,4,gold)
    elif name=="cart":
        for x in (9,23):
            oval(x-4,19,9,9,bark)
            oval(x-2,21,5,5,tan)
        rect(4,13,24,9,wood)
        for x,c in [(6,bud),(13,rose),(20,light)]:
            rect(x,7,6,9,c)
            rect(x-1,6,8,2,tan)
        rect(4,16,24,3,bark)
    elif name=="bolts":
        for x,y,c in [(4,22,berry),(9,17,bud),(6,12,pink),(8,7,light)]:
            rect(x,y,19,5,c)
            rect(x+2,y+2,14,2,bark)
        rect(18,7,6,16,light)
        rect(18,20,6,2,rose)
    elif name=="weaver":
        rect(12,23,4,5,bark)
        rect(18,23,4,5,bark)
        poly([(13,13),(20,13),(24,24),(9,24)],rose)
        oval(10,5,13,11,clay)
        oval(14,3,11,8,bark)
        rect(13,10,2,2,ink)
        rect(10,7,12,2,pink)
        rect(7,17,12,3,tan)
        oval(4,12,7,11,light)
        rect(4,17,7,2,bud)
    elif name=="vat":
        rect(6,13,20,13,wood)
        oval(6,21,20,7,bark)
        oval(5,9,22,9,tan)
        oval(7,11,18,5,berry)
        line([(18,14),(25,4)],clay,3)
        rect(9,14,6,11,pink)
        rect(16,18,11,2,tan)
    elif name=="screen":
        frame()
        rect(8,9,15,15,rose)
        for x in [9,14,19]:rect(x,10,3,14,pink)
        rect(8,20,15,2,tan)
    else:
        line([(5,24),(24,6)],bark,6)
        line([(5,24),(24,6)],tan,3)
        oval(10,11,11,11,berry)
        line([(10,17),(15,20),(23,21),(28,26)],pink)
        line([(12,13),(18,18)],light)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["loomvale."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["silk","craft","orchard",name],
        theme=["rural","medieval"], file=f"portable/loomvale/{name}.png",
        preview=f"portable/loomvale/{name}.png", version="0.1.0", style="pixel-art",
        source="source/loomvale.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"loomvale.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Loomvale   /   Silk village     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"loomvale-v0.1.0-contact-sheet.png")

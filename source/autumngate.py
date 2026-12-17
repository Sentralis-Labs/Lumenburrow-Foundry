"""Draw sixteen autumngate sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/autumngate")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["avenue","standard","wind","drift","leaf","basin","grate","seat","commuter","rider","gauge","curb","umbrella","puddle","sweep","sign"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    coal,shadow,bark,amber,sun,lightgold,iron,steel,stone,water,reed="#292635","#503637","#785041","#d17e22","#f7c531","#f9e068","#364252","#506373","#a4b1ae","#366966","#779544"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def tuft(x,y,c):
        poly([(x-5,y),(x-4,y-3),(x,y-5),(x+5,y-3),(x+6,y+2),(x,y+5),(x-5,y+3)],c)
        rect(x-1,y-3,4,2,lightgold)
    def fan(x,y,c):
        poly([(x,y+4),(x-5,y),(x-3,y-3),(x+2,y-4),(x+5,y-2)],c)
        line([(x,y+3),(x-2,y+6)],bark,1)
    if name=="avenue":
        rect(14,12,5,16,bark)
        for x in [7,24]:line([(16,19),(x,11)],bark,3)
        for x,y,c in [(9,12,amber),(23,13,sun),(16,14,sun),(15,7,amber)]:tuft(x,y,c)
    elif name=="standard":
        rect(15,8,2,20,bark)
        for i in range(3):tuft(14+4*(i%2),17-5*i,amber if i%2 else sun)
        rect(9,17,2,11,stone)
        rect(9,19,9,2,iron)
    elif name=="wind":
        line([(10,27),(8,20),(16,14),(24,13)],bark,4)
        for x,y,c in [(8,12,amber),(16,11,sun),(23,9,amber)]:tuft(x,y,c)
    elif name=="drift":
        oval(4,22,24,6,shadow)
        for j in range(4):fan(9+j*5,21-j%2*4,amber if j%2 else sun)
    elif name=="leaf":
        poly([(16,20),(4,14),(4,9),(11,5),(15,6),(16,11),(18,5),(23,5),(28,11),(27,14)],amber)
        for x in [7,12,20,24]:line([(16,19),(x,9)],sun,2)
        line([(16,19),(13,27)],bark)
    elif name=="basin":
        oval(3,14,26,14,steel)
        oval(5,14,22,11,water)
        for x in [10,19]:
            for j in [-1,0,1]:line([(x,19),(x+5*j,6+j*3)],amber if j==1 else reed,2)
        for x in (8,16,21):oval(x,20,5,4,stone)
    elif name=="grate":
        rect(4,10,24,18,iron)
        for x in range(6,27,3):rect(x,12,2,14,stone)
        rect(5,16,22,2,steel)
        rect(5,21,22,2,steel)
    elif name=="seat":
        rect(5,19,22,9,steel)
        rect(4,14,24,6,bark)
        rect(4,14,24,3,amber)
        for x in (8,22):rect(x,11,2,8,iron)
    elif name=="commuter":
        for x in [13,19]:rect(x,21,3,7,steel)
        poly([(14,11),(20,11),(24,23),(10,23)],amber)
        oval(12,4,10,10,wood)
        rect(17,8,2,2,coal)
        rect(11,4,11,4,iron)
        rect(12,11,10,3,lightgold)
        line([(15,15),(10,19),(7,16)],bark,3)
        rect(5,16,7,10,water)
    elif name=="rider":
        for x in (8,23):
            oval(x-5,17,11,11,steel)
            oval(x-3,19,7,7,(0,0,0,0))
        line([(8,22),(12,14),(20,16),(23,22)],amber)
        line([(11,14),(17,18),(16,23)],stone,3)
        line([(11,14),(16,9),(22,15)],water,3)
        oval(15,4,7,7,bark)
        rect(13,3,11,4,sun)
    elif name=="gauge":
        rect(13,8,6,20,iron)
        rect(12,10,8,14,stone)
        for i in range(5):rect(12,11+3*i,3+i%2*2,1,coal)
        poly([(8,5),(24,5),(19,10),(13,10)],water)
        rect(7,4,18,3,amber)
    elif name=="curb":
        rect(3,20,26,8,steel)
        for x in [3,20]:rect(x,13,9,11,stone)
        rect(12,20,8,5,water)
        for x in [13,16,19]:rect(x,19,1,7,iron)
        for x in (5,22):rect(x,16,4,2,sun)
    elif name=="umbrella":
        line([(16,6),(16,26),(12,26),(11,23)],steel,2)
        oval(4,5,24,18,water)
        oval(11,5,10,17,reed)
        rect(3,16,26,7,(0,0,0,0))
        rect(15,15,2,9,steel)
        rect(15,3,2,3,iron)
    elif name=="puddle":
        oval(3,17,25,11,water)
        oval(10,13,18,12,water)
        for x,y in [(5,21),(17,17),(11,25)]:rect(x,y,7,1,stone)
        fan(12,17,sun)
    elif name=="sweep":
        line([(22,4),(12,21)],bark,3)
        line([(6,14),(18,21)],amber,3)
        for j in range(5):
            x=6+3*j
            line([(x,15+j),(x-4,21+j)],steel)
        fan(22,20,sun)
    else:
        rect(13,4,4,24,steel)
        rect(6,5,21,11,water)
        rect(9,7,15,7,reed)
        line([(12,11),(20,11)],light)
        line([(18,8),(21,11),(18,13)],light)
        rect(10,25,10,3,stone)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["autumngate."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["ginkgo","city","garden",name],
        theme=["urban","autumn"], file=f"portable/autumngate/{name}.png",
        preview=f"portable/autumngate/{name}.png", version="0.1.0", style="pixel-art",
        source="source/autumngate.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"autumngate.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Autumngate   /   Ginkgo streets     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"autumngate-v0.1.0-contact-sheet.png")

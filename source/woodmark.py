"""Draw sixteen woodmark sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/woodmark")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["fork","hollow","raptor","ford","camp","beacon","ravine","oak","moon","mushroom","honey","cave","orchard","shelter","pass","pennant"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    bark,moss,bough,fern,sage,ivory,flame,sun,gold,water,sky,stone,grey,red,night="#522c35","#4f632e","#275246","#87ba40","#beecca","#ffd997","#e95928","#ffc42b","#be7033","#1a7b98","#62e8ef","#788088","#9fa79f","#b43d39","#232339"
    def stroke(p,c,w=2):
        draw.line(p,c,width=w)
    def post(x,y,h):
        rect(x,y,5,h,bark);rect(x+1,y+1,2,h-1,gold)
        rect(x,y+3,5,2,ivory)
    def tuft(x,y):
        poly([(x-4,y-3),(x,y-1),(x+2,y-6),(x+2,y-2),(x+6,y-4),(x+3,y+1),(x-2,y+1)],fern)
        rect(x,y,3,1,moss)
    def slab(x,y,w,h):
        poly([(x,y+h-1),(x+1,y+2),(x+w//2,y),(x+w-2,y+2),(x+w-1,y+h-1)],stone)
        stroke([(x+1,y+h-2),(x+2,y+2),(x+w//2,y+1)],grey)
    if name=="fork":
        post(14,5,23)
        for j in [0,1]:
            y=7+8*j
            poly([(5,y),(22,y),(27,y+3),(22,y+6),(5,y+6)] if j else [(26,y),(9,y),(4,y+3),(9,y+6),(26,y+6)],moss)
            stroke([(10,y+3),(21,y+3)],ivory)
            x=10+11*j
            stroke([(x+2-4*j,y+1),(x,y+3),(x+2-4*j,y+5)],ivory)
        tuft(9,26)
    elif name=="hollow":
        slab(6,4,20,24)
        stroke([(14,24),(18,10),(15,7),(13,9)],bough)
        for j in range(3):
            y=21-4*j
            stroke([(11,y-3),(15,y),(21,y-4)],fern)
        tuft(22,26)
    elif name=="raptor":
        post(13,11,17)
        poly([(3,4),(12,9),(16,8),(20,9),(28,4),(25,13),(19,14),(16,20),(13,14),(6,13)],red)
        stroke([(5,7),(10,11),(15,12),(21,11),(26,7)],sun)
        oval(12,6,8,7,ivory);rect(15,8,2,2,night)
        poly([(17,10),(23,11),(17,13)],flame)
    elif name=="ford":
        for x in [7,20]:post(x,9,19)
        rect(5,11,22,10,water)
        for y in [12,16]:
            stroke([(6,y),(11,y+2),(16,y),(21,y+2),(25,y)],sky)
        tuft(12,26);oval(17,23,10,5,stone)
    elif name=="camp":
        post(14,4,24)
        poly([(3,20),(16,3),(28,20)],bough)
        poly([(8,18),(16,8),(24,18)],ivory)
        poly([(13,18),(16,12),(19,18)],bark)
        rect(5,20,22,2,fern)
    elif name=="beacon":
        slab(10,16,12,12);rect(6,15,20,4,bark);rect(7,16,18,1,gold)
        poly([(10,15),(8,7),(13,11),(16,3),(20,9),(23,6),(21,15)],flame)
        poly([(12,15),(16,8),(19,15)],sun)
        rect(13,21,6,3,red)
    elif name=="ravine":
        slab(4,11,10,17);slab(19,6,9,22)
        stroke([(6,8),(11,13),(18,13),(25,6)],gold)
        rect(7,16,4,6,bough);rect(21,12,4,4,bough)
        tuft(17,26)
    elif name=="oak":
        post(11,11,17)
        stroke([(14,19),(23,10)],gold,4)
        for x,y in [(4,9),(11,5),(18,9)]:oval(x,y,10,10,moss)
        oval(11,7,10,9,fern);oval(13,10,6,7,ivory);rect(12,9,8,3,bark)
        tuft(10,26)
    elif name=="moon":
        slab(8,7,15,21)
        oval(9,10,13,13,night);oval(11,11,9,10,sky);oval(14,10,7,9,night)
        poly([(6,9),(15,3),(25,9),(25,11),(6,11)],water)
        rect(15,5,2,3,sage)
    elif name=="mushroom":
        slab(12,11,9,17)
        oval(5,5,23,13,red);rect(5,14,22,4,ivory)
        for x,y in [(10,10),(16,7),(21,10)]:rect(x,y,3,3,ivory)
        rect(15,19,3,6,bark);tuft(9,26)
    elif name=="honey":
        post(13,4,24);rect(5,5,22,4,gold)
        for x in [7,22]:rect(x,8,2,6,gold)
        poly([(5,17),(11,11),(20,11),(26,17),(20,23),(11,23)],sun)
        oval(10,14,11,6,night);rect(14,14,2,6,ivory);rect(18,14,1,6,ivory);oval(12,10,5,5,ivory)
    elif name=="cave":
        slab(3,10,25,18);oval(8,14,16,14,night);rect(9,23,14,5,night)
        poly([(7,13),(11,6),(14,13)],sky)
        poly([(16,12),(20,3),(23,12)],water)
        stroke([(12,19),(16,23),(20,19)],ivory)
    elif name=="orchard":
        post(15,6,22)
        poly([(5,8),(23,10),(25,22),(5,21)],bark)
        oval(10,12,11,9,red);rect(15,10,2,4,gold);oval(16,9,6,4,fern)
        rect(12,14,2,2,ivory);tuft(20,26)
    elif name=="shelter":
        for x in [7,20]:post(x,9,19)
        poly([(3,13),(15,4),(28,13),(26,16),(15,10),(4,16)],red)
        rect(7,19,18,4,ivory);rect(8,20,16,2,gold)
        oval(13,11,6,6,sun)
    elif name=="pass":
        slab(5,17,22,11);slab(10,9,13,10);slab(13,4,8,7)
        rect(9,18,15,3,flame)
        stroke([(12,16),(16,12),(20,16)],ivory)
        tuft(6,26)
    else:
        post(13,3,25)
        poly([(17,5),(27,6),(24,12),(27,17),(17,16)],water)
        stroke([(19,9),(22,11),(19,13)],sky)
        rect(8,6,6,3,ivory);rect(9,9,4,11,red)
        oval(11,2,9,5,sun);tuft(19,26)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["woodmark."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["trail","marker","path",name],
        theme=["woodland","fantasy"], file=f"portable/woodmark/{name}.png",
        preview=f"portable/woodmark/{name}.png", version="0.1.0", style="pixel-art",
        source="source/woodmark.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"woodmark.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Woodmark   /   Woodland markers     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"woodmark-v0.1.0-contact-sheet.png")

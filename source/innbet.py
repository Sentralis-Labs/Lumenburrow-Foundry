"""Draw sixteen innbet glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/innbet")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["dice","handbell","tally","draughts","trencher","jug","cider","darts","goblet","cards","candle","pie","shaker","pipe","fiddle","key"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    plum,berry,claret,rose,umber,clay,loaf,cream,pine,sage,pewter,silver="#372439","#7f2c46","#bb3b45","#f98560","#633447","#ad593c","#ed9946","#fff0bb","#255564","#53b29a","#6b617b","#a9c3bb"
    def ln(p,c,w=2):
        draw.line(p,c,width=w)
    def d(x,y,r,c):
        oval(x-r,y-r,r*2+1,r*2+1,c)
    if name=="dice":
        poly([(4,7),(20,7),(17,25),(7,25)],clay)
        oval(4,4,17,7,loaf);oval(6,6,13,4,umber)
        rect(6,15,13,3,loaf)
        rect(17,17,12,11,berry);rect(17,15,11,11,cream)
        for x,y in [(19,17),(24,17),(19,22),(24,22),(22,20)]:
            rect(x,y,2,2,claret)
    elif name=="handbell":
        rect(14,4,4,12,clay);d(16,5,3,loaf);rect(15,6,2,7,cream)
        d(16,24,3,rose)
        poly([(4,22),(9,17),(11,10),(20,10),(23,17),(28,22),(28,24),(4,24)],loaf)
        rect(5,21,22,2,clay);ln([(10,19),(13,12)],cream,3)
    elif name=="tally":
        poly([(4,23),(21,4),(27,6),(28,11),(11,28),(6,28)],clay)
        poly([(4,22),(21,4),(26,6),(9,26),(4,26)],loaf)
        for j in (0,1,2,4):
            x=10+3*j
            ln([(x-2,29-x),(x+2,34-x)],umber)
    elif name=="draughts":
        rect(4,4,24,24,clay)
        for i in range(4):
            for j in range(4):
                x,y=6+i*5,6+j*5
                rect(x,y,5,5,cream if (i+j)%2 else plum)
                if (i,j) in [(0,0),(2,0),(1,1),(2,2),(1,3)]:
                    d(x+2,y+2,2,claret if j<2 else sage)
    elif name=="trencher":
        oval(3,9,26,17,clay);oval(3,6,26,17,loaf)
        oval(5,8,22,13,cream);oval(7,10,18,9,clay)
        for x,y in [(10,13),(17,15),(20,12)]:
            rect(x,y,3,3,rose)
        rect(12,11,4,2,sage);rect(15,17,4,2,sage)
    elif name=="jug":
        oval(15,8,14,17,pine);oval(17,11,9,11,cream)
        oval(4,10,19,18,pine);rect(8,5,11,12,pine)
        rect(6,5,15,4,sage);rect(7,16,14,3,sage)
        rect(10,25,9,3,pine);rect(9,12,3,3,cream)
    elif name=="cider":
        oval(16,13,13,13,berry);oval(19,16,7,7,cream)
        rect(4,12,17,16,claret);oval(4,9,17,7,rose)
        oval(6,10,13,4,umber);ln([(18,12),(23,5)],clay,3)
        d(7,12,4,loaf);rect(7,10,1,6,cream);rect(4,12,7,1,cream)
        ln([(11,8),(13,5),(11,3)],pewter)
    elif name=="darts":
        d(14,17,11,berry);d(14,17,9,cream);d(14,17,6,pine);d(14,17,3,claret)
        ln([(14,17),(25,6)],plum,3)
        poly([(20,10),(21,4),(25,3),(25,7),(29,7),(28,11),(22,12)],claret)
    elif name=="goblet":
        poly([(6,5),(26,5),(23,15),(17,19),(17,24),(24,26),(24,28),(8,28),(8,26),(14,24),(14,19),(9,15)],pewter)
        oval(6,3,21,6,silver);oval(8,4,16,4,claret)
        ln([(10,10),(12,15),(14,15)],cream);rect(14,18,4,3,loaf);rect(15,21,2,5,silver)
    elif name=="cards":
        poly([(3,9),(14,4),(22,22),(10,27)],claret)
        rect(13,6,14,21,cream);rect(15,8,10,17,berry)
        poly([(20,10),(24,16),(20,22),(16,16)],rose)
        rect(6,10,3,4,cream)
    elif name=="candle":
        oval(3,19,25,10,pewter);oval(5,19,20,6,silver)
        rect(10,12,9,11,loaf);rect(11,12,6,8,cream)
        rect(13,8,2,5,umber)
        poly([(11,9),(16,3),(18,8),(15,11)],rose)
        ln([(22,22),(23,15),(28,16),(27,22),(23,24)],pewter,3)
    elif name=="pie":
        oval(3,12,26,16,umber);oval(3,9,26,15,loaf);oval(6,10,20,11,clay)
        for x in (9,14,19):
            ln([(x,18),(x+3,12)],cream)
        rect(7,21,17,2,rose)
    elif name=="shaker":
        poly([(11,10),(21,10),(25,25),(22,28),(9,28),(6,25)],pine)
        poly([(13,13),(19,13),(22,25),(9,25)],silver)
        oval(10,4,12,10,pewter);rect(10,8,12,5,silver)
        for x in (12,16,19):
            rect(x,7,2,2,plum)
    elif name=="pipe":
        oval(3,12,12,15,clay);oval(3,11,12,5,loaf);oval(4,12,10,3,plum)
        ln([(10,23),(19,21),(26,10)],clay,5);ln([(24,14),(28,7)],pine,3)
        ln([(7,9),(10,6),(7,3)],pewter)
    elif name=="fiddle":
        d(10,21,7,berry);d(15,15,5,clay)
        ln([(11,20),(25,5)],umber,4)
        d(10,21,5,loaf);d(15,15,3,loaf)
        ln([(9,24),(26,5)],cream,1);ln([(20,7),(24,11)],clay,3)
        rect(8,19,5,2,plum)
    elif name=="key":
        d(10,10,7,clay);d(10,10,5,loaf);d(10,10,3,umber)
        ln([(13,13),(26,26)],clay,5)
        ln([(13,12),(27,25)],loaf,2)
        ln([(21,19),(16,24)],clay,3);ln([(24,22),(20,27)],clay,3)
        rect(6,7,2,3,cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["innbet."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["inn","tavern","inventory",name],
        theme=["village","medieval"], file=f"portable/innbet/{name}.png",
        preview=f"portable/innbet/{name}.png", version="0.1.0", style="pixel-art",
        source="source/innbet.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"innbet.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Innbet   /   Tavern night     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"innbet-v0.1.0-contact-sheet.png")

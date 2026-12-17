"""Draw sixteen shellstride sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/shellstride")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["rider","pack","scout","guard","sleeper","trail","shelter","steps","rack","trough","manger","stand","supplies","keeper","saddle","leaf"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    dark,teal,kelp,lime,amber,cream,chest,cedar,berry,plum,peach="#2c2138","#20545d","#388576","#91b65d","#f6aa43","#ffe491","#853c32","#b66239","#a94d67","#723961","#f59b74"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def foot(c):
        poly([(4,14),(9,15),(14,22),(28,25),(24,28),(10,27)],c)
        oval(4,12,8,8,c)
        for x in (4,10):
            line([(7,15),(x,8)],c)
            oval(x-2,6,5,5,amber)
            rect(x-1,7,2,2,dark)
    def spiral(x,y,c):
        oval(x-8,y-8,17,17,c)
        line([(x+5,y+4),(x+6,y-2),(x+2,y-6),(x-4,y-5),(x-6,y),(x-3,y+4),(x+1,y+4),(x+3,y),(x,y-2),(x-2,y)],cream)
    if name=="rider":
        foot(kelp)
        spiral(18,17,chest)
        rect(12,6,13,5,berry)
        rect(22,3,4,6,cedar)
        line([(12,8),(10,21),(14,21)],amber)
    elif name=="pack":
        foot(teal)
        oval(10,6,17,19,plum)
        rect(11,12,16,12,cedar)
        for y in [12,21]:rect(11,y,16,3,chest)
        for x in [13,23]:line([(x,23),(x,13),(18,7)],amber)
    elif name=="scout":
        foot(kelp)
        poly([(10,19),(14,12),(29,5),(26,15),(17,24)],plum)
        for x,y in [(14,13),(19,10),(24,8)]:line([(x,y),(x+3,y+8)],peach)
    elif name=="guard":
        foot(teal)
        for x,y in [(11,6),(17,3),(24,5),(28,11),(29,18)]:
            poly([(x,y),(14,14),(24,22)],amber)
        spiral(18,17,plum)
        rect(4,12,7,3,chest)
    elif name=="sleeper":
        oval(4,18,23,10,kelp)
        oval(3,20,10,6,teal)
        spiral(17,16,cedar)
        rect(5,22,4,1,cream)
    elif name=="trail":
        for x,y in [(4,16),(13,20),(20,10)]:
            rect(x,y,9,4,kelp)
            rect(x,y-4,2,5,teal)
            oval(x+2,y-5,8,8,berry)
            rect(x+4,y-3,3,3,cream)
    elif name=="shelter":
        oval(4,5,24,23,cedar)
        rect(4,15,24,13,chest)
        oval(8,9,16,17,dark)
        rect(8,16,16,12,dark)
        for x in (5,24):rect(x,14,3,14,amber)
        line([(7,13),(12,8),(20,8),(25,13)],amber)
    elif name=="steps":
        for i in range(5):
            x,y=4+i*5,23-i*4
            rect(x,y,5,28-y,chest)
            rect(x,y,5,2,cedar)
        for x,y in [(5,20),(25,4)]:rect(x,y,2,5,chest)
        line([(5,20),(25,4)],chest)
    elif name=="rack":
        for x in (5,24):rect(x,6,3,22,cedar)
        for x,c in [(9,amber),(16,berry)]:
            draw.ellipse((x,7,x+7,21),outline=c,width=2)
            rect(x+1,19,6,4,chest)
        rect(4,5,24,3,chest)
    elif name=="trough":
        for x in (8,21):rect(x,20,4,8,chest)
        poly([(3,10),(9,15),(24,15),(28,10),(25,22),(8,22)],lime)
        oval(6,11,20,9,teal)
        rect(11,14,10,2,sky)
    elif name=="manger":
        for x in (6,23):rect(x,13,3,15,chest)
        for x in [5,12,19]:
            oval(x,7+x%3,9,12,kelp)
            oval(x,8+x%3,6,7,lime)
        for y in (16,21):rect(5,y,22,4,cedar)
    elif name=="stand":
        rect(14,17,4,10,chest)
        rect(8,25,16,3,cedar)
        spiral(16,12,plum)
        for x in (5,24):rect(x,11,3,10,chest)
        rect(5,19,22,3,cedar)
    elif name=="supplies":
        rect(6,11,20,16,cedar)
        for x in (9,20):rect(x,9,3,18,dark)
        rect(5,18,22,3,chest)
        oval(5,5,21,9,teal)
        for x in (9,20):rect(x,5,3,9,amber)
        rect(14,17,5,5,cream)
    elif name=="keeper":
        for x in (9,17):rect(x,20,5,8,chest)
        rect(9,13,13,10,teal)
        oval(11,5,11,11,peach)
        rect(18,10,2,2,ink)
        oval(8,4,14,6,kelp)
        line([(11,15),(16,19),(25,16)],amber,3)
        line([(25,7),(25,27)],cedar)
        oval(22,4,7,8,lime)
    elif name=="saddle":
        poly([(5,12),(22,12),(25,6),(28,8),(25,19),(7,19)],chest)
        line([(7,14),(22,14),(26,8)],cedar,3)
        draw.rectangle((10,16,17,27),outline=amber,width=2)
    else:
        oval(4,7,24,18,teal)
        line([(4,24),(25,9)],lime,3)
        for x in [9,15,21]:line([(x,25-x//2),(x-3,12)],lime)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["shellstride."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["camp","snail","caravan",name],
        theme=["fantasy","woodland"], file=f"portable/shellstride/{name}.png",
        preview=f"portable/shellstride/{name}.png", version="0.1.0", style="pixel-art",
        source="source/shellstride.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"shellstride.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Shellstride   /   Moss merchants     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"shellstride-v0.1.0-contact-sheet.png")

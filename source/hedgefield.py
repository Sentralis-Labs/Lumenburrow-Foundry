"""Draw sixteen hedgefield sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/hedgefield")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["scarecrow","gate","stile","pickets","fork","drying","trellis","netting","cloche","marker","windmill","bundle","bell","bucket","hoop","flag"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    soil,oak,tan,straw,cream,clay,wine,leaf,stalk,lime,zinc,cloth = "#59313b","#a35b3d","#dc9053","#fabe52","#ffe892","#c14632","#862842","#375143","#667c3d","#a4be4e","#719295","#297579"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w)
    def post(x,y=7):
        rect(x,y,4,28-y,soil);rect(x,y,3,26-y,oak)
        rect(x,y,2,6,tan);rect(x-1,y,6,2,straw)
    def bar(y):
        rect(3,y,26,4,soil);rect(3,y,26,2,tan)
    def sprig(x,y):
        oval(x-4,y-3,5,4,stalk);oval(x,y-4,5,4,lime)
    if name=="scarecrow":
        post(14,12)
        line([(4,14),(27,14)],oak,3)
        poly([(7,12),(24,12),(26,17),(20,16),(22,23),(10,23),(12,16),(6,16)],cloth)
        rect(12,6,8,7,straw);rect(13,9,2,2,soil);rect(17,9,2,2,soil)
        rect(8,6,16,2,tan);rect(12,3,8,3,straw)
        rect(11,13,10,2,clay);line([(19,14),(24,20)],clay,2)
    elif name=="gate":
        line([(7,23),(24,9)],oak,3)
        for y in (10,20):
            bar(y)
        for x in (4,23):
            post(x)
        rect(20,12,6,3,zinc)
    elif name=="stile":
        for x in (8,19):
            post(x,5)
        for y in (11,17,23):
            bar(y)
        rect(14,7,2,20,oak)
    elif name=="pickets":
        bar(13);bar(21)
        for x in range(4,28,6):
            rect(x,10,5,18,tan)
            poly([(x,10),(x+2,6),(x+4,10)],straw)
            rect(x+2,14,1,2,soil)
    elif name=="fork":
        rect(15,11,3,17,oak)
        rect(10,10,13,3,zinc)
        for x in (10,15,20):
            rect(x,3,2,9,zinc);rect(x,3,1,5,cream)
    elif name=="drying":
        post(4);post(24);bar(9)
        for x in (10,15,20):
            line([(x,9),(x+2,21)],stalk)
            for y in (12,16,20):
                oval(x-1,y,4,5,wine);rect(x,y+1,2,2,clay)
    elif name=="trellis":
        for x in (6,16,26):
            line([(x,27),(16,4)],tan,3)
        for x,y in ((11,24),(17,20),(21,24),(16,15),(13,19),(17,11)):
            sprig(x,y)
        rect(13,7,7,2,soil)
    elif name=="netting":
        for x in (5,23):
            post(x,9)
        for x in (10,14,18,22):
            rect(x,12,1,15,zinc)
        for y in range(12,27,4):
            rect(8,y,16,1,zinc)
    elif name=="cloche":
        oval(6,8,20,19,cloth)
        rect(5,20,22,7,cloth);rect(5,25,22,3,soil)
        rect(15,16,2,9,leaf);sprig(16,19);sprig(16,24)
        line([(9,18),(10,14),(14,11)],sky,2)
        rect(13,6,6,3,zinc)
    elif name=="marker":
        post(14,8);rect(6,6,20,14,soil);rect(7,7,18,11,tan)
        rect(15,11,2,6,leaf);sprig(16,13)
    elif name=="windmill":
        post(14,13)
        for a,b,c in ((0,-9,clay),(9,0,cream),(0,9,cloth),(-9,0,straw)):
            poly([(16,13),(16+a,13+b),(16+a+b//2,13+b-a//2)],c)
        oval(14,11,5,5,soil)
    elif name=="bundle":
        for x in (7,11,15,19,23):
            line([(x,26),(16,17),(x+1,8)],straw,3)
            oval(x,4,4,8,tan);rect(x+1,5,2,5,cream)
        rect(10,16,12,4,wine)
    elif name=="bell":
        post(6,4);rect(6,5,20,3,tan);rect(18,7,2,6,soil)
        poly([(12,22),(15,13),(22,13),(26,22)],straw)
        rect(12,21,15,3,oak);rect(17,23,4,3,soil)
    elif name=="bucket":
        draw.arc((7,6,25,23),180,360,fill=zinc,width=2)
        poly([(5,14),(26,14),(23,27),(8,27)],oak)
        for x in (10,15,20):
            rect(x,16,2,10,tan)
        rect(5,14,22,3,zinc);rect(8,24,16,2,zinc)
    elif name=="hoop":
        rect(3,25,26,3,soil)
        for x in (10,16,22):
            sprig(x,24)
        draw.arc((4,9,27,37),180,360,fill=tan,width=3)
        rect(4,22,3,6,oak);rect(25,22,3,6,oak)
    else:
        post(14,4)
        line([(7,14),(23,14)],tan,2)
        for x in (6,21):
            rect(x,14,4,7,cloth)
            rect(x,19,4,3,sky)
        rect(16,4,10,6,clay);rect(16,7,8,2,cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["hedgefield."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["farm","sprite","fencing",name],
        theme=["rural","farm"], file=f"portable/hedgefield/{name}.png",
        preview=f"portable/hedgefield/{name}.png", version="0.1.0", style="pixel-art",
        source="source/hedgefield.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"hedgefield.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Hedgefield   /   Field fixtures     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"hedgefield-v0.1.0-contact-sheet.png")

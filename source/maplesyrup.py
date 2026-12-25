"""Draw sixteen maplesyrup sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/maplesyrup")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["tapper","guard","pail","shack","pan","skimmer","grades","taffy","cart","spile","yoke","flue","filter","gauge","maple","spout"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink, bark, mint, leaf, snow = "#262237","#753f36","#72c4af","#df5937","#eefaf7"
    def line(points,c,width=2):
        draw.line(points,c,width=width)
    def bucket(x,y,w):
        poly([(x,y),(x+w,y),(x+w-2,y+11),(x+2,y+11)],teal)
        rect(x+3,y+1,3,9,mint)
        rect(x-1,y,w+3,2,ink)
        rect(x+1,y+9,w-1,2,ink)
        rect(x+1,y-2,w-1,2,leaf)
    def bottle(x,y,c):
        rect(x+2,y,5,5,bark)
        rect(x,y+4,9,13,ink)
        rect(x+1,y+5,7,11,c)
        rect(x+1,y+6,1,7,snow)
        rect(x+2,y+9,6,4,light)
        rect(x+4,y+10,2,2,red)
    if name=="tapper":
        rect(8,20,5,8,bark)
        rect(8,26,6,2,gold)
        rect(14,20,6,8,bark)
        rect(15,26,6,2,wood)
        rect(6,12,14,11,teal)
        rect(7,13,3,9,mint)
        rect(8,5,11,9,bark)
        rect(13,7,7,6,light)
        rect(17,8,2,2,ink)
        rect(7,4,11,5,leaf)
        rect(5,7,16,2,red)
        rect(8,12,11,3,gold)
        line([(12,16),(16,19),(23,16)],mint,4)
        rect(22,9,2,15,bark)
        rect(20,8,8,3,sky)
        rect(21,15,4,4,gold)
    elif name=="guard":
        rect(15,6,3,22,bark)
        line([(7,7),(16,14),(24,4)],wood)
        for x in (5,12,19):
            rect(x,13,4,14,gold)
            rect(x+2,13,2,14,wood)
        for y in (15,22):
            rect(4,y,22,2,teal)
        line([(5,12),(9,12)],snow)
    elif name=="pail":
        draw.arc((7,4,24,21),180,360,fill=mint,width=3)
        bucket(6,14,19)
        rect(13,17,6,5,light)
        rect(15,18,2,3,red)
    elif name=="shack":
        rect(5,13,22,14,wood)
        for y in (15,19,23):
            rect(5,y,22,1,bark)
        rect(20,4,4,8,ink)
        poly([(3,14),(14,5),(18,5),(28,14)],leaf)
        line([(3,13),(14,5),(18,5),(28,13)],snow,3)
        rect(9,17,6,10,ink)
        rect(18,16,6,6,gold)
        rect(20,16,1,6,bark)
        rect(18,19,6,1,bark)
    elif name=="pan":
        rect(5,13,22,13,ink)
        rect(4,12,24,4,teal)
        rect(6,11,20,3,gold)
        for x in (9,15,21):
            rect(x,18,3,6,leaf)
            rect(x,21,2,3,gold)
        for x in (10,20):
            line([(x,9),(x-2,7),(x,4)],mint)
    elif name=="skimmer":
        line([(9,21),(26,4)],bark,5)
        line([(9,21),(26,4)],gold,2)
        oval(3,12,16,16,ink)
        oval(4,13,14,13,mint)
        for x,y in [(7,17),(12,17),(9,20),(6,22),(13,22)]:
            rect(x,y,2,2,teal)
    elif name=="grades":
        bottle(3,11,gold)
        bottle(19,11,bark)
        bottle(11,5,wood)
    elif name=="taffy":
        oval(3,13,26,13,mint)
        oval(3,11,26,12,snow)
        line([(6,16),(12,19),(19,14),(25,17)],gold,3)
        line([(12,18),(24,5)],wood)
        oval(9,13,9,7,bark)
        rect(11,14,4,2,gold)
    elif name=="cart":
        for x in (5,18):
            oval(x,18,10,10,ink)
            oval(x+2,20,6,6,gold)
            rect(x+4,22,2,2,wood)
        bottle(7,5,wood)
        rect(17,9,7,10,mint)
        rect(4,14,23,7,bark)
        rect(3,13,25,2,gold)
        rect(4,17,23,2,wood)
    elif name=="spile":
        poly([(3,9),(10,5),(28,13),(21,20),(3,14)],mint)
        poly([(3,13),(21,18),(28,13),(27,18),(21,22),(3,16)],teal)
        line([(7,9),(22,15)],snow)
        oval(20,23,4,5,sky)
    elif name=="yoke":
        line([(4,13),(12,7),(19,7),(27,13)],wood,5)
        line([(4,11),(12,5),(19,5),(27,11)],gold)
        for x in (5,25):
            line([(x,11),(x,25),(x+2,25),(x+2,23)],teal)
            rect(x-2,11,5,3,red)
    elif name=="flue":
        rect(12,9,8,18,ink)
        rect(13,9,2,18,teal)
        poly([(6,9),(15,4),(25,9)],wood)
        rect(6,9,20,2,leaf)
        rect(9,22,14,5,teal)
        rect(8,24,16,2,mint)
    elif name=="filter":
        for x in (6,24):
            rect(x,6,3,21,bark)
        rect(5,25,23,3,wood)
        poly([(7,9),(25,9),(16,22)],teal)
        poly([(10,9),(22,9),(16,18)],snow)
        rect(5,7,22,3,red)
        rect(9,8,14,2,gold)
        rect(15,21,3,3,gold)
    elif name=="gauge":
        rect(13,5,7,21,teal)
        rect(15,6,3,19,light)
        rect(15,12,2,14,leaf)
        oval(11,20,11,9,bark)
        oval(13,21,7,6,red)
        for y in (6,10,14,18):
            rect(20,y,5,2,ink)
    elif name=="maple":
        poly([(15,3),(19,10),(23,6),(23,13),(28,12),(24,19),(26,22),(17,21),(14,28),(13,21),(4,22),(7,18),(3,11),(9,13),(8,6),(13,10)],leaf)
        line([(15,26),(16,9)],gold)
        line([(9,14),(16,19),(23,14)],red)
    elif name=="spout":
        rect(4,6,10,20,bark)
        rect(6,6,2,19,wood)
        line([(10,11),(24,15)],mint,4)
        line([(11,10),(24,14)],snow)
        oval(21,20,5,7,teal)
        rect(22,20,2,4,sky)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["maplesyrup."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["maple","syrup","thaw",name],
        theme=["rural","historical"], file=f"portable/maplesyrup/{name}.png",
        preview=f"portable/maplesyrup/{name}.png", version="0.1.0", style="pixel-art",
        source="source/maplesyrup.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())



steam=Image.new("RGBA",(256,32))
for frame in range(8):
    cell=Image.open(out/"pan.png").convert("RGBA")
    draw=ImageDraw.Draw(cell)
    draw.rectangle((0,0,31,10),fill=(0,0,0,0))
    for j in range(3):
        x=8+j*7
        for k in range(8):
            f=(frame+2*j+k)%8
            dx=(0,1,2,1,0,-1,-2,-1)[f]
            if not (k>5 and f in (0,1)):
                rect(x+dx,9-k,2,1,snow if k>2 else mint)
    assert cell.crop((0,11,32,32)).tobytes()==Image.open(out/"pan.png").convert("RGBA").crop((0,11,32,32)).tobytes()
    steam.paste(cell,(32*frame,0))
steam.save(out/"steam.png")
records["maplesyrup.pan"]["animations"]={"boil":dict(file="portable/maplesyrup/steam.png",region=[0,0,256,32],frames=8,fps=10,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"maplesyrup.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Maple Syrup Making Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"maplesyrup-v0.1.0-contact-sheet.png")

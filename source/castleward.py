"""Draw sixteen castleward glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/castleward")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["town","windmill","harbor","keep","abbey","spire","market","ruins","grove","camp","pass","quarry","beacon","bridge","barrow","spring"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    green, lime, stone, steel, tile, blue = "#457454","#97c75b","#d8bd93","#82748a","#c83e3f","#539cc9"
    def tower(x,y,w,h,c):
        rect(x,y,w,h,stone);rect(x+w-3,y,3,h,wood)
        rect(x+w//2-1,y+3,2,4,ink)
        poly([(x-2,y),(x+w//2,y-7),(x+w+1,y)],c)
    def base():
        oval(3,20,26,8,green);oval(5,19,22,6,lime)
    def pine(x,y,r):
        rect(x-1,y-4,3,6,wood)
        for j in range(2):
            poly([(x-r+j,y-3-j*4),(x,y-11-j*4),(x+r-j,y-3-j*4)],teal if j else green)
    if name=="town":
        base()
        tower(11,11,9,10,tile)
        for x in (5,20):tower(x,16,7,9,red)
        rect(10,19,11,6,stone);rect(14,21,4,5,ink)
    elif name=="windmill":
        base()
        poly([(9,24),(12,10),(19,10),(23,24)],stone)
        rect(14,19,4,5,wood)
        poly([(9,11),(16,4),(23,11)],tile)
        for x,y in ((6,4),(25,4),(6,21),(25,21)):
            draw.line([(16,13),(x,y)],wood,width=2)
            draw.line([((x+16)//2,(y+13)//2),(x,y)],stone,width=4)
        oval(13,10,6,6,gold)
    elif name=="harbor":
        for y in (20,24):
            for x in (4,12,20):draw.line([(x,y),(x+4,y+2),(x+8,y)],blue,width=2)
        poly([(5,15),(28,15),(23,21),(10,21)],wood)
        rect(13,4,2,13,gold);poly([(16,4),(26,13),(16,13)],stone)
        poly([(11,7),(5,14),(11,14)],red)
    elif name=="keep":
        poly([(3,27),(11,10),(15,15),(21,9),(29,27)],steel)
        rect(9,6,14,12,stone);rect(14,12,4,6,ink)
        for x in (8,14,20):rect(x,4,4,5,wood)
        poly([(6,26),(11,19),(16,26)],light)
    elif name=="abbey":
        base()
        tower(6,12,7,13,teal)
        rect(12,15,14,10,stone)
        poly([(12,16),(19,8),(27,16)],teal)
        rect(18,5,2,6,wood);rect(16,6,6,2,wood)
        oval(17,14,5,5,blue);rect(17,20,5,5,ink)
    elif name=="spire":
        oval(6,23,19,5,steel)
        tower(11,11,10,15,blue)
        rect(9,11,14,3,wood);rect(9,19,14,2,wood)
        rect(15,3,1,6,ink);rect(16,3,8,3,tile)
    elif name=="market":
        for x in (6,23):rect(x,11,3,15,wood)
        rect(4,20,24,6,wood);rect(5,20,22,2,gold)
        for j in range(6):
            x=4+j*4
            poly([(7+j*3,7),(10+j*3,7),(x+3,14),(x,14)],tile if j%2 else stone)
            rect(x,14,4,2,tile if j%2 else stone)
        oval(10,16,5,5,green);oval(16,16,5,5,red)
    elif name=="ruins":
        base()
        for x,h in ((6,15),(13,10),(21,5)):
            rect(x,24-h,5,h,steel);rect(x,24-h,3,h,stone)
            rect(x-1,23-h,7,3,stone)
        poly([(4,6),(15,9),(15,12),(4,9)],wood)
    elif name=="grove":
        base()
        pine(15,18,6);pine(8,25,5);pine(23,25,5)
    elif name=="camp":
        base()
        poly([(5,24),(16,5),(27,24)],wood)
        poly([(7,24),(16,7),(23,24)],gold)
        poly([(12,24),(16,14),(19,24)],ink)
        draw.line([(12,4),(18,10)],wood,width=2)
        draw.line([(19,4),(14,11)],wood,width=2)
    elif name=="pass":
        poly([(3,24),(11,5),(17,16),(21,8),(28,25)],steel)
        poly([(7,14),(11,5),(15,13),(12,12),(11,15)],sky)
        poly([(17,15),(21,8),(25,16),(21,13)],sky)
        draw.line([(18,28),(13,23),(16,20),(14,17)],gold,width=3)
    elif name=="quarry":
        for j in range(3):
            rect(4+j*4,7+j*6,19-j*3,6,steel);rect(4+j*4,7+j*6,19-j*3,2,stone)
        draw.line([(11,27),(25,8)],wood,width=3)
        draw.line([(16,5),(23,9),(28,16)],blue,width=3)
    elif name=="beacon":
        oval(4,22,24,6,blue)
        poly([(9,25),(13,10),(19,10),(23,25)],stone)
        rect(11,17,10,5,tile);rect(10,10,12,3,wood)
        rect(13,5,6,5,gold);rect(11,3,10,3,red)
        poly([(9,7),(3,4),(3,10)],gold)
        poly([(23,7),(28,4),(28,10)],gold)
    elif name=="bridge":
        rect(11,3,10,25,blue);rect(14,5,2,22,sky)
        for j in range(7):rect(3+4*j if j<6 else 26,10,3,12,wood)
        for y in (10,19):rect(3,y,26,2,gold)
        for x in (4,24):rect(x,8,3,16,ink)
    elif name=="barrow":
        base()
        oval(5,10,22,16,green)
        rect(10,14,12,11,ink);rect(9,13,3,12,steel);rect(20,13,3,12,steel)
        rect(8,11,16,4,stone);rect(15,5,3,6,steel)
        oval(12,4,9,4,stone)
    elif name=="spring":
        oval(3,15,26,13,teal);oval(6,17,20,8,sky)
        for x in (8,15,22):
            draw.line([(x,16),(x-2,12),(x+1,8),(x,4)],blue,width=2)
        oval(5,20,6,5,steel);oval(16,22,9,5,stone)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["castleward."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["map","poi","landmark",name],
        theme=["medieval","travel"], file=f"portable/castleward/{name}.png",
        preview=f"portable/castleward/{name}.png", version="0.1.0", style="pixel-art",
        source="source/castleward.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"castleward.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Castleward   /   Landmarks     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"castleward-v0.1.0-contact-sheet.png")

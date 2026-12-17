"""Draw sixteen winterkeep glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/winterkeep")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["parka","mittens","earflap","scarf","snowshoe","skate","crampon","sled","snowlamp","thermos","goggles","brazier","axe","probe","flare","tent"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    coat,blue,fur,ice,gray,leather = "#8d3f48","#336089","#f7eac9","#b6f6f5","#75899e","#ba7350"
    def line(p,c,w=2):
        draw.line(p,c,width=w,joint="curve")
    def band(x,y,w):
        rect(x,y,w,4,fur)
        for j in range(0,w-1,4):rect(x+j,y+3,2,2,gray)
    if name=="parka":
        oval(8,3,16,14,fur);oval(10,5,12,10,blue)
        poly([(8,11),(15,15),(23,11),(29,22),(24,24),(22,19),(24,28),(8,28),(9,18),(6,24),(2,22)],coat)
        rect(15,14,2,13,gold);band(8,24,16)
        for x in (9,19):rect(x,18,4,4,red)
    elif name=="mittens":
        for x,y in [(4,5),(17,9)]:
            oval(x,y,10,13,blue);rect(x,y+7,10,8,blue)
            oval(x+7 if x==4 else x-3,y+6,6,7,blue)
            band(x-1,y+13,12)
            rect(x+4,y+3,2,8,ice);rect(x+1,y+6,8,2,ice)
    elif name=="earflap":
        oval(5,5,22,21,coat)
        for x in (4,22):
            rect(x,15,6,10,fur);rect(x+1,23,4,5,leather)
        rect(6,11,20,8,fur);rect(10,20,12,7,ink)
        rect(10,13,12,3,light)
    elif name=="scarf":
        rect(8,11,7,15,blue);rect(17,11,7,12,blue)
        for j in (15,20):
            rect(8,j,7,2,ice);rect(17,j-2,7,2,ice)
        oval(4,4,24,12,coat);oval(8,5,16,6,ink)
        rect(5,11,22,4,red)
        for i in range(3):
            rect(8+i*3,26,1,3,ice);rect(17+i*3,23,1,3,ice)
    elif name=="snowshoe":
        oval(7,3,18,23,leather);oval(10,5,12,18,blue)
        for x in (12,16,20):rect(x,7,1,14,fur)
        for y in (9,13,17):rect(10,y,12,1,fur)
        rect(14,23,5,6,leather);rect(9,12,14,4,coat)
        rect(14,11,5,5,gold)
    elif name=="skate":
        line([(10,19),(10,26),(25,26),(28,22)],gray,3)
        rect(19,20,3,6,gray)
        poly([(5,5),(17,5),(18,13),(27,17),(26,21),(5,21)],blue)
        band(4,5,14)
        for k in range(3):rect(12+k,10+3*k,6,1,ice)
    elif name=="crampon":
        for x in (5,11,19,25):
            poly([(x-2,18),(x+2,18),(x,26)],ice)
        rect(3,15,26,5,gray)
        for x in (8,19):rect(x,8,4,10,leather)
        rect(8,6,15,4,coat);rect(12,5,7,6,gold)
    elif name=="sled":
        for j in range(2):
            line([(5,21+j*5),(23,21+j*5),(27,16+j*5)],gray,3)
            for x in (8,19):rect(x,12+j*3,3,10,wood)
        rect(4,12,21,6,red);rect(8,7,12,6,leather);rect(12,6,4,7,fur)
    elif name=="snowlamp":
        for j,w in enumerate([24,19,13,7]):
            x=(32-w)//2
            for k in range(3):
                oval(x+k*(w//3),21-j*6,w//3+1,7,ice if (k+j)%2 else gray)
        oval(10,14,12,13,gold);oval(13,18,6,9,light)
    elif name=="thermos":
        rect(9,8,15,19,blue);rect(10,4,13,6,gray)
        rect(8,10,17,4,ice);rect(10,23,13,4,gray)
        rect(13,15,2,7,sky);rect(8,26,17,2,coat)
    elif name=="goggles":
        rect(3,11,26,6,coat)
        for x in (4,16):
            oval(x,8,13,15,gray);oval(x+2,10,9,11,blue)
            line([(x+3,15),(x+7,12)],ice)
        rect(14,13,4,5,gold)
    elif name=="brazier":
        for x in (7,21):rect(x,20,4,8,gray)
        poly([(7,17),(6,8),(12,11),(14,3),(19,10),(24,6),(23,17)],red)
        poly([(10,17),(15,9),(20,17)],gold)
        poly([(3,15),(29,15),(23,23),(9,23)],blue)
        rect(3,15,26,3,gray)
        for x in (11,15,19):rect(x,18,2,3,gold)
    elif name=="axe":
        line([(7,27),(20,6)],leather,4)
        line([(10,5),(20,8),(26,14)],gray,4)
        poly([(21,10),(28,12),(25,19),(20,22),(22,16)],ice)
        line([(6,27),(10,21)],coat,5)
    elif name=="probe":
        line([(5,27),(24,6)],ice,3)
        for j in range(3):line([(8+j*5,23-j*5),(10+j*5,21-j*5)],red,3)
        line([(18,4),(28,11)],gold,3)
        line([(7,20),(13,25)],blue,3)
    elif name=="flare":
        line([(7,26),(18,14)],red,6)
        line([(5,24),(10,28)],gray,3)
        poly([(13,14),(10,8),(17,9),(19,3),(21,9),(28,7),(24,14),(27,18),(19,17)],gold)
        oval(16,10,7,6,light)
    elif name=="tent":
        poly([(3,25),(12,7),(21,7),(29,25)],coat)
        poly([(3,25),(12,7),(21,25)],red)
        poly([(7,25),(12,14),(17,25)],ink)
        line([(3,25),(12,6),(21,25)],ice)
        rect(11,3,3,5,wood);rect(14,3,6,3,gold)
        rect(3,25,26,3,ice)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["winterkeep."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["winter","equipment","survival",name],
        theme=["alpine","travel"], file=f"portable/winterkeep/{name}.png",
        preview=f"portable/winterkeep/{name}.png", version="0.1.0", style="pixel-art",
        source="source/winterkeep.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

for record in records.values():
    x = record["region"][0]
    with Image.open(out / Path(record["file"]).name) as expected:
        if atlas.crop((x,0,x+32,32)).tobytes() != expected.tobytes():
            raise ValueError(record["file"])
atlas.save(out/"atlas.png")
(out/"winterkeep.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Winterkeep   /   Winter gear     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"winterkeep-v0.1.0-contact-sheet.png")

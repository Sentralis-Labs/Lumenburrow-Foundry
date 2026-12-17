"""Draw sixteen guild glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/guild")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["hammer","tongs","bellows","anvil","saw","plane","chisel","square","shears","spool","needle","thimble","trowel","level","plumb","pick"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    steel, shine, rust = "#8496ae", "#daf5eb", "#e77834"

    def stroke(points,width,color):
        draw.line(points,fill=ink,width=width+2,joint="curve")
        draw.line(points,fill=color,width=width,joint="curve")

    def blade(points):
        poly(points,steel)
        draw.line(points+[points[0]],fill=ink,width=1)

    if name=="hammer":
        stroke([(6,26),(20,9)],5,wood)
        stroke([(7,24),(11,19)],3,gold)
        blade([(9,6),(14,3),(26,12),(28,17),(24,15),(21,16)])
        rect(15,10,4,3,steel)
        stroke([(9,5),(14,9)],3,shine)
    elif name=="tongs":
        for a in (1,-1):
            stroke([(16+a*10,27),(16,15),(16-a*6,9),(16-a*3,4)],3,steel)
            stroke([(16+a*10,27),(16+a*5,21)],3,red)
        oval(13,12,7,7,ink); oval(14,13,5,5,gold)
    elif name=="bellows":
        poly([(3,4),(14,7),(23,13),(22,22),(13,23),(7,14)],ink)
        poly([(4,5),(14,9),(21,14),(20,20),(14,21),(9,14)],red)
        stroke([(5,5),(9,9)],3,gold)
        for v in (0,5): stroke([(16+v,21-v),(21+v,26-v)],3,wood)
        oval(11,11,9,9,wood); oval(13,13,5,5,gold)
        rect(14,14,3,3,ink)
    elif name=="anvil":
        blade([(3,8),(28,8),(28,15),(21,16),(20,21),(26,24),(26,26),(7,26),(7,24),(13,21),(13,17),(7,14)])
        rect(5,9,23,2,shine); rect(14,17,6,3,shadow)
        rect(15,6,14,3,light); rect(8,24,18,2,shadow)
    elif name=="saw":
        blade([(3,5),(23,14),(17,23),(4,11)])
        for j in range(5):
            x,y=4+3*j,10+2*j
            poly([(x,y),(x+3,y+2),(x,y+4)],steel)
        draw.line([(5,7),(19,13)],shine,width=2)
        stroke([(18,23),(23,15),(26,20),(23,26),(18,23)],3,rust)
    elif name=="plane":
        poly([(3,16),(20,12),(28,17),(28,24),(11,28),(3,23)],wood)
        poly([(3,16),(20,12),(28,17),(11,21)],gold)
        stroke([(16,17),(21,6)],4,steel)
        stroke([(24,14),(26,9),(23,6)],3,rust)
        oval(5,11,7,7,wood)
        draw.line([(11,26),(27,22)],shine,width=2)
    elif name=="chisel":
        blade([(3,27),(8,19),(17,12),(20,15),(12,24),(5,29)])
        draw.line([(6,25),(16,15)],shine,width=2)
        stroke([(17,15),(24,8)],7,wood)
        stroke([(14,14),(18,18)],3,gold)
        draw.line([(18,12),(24,6)],rust,width=2)
    elif name=="square":
        poly([(4,4),(10,4),(10,21),(28,21),(28,27),(4,27)],steel)
        rect(4,4,7,24,wood); rect(5,5,2,21,rust)
        for x in range(13,28,3):rect(x,21,1,3 if x%2 else 2,ink)
        rect(7,22,2,2,gold)
    elif name=="shears":
        for a in (-1,1):
            blade([(16-a*3,19),(16+a*9,3),(16+a*8,11),(16,19)])
            x=16+a*6
            oval(x-5,17,11,12,gold); oval(x-2,20,5,6,(0,0,0,0))
        oval(14,14,5,5,wood)
    elif name=="spool":
        rect(9,6,14,20,wood)
        for y in (4,24):rect(6,y,20,4,gold)
        rect(8,8,16,16,teal)
        for y in range(10,24,3):draw.line([(9,y),(22,y-2)],sky)
        rect(11,9,2,14,sky)
        draw.line([(21,17),(27,21),(27,27)],teal,width=2)
    elif name=="needle":
        stroke([(5,27),(24,7)],2,shine)
        oval(20,3,8,9,steel); oval(22,5,4,5,ink)
        draw.line([(4,8),(9,4),(15,5),(23,8),(27,14),(25,23),(19,26),(15,22),(18,17)],red,width=3)
    elif name=="thimble":
        poly([(6,25),(9,8),(12,5),(20,5),(23,8),(26,25)],steel)
        rect(6,22,20,4,gold); rect(10,8,2,13,shine)
        for j in range(4):
            for col in range(3): rect(13+col*3+j%2,8+j*3,2,2,shadow)
    elif name=="trowel":
        blade([(4,4),(21,9),(23,15),(15,23),(9,21)])
        poly([(5,5),(14,21),(16,19)],shine)
        stroke([(14,14),(24,24)],2,shadow)
        stroke([(20,20),(26,26)],5,rust)
    elif name=="level":
        rect(3,10,26,12,rust); rect(3,10,26,2,gold)
        rect(3,20,26,2,steel); rect(9,13,14,6,ink)
        rect(10,14,12,4,teal); oval(14,14,5,4,shine)
        for x in (5,25):rect(x,14,2,3,wood)
    elif name=="plumb":
        stroke([(16,4),(16,15)],2,light)
        rect(8,4,16,4,wood); rect(12,12,8,4,steel)
        poly([(12,15),(20,15),(24,20),(16,29),(8,20)],rust)
        poly([(12,15),(17,15),(14,21),(16,28),(9,20)],gold)
        rect(12,17,3,3,light)
    elif name=="pick":
        stroke([(7,27),(20,8)],4,wood)
        stroke([(7,26),(11,20)],3,rust)
        blade([(4,6),(12,3),(21,6),(27,13),(29,22),(23,15),(14,9)])
        draw.line([(8,5),(13,4),(21,7)],shine,width=2)
        rect(16,6,5,5,gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["guild."+name] = dict(
        name=name.title(), description=f"Pixel-art {name} tool",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["crafting","inventory","tool",name],
        theme=["medieval","travel"], file=f"portable/guild/{name}.png",
        preview=f"portable/guild/{name}.png", version="0.1.0", style="pixel-art",
        source="source/guild.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"guild.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Guild   /   Workshop tools     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"guild-v0.1.0-contact-sheet.png")

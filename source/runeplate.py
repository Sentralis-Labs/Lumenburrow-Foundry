"""Draw sixteen runeplate glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/runeplate")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["helm","cuirass","gauntlet","greaves","cloak","satchel","flask","bedroll","blade","bow","shield","staff","amulet","ring","quiver","lantern"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    steel, silver, leaf, plum, leather = "#76869a","#c8e2db","#4a7044","#9b61aa","#794339"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w,joint="curve")
    def gem(x,y,c):
        poly([(x,y-4),(x+3,y),(x,y+4),(x-3,y)],c)
        rect(x-1,y-2,2,2,light)
    if name=="helm":
        oval(5,4,22,23,steel);rect(5,14,22,12,steel)
        rect(8,15,16,5,ink);rect(11,19,10,10,ink)
        rect(14,4,4,20,gold);rect(5,12,22,3,silver)
        rect(9,8,3,3,silver);rect(19,6,3,5,shadow)
    elif name=="cuirass":
        poly([(7,5),(12,5),(16,9),(20,5),(25,5),(23,13),(25,19),(21,27),(11,27),(7,19),(9,13)],steel)
        line([(9,13),(16,17),(23,13)],silver,3)
        rect(9,21,14,4,leather);rect(14,21,4,4,gold)
        for x in (4,20):oval(x,6,9,8,silver)
        rect(15,15,2,6,shadow)
    elif name=="gauntlet":
        for j in range(4):
            x=8+j*4
            rect(x,5+j%2,3,13,steel);rect(x,7+j%2,3,3,silver)
        rect(8,14,15,9,steel);line([(10,20),(5,13)],silver,5)
        rect(7,22,17,6,leather);rect(7,22,17,2,gold)
        gem(15,18,sky)
    elif name=="greaves":
        for x in (6,18):
            rect(x,6,8,18,steel);rect(x+1,7,2,15,silver)
            rect(x-1,5,10,4,gold);rect(x,17,8,3,leather)
            rect(x-3,22,11,5,shadow);rect(x-3,22,7,2,steel)
    elif name=="cloak":
        poly([(13,5),(19,5),(24,12),(28,26),(16,23),(4,28),(8,12)],plum)
        poly([(13,8),(16,12),(11,25),(6,26)],shadow)
        oval(8,3,16,13,plum);oval(11,6,10,8,ink)
        gem(16,15,gold)
    elif name=="satchel":
        line([(6,16),(8,7),(18,4),(25,9),(25,14)],leather,3)
        rect(5,12,22,15,leather);rect(4,11,24,8,wood)
        rect(12,15,8,8,gold);rect(14,17,4,3,leather)
        rect(6,24,18,2,wood)
    elif name=="flask":
        line([(13,10),(5,10),(4,20),(12,26),(23,25),(27,17),(20,10)],wood,2)
        oval(8,9,17,19,teal);rect(13,6,7,7,teal)
        rect(12,4,9,4,wood);rect(12,8,9,2,gold)
        oval(11,13,11,11,sky);gem(16,18,teal)
    elif name=="bedroll":
        rect(8,9,17,15,leaf);oval(19,9,10,15,teal)
        oval(3,9,11,15,teal);oval(5,12,7,9,sky);oval(7,14,4,5,teal)
        for x in (13,21):
            rect(x,8,3,17,leather);rect(x,14,3,4,gold)
    elif name=="blade":
        poly([(6,21),(22,4),(29,3),(27,10),(11,24)],steel)
        poly([(7,20),(22,4),(29,3),(9,23)],silver)
        line([(5,27),(11,21)],leather,4)
        line([(5,16),(16,27)],gold,3);gem(10,21,red)
    elif name=="bow":
        line([(6,5),(16,5),(24,10),(27,16),(26,26)],wood,4)
        line([(6,5),(26,26)],steel,1)
        line([(5,26),(23,8)],gold,2)
        poly([(19,7),(27,4),(24,12)],silver)
        line([(6,21),(6,26),(11,26)],red,3)
    elif name=="shield":
        oval(4,4,24,24,leather);oval(6,6,20,20,teal)
        for x in (11,19):rect(x,7,2,18,sky)
        oval(10,10,12,12,steel);oval(12,12,8,8,silver)
        for x,y in ((7,15),(23,15),(15,7),(15,23)):rect(x,y,2,2,gold)
    elif name=="staff":
        line([(7,27),(19,10)],wood,4)
        line([(12,7),(14,15),(22,16),(27,10)],gold,3)
        poly([(17,3),(24,4),(24,10),(18,14),(15,9)],plum)
        gem(19,8,sky)
    elif name=="amulet":
        line([(5,5),(8,13),(16,18),(24,13),(27,5)],wood,3)
        for x,y in [(6,7),(10,14),(25,10),(20,15)]:oval(x-2,y-2,5,5,gold)
        poly([(16,11),(24,19),(16,29),(8,19)],gold)
        poly([(16,14),(21,19),(16,26),(11,19)],teal)
        gem(16,19,sky)
    elif name=="ring":
        oval(5,6,22,22,wood);oval(6,6,20,20,gold)
        oval(10,10,12,12,(0,0,0,0))
        poly([(8,7),(13,3),(20,3),(24,7),(16,14)],red)
        rect(13,4,5,3,light);rect(7,15,2,4,light)
    elif name=="quiver":
        for x in (9,16,23):
            line([(13,22),(x,6)],wood,2)
            poly([(x-3,3),(x,5),(x+3,3),(x+3,8),(x,11),(x-3,8)],leaf)
        poly([(6,12),(24,12),(17,28),(9,28)],leather)
        rect(6,12,18,4,gold);rect(9,25,9,3,wood)
        gem(14,20,gold)
    elif name=="lantern":
        oval(10,3,12,11,leather);oval(13,5,6,7,(0,0,0,0))
        rect(8,11,16,15,steel);rect(11,14,10,10,gold)
        gem(16,20,light)
        rect(6,10,20,4,leather);rect(6,25,20,3,leather)
        rect(14,7,4,3,wood)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["runeplate."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["gear","inventory","adventurer",name],
        theme=["medieval","fantasy"], file=f"portable/runeplate/{name}.png",
        preview=f"portable/runeplate/{name}.png", version="0.1.0", style="pixel-art",
        source="source/runeplate.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"runeplate.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Runeplate   /   Adventure gear     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"runeplate-v0.1.0-contact-sheet.png")

"""Draw sixteen posthorn glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/posthorn")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["satchel","horn","tube","spur","twine","clasp","knot","tag","signet","stamp","pendant","letter","quill","inkwell","pounce","opener"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    leather,hide,cream,metal,slate,scarlet="#754139","#d8814b","#ffda92","#c1d6dc","#66748b","#972f45"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w,joint="curve")
    def seal(x,y):
        oval(x-4,y-4,9,9,scarlet);oval(x-3,y-3,7,6,red)
        rect(x-1,y-1,3,3,gold)
    if name=="satchel":
        line([(5,16),(8,8),(21,4),(26,17)],hide,3)
        rect(4,12,24,15,leather)
        poly([(3,11),(28,11),(26,17),(16,21),(5,18)],hide)
        rect(13,17,6,6,gold);rect(15,18,2,3,leather)
    elif name=="horn":
        line([(5,8),(6,18),(12,24),(20,23),(23,17)],wood,5)
        line([(5,8),(6,18),(12,23),(19,22),(22,16)],gold)
        poly([(18,18),(18,5),(28,10),(23,20)],gold)
        line([(16,5),(28,10)],cream,3)
        rect(3,6,7,3,light)
    elif name=="tube":
        line([(5,25),(25,6)],leather,8)
        line([(4,24),(24,5)],hide,4)
        for x,y in ((4,21),(20,6)):
            line([(x,y),(x+6,y+6)],gold,4)
        line([(10,24),(21,24),(26,18),(25,12)],teal)
    elif name=="spur":
        line([(5,5),(5,15),(12,21),(19,15),(19,5)],slate,5)
        line([(6,4),(6,14),(12,19),(18,14),(18,4)],metal)
        line([(12,20),(21,23)],metal,3)
        for dx,dy in ((4,4),(-4,4),(6,0),(0,6)):
            line([(22-dx,22-dy),(22+dx,22+dy)],gold)
        oval(19,19,7,7,wood);rect(21,21,3,3,light)
    elif name=="twine":
        for x in (6,23):
            rect(x,6,4,19,leather)
        rect(3,14,26,4,hide)
        rect(10,8,13,15,gold)
        for x in (10,14,18):
            line([(x,8),(x+4,22)],cream)
        line([(20,21),(17,26),(25,28)],gold)
    elif name=="clasp":
        rect(11,3,10,26,leather)
        rect(6,8,20,16,gold);rect(9,11,14,10,ink)
        rect(12,11,8,9,hide)
        rect(15,13,2,11,metal)
        rect(15,5,2,2,ink)
    elif name=="knot":
        for s in (-1,1):
            x=15+10*s
            line([(15,14),(x,6),(x+s,14),(15,15),(15+6*s,26)],scarlet,5)
            line([(15,14),(x,6),(x+s,14),(15,15),(15+6*s,26)],red)
        rect(12,11,7,7,gold);rect(14,12,3,3,light)
    elif name=="tag":
        poly([(4,18),(17,5),(26,6),(27,14),(13,27)],cream)
        line([(4,18),(17,5),(26,6),(27,14),(13,27),(4,18)],leather,1)
        line([(6,17),(14,25)],hide)
        oval(18,8,6,6,wood);line([(21,11),(27,4)],teal)
        line([(11,16),(16,21)],wood)
    elif name=="signet":
        oval(6,7,21,22,gold);oval(10,10,13,15,ink)
        rect(8,4,17,10,wood);rect(9,4,15,8,gold)
        rect(12,5,9,6,teal);rect(13,5,4,2,sky)
        rect(21,19,4,2,light)
    elif name=="stamp":
        rect(13,10,6,13,leather);oval(10,3,12,13,wood);oval(12,5,5,4,hide)
        rect(9,18,14,4,gold);rect(6,21,20,6,leather)
        rect(6,21,20,3,hide);rect(7,26,18,2,red)
    elif name=="pendant":
        for x in (10,18):
            rect(x,3,4,14,teal);rect(x,4,1,12,sky)
        oval(7,11,18,18,scarlet);oval(9,13,14,14,red)
        poly([(11,16),(15,20),(16,15),(18,20),(21,16),(20,23),(12,23)],gold)
    elif name=="letter":
        rect(3,7,26,19,cream)
        poly([(3,7),(28,7),(16,19)],light)
        line([(3,8),(16,18),(28,8)],hide)
        seal(16,18)
    elif name=="quill":
        poly([(8,22),(11,11),(18,5),(28,3),(26,11),(19,13),(23,14),(18,19)],metal)
        poly([(9,21),(18,8),(28,3),(18,16)],light)
        line([(8,22),(11,11),(18,5),(28,3),(26,11),(19,13),(23,14),(18,19),(8,22)],slate,1)
        line([(5,27),(21,10)],slate)
        rect(3,27,6,2,teal)
    elif name=="inkwell":
        poly([(4,19),(11,12),(21,12),(27,19),(25,27),(6,27)],slate)
        rect(7,19,18,7,ink);rect(10,10,12,5,teal)
        rect(11,5,10,6,hide);rect(9,5,14,3,gold)
        rect(8,19,4,3,sky)
    elif name=="pounce":
        oval(7,10,18,19,hide);rect(7,11,18,11,hide)
        oval(6,4,20,13,slate);oval(7,4,18,10,metal)
        for x,y in ((11,8),(15,6),(19,8),(15,10)):
            rect(x,y,2,2,ink)
        rect(10,18,3,6,cream);rect(16,19,7,2,wood)
    elif name=="opener":
        poly([(4,27),(9,17),(17,11),(20,14),(12,23)],metal)
        line([(4,27),(9,17),(17,11),(20,14),(12,23),(4,27)],slate,1)
        line([(7,24),(18,13)],light)
        line([(19,12),(26,5)],leather,5)
        line([(14,8),(23,17)],gold,3)
        oval(23,3,6,6,gold);rect(24,4,3,3,red)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["posthorn."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["mail","inventory","icon",name],
        theme=["medieval","courier"], file=f"portable/posthorn/{name}.png",
        preview=f"portable/posthorn/{name}.png", version="0.1.0", style="pixel-art",
        source="source/posthorn.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"posthorn.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Posthorn   /   Courier     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"posthorn-v0.1.0-contact-sheet.png")

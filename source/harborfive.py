"""Draw sixteen harborfive sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/harborfive")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["lift","ferry","pilot","salvage","patrol","pontoon","hauler","hover","skimmer","tanker","dredge","diver","cradle","packer","fireboat","buoy"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    steel,navy,blue,aqua,foam,white,orange,red,gold,coal,rubber="#615f77","#334469","#367aaa","#45caba","#92ebdc","#fff2cd","#fa7b37","#ba3543","#ffc53b","#302c42","#211d32"
    def ln(p,c,w=2):
        draw.line(p,c,width=w)
    def wheel(x,y,r=3):
        oval(x-r,y-r,2*r+1,2*r+1,rubber);rect(x-1,y-1,3,3,steel)
    def hull(y,c):
        poly([(3,y),(28,y),(24,26),(6,26)],c)
        rect(6,25,18,2,navy);rect(4,y,23,1,white)
    def cabin(x,y,w,c):
        rect(x,y,w,6,c)
        rect(x+1,y+1,w-2,3,navy)
        rect(x+2,y+1,2,2,aqua)
        rect(x-1,y-1,w+2,1,white)
    if name=="lift":
        for x in (5,23):
            rect(x,6,4,18,gold);wheel(x+1,24)
        rect(4,5,24,4,orange)
        for x in (11,19):rect(x,9,1,10,steel)
        poly([(9,16),(22,16),(18,21),(11,21)],blue)
        rect(12,14,5,2,white)
        cabin(20,11,7,orange)
    elif name=="ferry":
        hull(21,red)
        for y in (11,16):
            rect(6,y,18,5,white)
            for x in range(7,24,4):
                rect(x,y+1,2,2,blue)
        rect(10,6,4,5,navy);rect(10,6,4,2,red)
        rect(17,8,5,3,blue)
    elif name=="pilot":
        hull(19,orange);cabin(12,13,12,orange)
        rect(9,11,17,2,navy)
        ln([(15,11),(15,5),(21,5)],white)
        rect(19,4,3,2,red)
        for x in (8,14,20):wheel(x,21,2)
    elif name=="salvage":
        hull(20,blue)
        rect(5,15,7,5,orange)
        ln([(8,16),(23,5),(18,6),(10,16)],gold)
        ln([(23,6),(23,15),(20,15),(20,13)],steel,1)
        wheel(8,15,2)
    elif name=="patrol":
        poly([(3,20),(29,16),(23,25),(6,26)],foam)
        ln([(3,20),(6,26),(23,25),(29,16)],navy,1)
        poly([(14,19),(20,18),(15,25),(10,25)],red)
        poly([(8,19),(12,12),(18,12),(23,17)],navy)
        rect(13,13,5,2,aqua)
        rect(12,9,5,3,blue);rect(9,5,2,12,steel)
    elif name=="pontoon":
        rect(3,21,26,4,steel);rect(4,25,24,2,orange)
        for x in (6,23):
            rect(x,6,2,15,navy)
            rect(x,5,2,4,gold)
        oval(9,12,13,9,aqua);rect(10,16,11,5,blue)
        rect(3,19,26,2,blue)
    elif name=="hauler":
        rect(3,11,16,10,red)
        for x in (5,9,13,17):rect(x,12,1,8,orange)
        rect(20,14,7,8,gold);rect(21,15,5,3,blue)
        rect(3,21,25,3,steel)
        for x in (7,14,24):wheel(x,24)
    elif name=="hover":
        oval(3,18,26,10,navy);rect(5,20,22,2,steel)
        oval(4,8,10,12,orange);oval(6,10,6,8,navy)
        ln([(8,10),(10,16)],white)
        cabin(14,13,10,gold)
    elif name=="skimmer":
        rect(9,14,15,7,aqua)
        cabin(13,9,8,white)
        for x in (4,22):rect(x,17,6,9,blue)
        for y in (21,23,25):rect(10,y,12,1,steel)
        rect(6,17,2,4,gold);rect(24,17,2,4,gold)
    elif name=="tanker":
        hull(20,navy)
        rect(4,19,24,2,orange)
        for x in (5,11,17):
            oval(x,14,6,6,red);rect(x+1,13,3,1,gold)
        cabin(20,10,7,white);rect(23,15,3,5,white)
    elif name=="dredge":
        hull(21,gold)
        cabin(5,15,9,white)
        ln([(13,19),(20,7),(26,21)],orange,3)
        ln([(14,19),(21,11),(25,21)],navy)
        rect(24,21,5,4,steel)
    elif name=="diver":
        oval(6,12,22,13,gold)
        rect(4,14,6,9,orange)
        oval(16,13,11,11,navy)
        oval(18,14,8,8,aqua)
        rect(20,15,3,2,foam)
        rect(12,8,5,5,steel);rect(11,7,8,2,white)
        ln([(10,22),(8,26),(24,26)],steel)
    elif name=="cradle":
        poly([(5,14),(26,11),(22,18),(9,18)],blue)
        ln([(5,14),(26,11)],navy,1)
        ln([(5,10),(11,21),(23,21),(26,10)],gold)
        rect(4,21,24,2,orange)
        for x in (8,14,24):wheel(x,25)
        ln([(13,13),(13,5),(21,10)],aqua,1)
    elif name=="packer":
        wheel(8,24);wheel(17,24)
        rect(4,16,16,6,gold);cabin(8,10,10,orange)
        rect(19,5,3,21,steel);rect(21,24,8,2,steel)
        rect(22,16,6,8,red);rect(24,16,1,8,gold)
    elif name=="fireboat":
        hull(20,red);cabin(7,14,12,white)
        rect(9,9,4,5,red)
        ln([(19,19),(19,13),(24,9)],orange,3)
        ln([(23,8),(26,7),(28,9)],foam,1)
        oval(7,18,7,7,orange);oval(9,20,3,3,white)
    elif name=="buoy":
        hull(22,aqua)
        cabin(4,16,10,blue)
        ln([(17,21),(16,8),(26,8),(26,22)],gold)
        rect(20,9,2,6,steel);oval(17,13,8,7,orange)
        rect(17,16,8,2,white)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["harborfive."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["coast","cargo","vehicle",name],
        theme=["urban","harbor"], file=f"portable/harborfive/{name}.png",
        preview=f"portable/harborfive/{name}.png", version="0.1.0", style="pixel-art",
        source="source/harborfive.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"harborfive.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Harborfive   /   Port vehicles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"harborfive-v0.1.0-contact-sheet.png")

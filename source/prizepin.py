"""Draw sixteen prizepin glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/prizepin")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["dumpling","whistle","spinner","kite","buggy","crayons","lyre","bat","pinwheel","robot","kalimba","rocket","frog","bricks","wand","musicbox"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    navy,blue,pink,rose,apricot,sea,white,violet="#282344","#4e419a","#ed63a3","#ba275f","#ff894e","#32bbab","#effffd","#9964d7"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def dot(x,y,r,c):oval(x-r,y-r,r*2+1,r*2+1,c)
    def eyes(x,y):
        for a in (x-4,x+4):rect(a-1,y-1,3,4,navy);rect(a,y-1,1,2,white)
    if name=="dumpling":
        for x in (9,22):dot(x,9,5,gold)
        oval(4,8,24,20,sea)
        oval(6,9,19,14,sky)
        eyes(16,16);rect(14,20,4,3,white)
    elif name=="whistle":
        rect(9,8,19,9,blue)
        dot(12,17,9,violet);dot(12,17,5,navy);dot(12,17,3,pink)
        rect(17,9,4,5,navy);rect(24,7,4,11,rose)
    elif name=="spinner":
        line([(16,5),(16,26)],navy,4)
        poly([(4,14),(16,25),(28,14)],blue)
        oval(4,8,25,11,pink);oval(7,10,19,6,gold)
        rect(14,4,5,10,sea)
    elif name=="kite":
        poly([(15,3),(26,11),(15,23),(4,11)],sea)
        poly([(15,3),(15,11),(4,11)],light)
        poly([(15,11),(26,11),(15,23)],pink)
        line([(15,3),(15,22),(21,26),(26,23)],navy)
        rect(18,24,6,4,gold)
    elif name=="buggy":
        rect(4,13,24,8,rose)
        poly([(7,14),(11,7),(21,7),(25,14)],pink)
        rect(11,9,9,5,navy);rect(13,9,3,5,sky)
        for x in (9,23):dot(x,22,5,navy);dot(x,22,2,apricot)
        rect(25,14,3,4,gold)
    elif name=="crayons":
        for i,c in enumerate([sea,rose,blue,gold]):
            x=5+6*i
            y=4+2*(i%3)
            poly([(x,y+5),(x+2,y),(x+4,y+5)],c)
            rect(x,y+5,5,22-y,c);rect(x+1,y+9,3,4,navy)
        rect(4,20,25,7,violet);rect(6,22,19,2,white)
    elif name=="lyre":
        for j in range(4):rect(10+j*4,8,1,16,rose)
        line([(6,7),(6,17),(10,23),(22,23),(26,17),(26,7)],blue,4)
        rect(6,6,20,4,apricot);rect(12,22,8,5,sea)
        for x in (6,25):dot(x,7,3,pink)
    elif name=="bat":
        line([(6,26),(17,15)],navy,5)
        dot(18,13,10,rose);dot(18,12,8,pink)
        line([(12,14),(21,7)],white,2)
        dot(23,23,5,blue);dot(22,22,2,sky)
    elif name=="pinwheel":
        line([(15,14),(23,27)],gold,3)
        for (x,y),(a,b),c in [((4,9),(14,4),pink),((21,3),(27,12),sea),((27,19),(17,24),violet),((10,25),(4,16),apricot)]:
            poly([(15,14),(x,y),(a,b)],c)
        dot(15,14,4,navy);dot(15,14,2,white)
    elif name=="robot":
        rect(14,5,3,7,sky);dot(15,5,3,pink)
        rect(5,9,22,15,blue)
        rect(7,12,18,9,navy)
        for x in (10,19):rect(x,13,3,5,sky)
        rect(12,19,7,1,gold)
        for x in (8,19):rect(x,24,5,4,apricot)
    elif name=="kalimba":
        rect(5,6,22,21,rose);rect(6,7,19,18,apricot)
        dot(16,19,5,navy)
        for j in range(5):
            rect(9+j*3,5,2,14-abs(j-2)*2,white)
        rect(6,10,19,2,blue)
    elif name=="rocket":
        poly([(5,26),(8,16),(23,16),(27,26),(16,22)],rose)
        poly([(12,21),(16,28),(20,21)],gold)
        poly([(10,21),(10,12),(16,3),(22,12),(22,21)],white)
        dot(16,14,4,blue);dot(16,14,2,sea)
        rect(10,20,13,3,pink)
    elif name=="frog":
        for x in (9,23):dot(x,10,6,teal)
        oval(4,9,24,17,sea);oval(7,16,18,10,sky)
        for x in (9,23):dot(x,10,4,white);dot(x,11,2,navy)
        line([(12,16),(16,19),(20,16)],rose)
        for x in (3,20):rect(x,23,9,4,teal)
    elif name=="bricks":
        for x,y,c in [(4,19,blue),(16,19,sea),(10,10,rose)]:
            rect(x,y,12,8,c)
            for a in [2,7]:rect(x+a,y-3,3,3,c)
            rect(x+1,y+1,10,2,sky)
    elif name=="wand":
        line([(6,27),(19,11)],violet,5)
        line([(8,25),(18,12)],pink)
        poly([(19,3),(22,9),(28,11),(23,15),(25,21),(19,18),(13,21),(14,15),(9,11),(16,9)],blue)
        dot(19,12,4,gold);dot(6,8,2,rose)
    else:
        line([(16,15),(16,6),(23,5)],navy,2)
        rect(5,13,22,12,sea)
        rect(4,10,24,6,blue)
        rect(12,8,9,10,pink)
        rect(14,12,5,2,white)
        for x in [7,21]:rect(x,24,5,4,navy)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["prizepin."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["toys","ticket","prize",name],
        theme=["modern","urban"], file=f"portable/prizepin/{name}.png",
        preview=f"portable/prizepin/{name}.png", version="0.1.0", style="pixel-art",
        source="source/prizepin.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"prizepin.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Prizepin   /   Arcade rewards     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"prizepin-v0.1.0-contact-sheet.png")

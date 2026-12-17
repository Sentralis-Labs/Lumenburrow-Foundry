"""Draw sixteen thimbleway sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/thimbleway")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["cape","bodice","coat","tunic","collar","hood","dummy","mirror","hoop","press","shears","pleats","pincushion","screen","bolts","tailor"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    navy,sea,jade,rose,wine,peach,ivory,brass,oak,ash="#25435d","#2e747e","#76c6ac","#dd5560","#932f49","#fa9665","#f1ce94","#bc723a","#733c37","#4b3151"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def plinth():
        rect(15,6,3,20,oak)
        rect(9,25,15,3,brass)
        rect(12,24,9,2,oak)
    def sash(y):
        rect(10,y,13,3,oak)
        rect(14,y,5,3,gold)
        rect(16,y+1,2,1,ink)
    if name=="cape":
        poly([(11,6),(21,6),(28,26),(16,28),(4,26)],wine)
        poly([(11,8),(17,9),(10,24),(6,24)],rose)
        line([(7,25),(15,27),(26,25)],gold,1)
        oval(10,4,13,7,rose)
        oval(12,4,9,4,ink)
        rect(15,9,3,3,gold)
    elif name=="bodice":
        for x in [4,18]:oval(x,6,11,12,rose)
        for x in [7,22]:rect(x,10,2,6,peach)
        poly([(10,8),(16,11),(22,8),(20,20),(24,25),(16,28),(8,25),(12,20)],wine)
        for y in (12,16,20):
            line([(13,y),(19,y+3)],ivory,1)
            line([(19,y),(13,y+3)],gold,1)
    elif name=="coat":
        poly([(11,5),(21,5),(28,19),(23,21),(20,14),(23,27),(9,27),(12,14),(8,21),(3,19)],wine)
        poly([(11,4),(16,8),(21,4),(19,11),(16,14)],rose)
        line([(16,10),(16,25),(22,25)],gold,1)
        for y in range(12,24,4):rect(12,y,2,2,gold)
        for x in (5,22):rect(x,18,5,2,peach)
    elif name=="tunic":
        poly([(10,6),(22,6),(29,13),(24,17),(21,14),(23,26),(9,26),(11,14),(8,17),(3,13)],sea)
        poly([(12,6),(20,6),(16,13)],navy)
        sash(17)
        rect(9,24,15,2,jade)
    elif name=="collar":
        poly([(9,10),(22,10),(29,25),(16,21),(3,25)],navy)
        for i in range(6):
            oval(4+3*i,6+min(i,5-i)*3,9,10,ivory)
        oval(10,6,12,7,ash)
        oval(13,16,6,6,brass)
        rect(15,17,2,3,gold)
    elif name=="hood":
        poly([(5,26),(10,13),(12,8),(26,3),(22,9),(23,19),(27,27)],sea)
        oval(10,10,11,13,navy)
        line([(6,24),(16,26),(24,23)],jade)
        oval(23,3,6,6,gold)
    elif name=="dummy":
        plinth()
        poly([(8,6),(24,6),(19,15),(22,21),(10,21),(13,15)],ivory)
        rect(15,4,3,16,brass)
        sash(14)
    elif name=="mirror":
        plinth()
        rect(5,12,23,3,oak)
        oval(7,3,19,20,brass)
        oval(9,5,15,16,navy)
        line([(11,15),(18,7)],jade)
        line([(14,18),(21,10)],sea)
    elif name=="hoop":
        for x in (4,11,21,28):
            line([(13 if x<16 else 19,6),(x,23)],brass)
        for i in [0,1,2,3]:
            draw.ellipse((10-i*2,4+5*i,22+i*2,10+5*i),outline=oak,width=2)
        rect(10,5,12,3,rose)
    elif name=="press":
        for x in (7,22):rect(x,17,3,11,oak)
        rect(4,15,24,5,brass)
        rect(6,13,20,3,navy)
        line([(5,15),(22,7)],oak,3)
        rect(20,5,8,4,rose)
    elif name=="shears":
        for x in (5,21):
            oval(x-2,17,10,11,brass)
            oval(x,19,6,7,(0,0,0,0))
        for x,y in [(5,22),(27,10)]:
            poly([(x,4),(16,12),(y,20),(16,16)],sea)
        oval(13,12,6,6,gold)
    elif name=="pleats":
        rect(4,6,24,21,oak)
        for x in range(6,27,4):
            rect(x,8,2,17,brass)
        poly([(6,13),(13,10),(25,10),(25,21),(7,21)],navy)
        for x in range(9,25,4):rect(x,12,2,10,jade)
    elif name=="pincushion":
        for x in range(5,28,7):
            line([(16,21),(x,6+x%4)],navy,1)
            oval(x-2,4+x%4,5,5,gold)
        oval(4,15,24,13,wine)
        oval(7,15,18,8,rose)
        rect(14,16,4,12,oak)
    elif name=="screen":
        for i in range(3):
            x,y=4+8*i,6-2*(i%2)
            rect(x,y,8,28-y,oak)
            rect(x+1,y+2,6,16,rose if i==1 else wine)
            line([(x+1,y+4),(x+5,y+9),(x+2,y+15)],gold,1)
    elif name=="bolts":
        for i,c in enumerate([wine,navy,sea]):
            y=21-i*7
            rect(6+i*3,y,20-i*3,7,c)
            oval(4+i*3,y,8,7,[rose,sea,jade][i])
            rect(7+i*3,y+2,2,3,ink)
            rect(20,y,3,7,ivory)
    else:
        for x in [10,18]:rect(x,19,5,9,ash)
        rect(9,13,14,10,wine)
        oval(11,5,12,10,peach)
        rect(19,9,2,3,ink)
        oval(8,3,14,6,navy)
        rect(9,7,15,2,sea)
        line([(11,15),(16,20),(24,17)],ivory,3)
        rect(23,12,3,14,jade)
        for y in range(13,27,3):rect(24,y,2,1,navy)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["thimbleway."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["clothing","garment","tailor",name],
        theme=["medieval","fantasy"], file=f"portable/thimbleway/{name}.png",
        preview=f"portable/thimbleway/{name}.png", version="0.1.0", style="pixel-art",
        source="source/thimbleway.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"thimbleway.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Thimbleway   /   Village tailor     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"thimbleway-v0.1.0-contact-sheet.png")

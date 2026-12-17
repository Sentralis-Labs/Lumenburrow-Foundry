"""Draw sixteen rushbell sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/rushbell")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["conductor","cellist","courier","tourist","reader","parent","skater","janitor","florist","drummer","pilot","painter","rider","chef","hiker","raincoat"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    navy,plum,slate,surf,mint,lemon,rust,rose,milk,coal="#1d213b","#493355","#455f88","#137482","#52dec5","#ffbf43","#c15438","#ef6872","#fff4d6","#291c2c"
    skin=["#f4ab70","#97513d","#d38352","#ffd396"][index%4]
    def line(points,c,w=1):
        draw.line(points,c,width=w)
    def head(x,y,hair=coal,style=0):
        oval(x-4,y,9,9,skin)
        oval(x-4,y-1,9,5,hair)
        rect(x-4,y+2,2,4,hair)
        rect(x+1,y+4,1,2,navy)
        rect(x+4,y+5,2,1,skin)
        if style==1:
            oval(x-6,y-3,5,5,hair)
        if style==2:
            rect(x-4,y,9,3,surf);rect(x-3,y+2,10,1,lemon)
        if style==3:
            rect(x-2,y+4,6,2,navy);rect(x+1,y+4,2,1,mint)
    def stance(c,d,step=0):
        rect(12-step,20,4,7,slate);rect(17+step,20,4,7,navy)
        for x in (12-step,17+step):
            rect(x,26,5,2,plum);rect(x+3,27,2,1,d)
        poly([(12,13),(19,13),(21,21),(10,21)],c)
        rect(17,14,2,7,d);rect(11,16,2,5,d)
    if name=="conductor":
        stance(slate,lemon);head(16,5)
        rect(10,4,12,4,navy);rect(12,7,12,1,lemon);rect(15,5,3,2,lemon)
        line([(19,14),(23,15),(24,10)],slate,3);rect(23,9,3,3,milk)
        rect(7,16,4,6,navy);rect(8,17,2,2,mint)
    elif name=="cellist":
        stance(surf,rose,1);head(17,5,rose,1)
        oval(3,16,10,11,rust);oval(5,11,7,7,rust)
        line([(8,20),(6,4)],lemon,2);rect(4,4,5,2,lemon)
        line([(9,22),(8,11)],milk)
        line([(21,22),(28,7)],milk,2)
    elif name=="courier":
        rect(3,11,12,12,lemon);rect(4,13,9,2,rust)
        rect(4,17,7,2,milk);stance(surf,mint,2);head(18,5,navy,2)
        line([(19,15),(23,18),(27,16)],surf,3)
        rect(25,13,3,5,navy);rect(26,14,2,3,mint)
    elif name=="tourist":
        stance(rose,milk);head(16,5,plum,3)
        oval(11,3,10,4,lemon);rect(8,6,16,2,lemon)
        rect(13,15,8,6,navy);oval(15,15,5,5,mint)
        rect(23,16,5,10,surf);rect(24,12,2,5,slate);rect(24,26,3,2,lemon)
    elif name=="reader":
        stance(surf,mint);head(15,5,plum,1)
        poly([(12,13),(19,15),(26,12),(25,20),(19,22),(13,20)],rust)
        rect(18,15,2,7,lemon);rect(21,15,4,1,milk)
        rect(12,17,3,2,skin);rect(25,15,2,3,skin)
    elif name=="parent":
        stance(slate,rose);head(16,5,navy)
        rect(8,10,4,10,lemon);oval(18,12,9,8,lemon)
        oval(19,13,7,6,"#db9461");rect(23,15,1,1,coal)
        poly([(13,17),(26,17),(23,23),(18,23)],rose)
        line([(11,14),(17,19),(23,20)],surf,3)
    elif name=="skater":
        stance(rust,lemon,2);head(16,5,coal,2)
        oval(3,9,6,18,surf);rect(4,16,5,3,mint)
        for y in [12,22]:
            rect(2,y,8,2,navy);rect(2,y,2,2,rose);rect(8,y,2,2,rose)
        line([(18,15),(23,18),(27,14)],rust,3)
    elif name=="janitor":
        stance(surf,lemon);head(15,5,"#9da0b4",2)
        rect(11,17,10,2,lemon)
        line([(22,26),(27,4)],slate,2)
        poly([(20,22),(24,22),(27,27),(17,27)],rust)
        rect(6,20,6,7,slate);rect(5,20,8,2,mint)
        rect(20,16,5,3,lemon)
    elif name=="florist":
        stance(surf,lemon,1);head(16,5,rust,1)
        poly([(15,14),(28,10),(22,23)],milk)
        for x,y,c in [(17,13,rose),(21,11,lemon),(25,12,rust),(26,8,rose),(21,7,rose)]:
            oval(x-2,y-2,5,5,c);rect(x,y,1,2,lemon)
        rect(18,19,5,2,mint)
    elif name=="drummer":
        stance(rust,lemon,2);head(16,5,coal)
        rect(10,5,12,3,rose);rect(14,3,5,3,rose)
        rect(9,17,15,7,surf);oval(9,15,15,5,milk);rect(9,22,15,1,mint)
        line([(7,12),(13,17)],lemon,2);line([(26,11),(21,17)],lemon,2)
    elif name=="pilot":
        stance(navy,lemon);head(16,5,plum,3)
        poly([(10,3),(22,3),(21,7),(11,7)],slate)
        rect(13,6,10,1,lemon);rect(15,4,3,2,milk)
        rect(5,15,3,7,slate);rect(3,18,8,9,rust);rect(3,20,8,2,lemon)
        rect(19,14,4,2,milk)
    elif name=="painter":
        stance(mint,slate);head(16,5,rust)
        oval(10,3,11,4,rose);rect(14,2,2,2,rust)
        line([(8,24),(5,6)],rust,3);rect(3,4,10,4,slate)
        rect(3,4,10,2,mint);rect(6,15,4,3,skin)
        rect(20,18,7,9,navy);rect(21,18,5,3,rose);rect(24,20,2,3,rose)
    elif name=="rider":
        oval(5,14,14,14,navy);oval(7,16,10,10,mint);oval(8,17,8,8,slate)
        rect(8,18,15,3,plum);rect(21,19,3,7,slate);oval(21,23,5,5,navy)
        rect(23,25,1,1,lemon);rect(8,11,3,10,surf);rect(5,10,6,2,surf)
        head(14,4,coal);rect(11,11,7,7,rose)
        line([(14,13),(18,16),(21,15)],rust,2)
        line([(12,21),(17,17)],lemon,2)
    elif name=="chef":
        stance(slate,rust);head(16,5,plum)
        for x,y in [(10,3),(14,2),(18,3)]:oval(x,y,6,5,slate)
        for x,y in [(10,3),(14,2),(18,3)]:oval(x+1,y+1,4,4,milk)
        rect(12,6,10,2,rose);rect(12,13,9,2,rust)
        rect(18,18,10,6,lemon);rect(17,17,12,2,rust);rect(22,15,3,2,rust)
        rect(6,16,3,11,surf)
    elif name=="hiker":
        stance(slate,mint,1);head(17,5,rust,2)
        rect(5,9,8,14,rust);rect(4,9,10,5,lemon);rect(4,16,8,4,rose)
        line([(24,27),(27,11)],slate,2);rect(21,15,7,3,skin)
        line([(12,12),(17,20)],lemon,2)
    else:
        stance(plum,mint);head(16,5,navy,1)
        rect(13,13,8,2,rose)
        line([(24,4),(24,18),(21,18)],slate,2)
        poly([(22,3),(26,3),(29,14),(22,13)],surf)
        rect(22,12,8,2,mint)
        poly([(11,14),(20,14),(22,23),(8,23)],rose)
        rect(12,15,2,8,rust);rect(18,17,8,2,skin)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["rushbell."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["metro","commuter","person",name],
        theme=["modern","urban"], file=f"portable/rushbell/{name}.png",
        preview=f"portable/rushbell/{name}.png", version="0.1.0", style="pixel-art",
        source="source/rushbell.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"rushbell.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Rushbell   /   Subway commuters     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"rushbell-v0.1.0-contact-sheet.png")

"""Draw sixteen bellgear glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/bellgear")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["beacon","hydrant","radio","cylinder","nozzle","alarm","jaws","thermal","hose","axe","boots","fan","extinguisher","hook","helmet","lamp"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    black,inkblue,metal,silver,white,maroon,red,lit,yellow,blue,aqua="#161938","#293453","#53668a","#acbed8","#f4ffff","#922039","#ef353d","#fe7649","#ffc334","#127592","#55efd8"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    if name=="beacon":
        oval(7,6,18,20,blue);rect(7,15,18,9,blue)
        oval(10,7,11,14,aqua);rect(12,9,3,7,white)
        rect(5,22,22,5,metal);rect(6,22,20,1,silver)
        for s in (-1,1):
            line([(16+10*s,10),(16+13*s,6)],yellow)
            rect(3 if s<0 else 26,15,3,2,yellow)
    elif name=="hydrant":
        oval(9,4,14,11,red);rect(9,11,14,16,red)
        rect(18,8,4,18,maroon);rect(7,10,18,3,lit)
        rect(5,15,22,5,maroon)
        for x in [4,25]:rect(x,14,3,8,silver)
        oval(11,14,10,10,lit);oval(13,16,6,6,yellow)
        rect(6,25,20,3,metal);rect(14,3,4,3,silver)
    elif name=="radio":
        rect(10,3,2,10,silver);rect(20,7,4,4,red)
        rect(7,10,18,18,inkblue);rect(9,12,14,7,blue);rect(10,13,12,4,aqua)
        for j in range(3):rect(10,20+j*2,8,1,silver)
        rect(20,20,3,6,yellow);rect(5,14,2,5,lit)
        for j in range(2):line([(15+j*5,4),(17+j*5,6)],aqua)
    elif name=="cylinder":
        oval(8,7,16,20,metal);rect(8,11,16,13,silver)
        rect(11,9,4,15,white);rect(12,5,8,4,inkblue);rect(14,3,10,3,yellow)
        rect(7,13,18,4,yellow);rect(9,23,14,4,blue)
        line([(18,6),(25,6),(27,12),(27,18),(23,21)],lit)
    elif name=="nozzle":
        line([(8,24),(22,10)],inkblue,9)
        line([(7,21),(19,9)],metal,4)
        line([(9,18),(15,24)],red,4)
        line([(16,8),(24,16)],yellow,4)
        line([(17,10),(11,5),(6,11),(12,17)],maroon,3)
        for y in [3,7,11]:line([(22,9),(29 if y==7 else 27,y)],blue,1)
    elif name=="alarm":
        rect(7,4,18,23,maroon);rect(9,5,14,21,red)
        oval(11,7,10,10,lit);oval(13,8,6,6,yellow)
        rect(11,18,10,6,white)
        for i in [19,21]:rect(12,i,8,1,metal)
        line([(4,7),(3,11),(4,15)],blue);line([(27,7),(28,11),(27,15)],blue)
    elif name=="jaws":
        line([(9,25),(19,15)],inkblue,8)
        line([(7,21),(12,26)],yellow,5);line([(13,14),(19,20)],red,5)
        poly([(14,15),(15,8),(23,3),(20,10),(18,16)],metal)
        poly([(17,15),(24,12),(28,8),(26,16),(18,19)],inkblue)
        oval(13,13,7,7,silver);rect(15,15,3,3,maroon)
    elif name=="thermal":
        rect(11,15,9,13,inkblue);rect(12,21,6,5,red)
        rect(4,5,24,15,metal);rect(6,7,20,11,inkblue)
        oval(9,8,14,9,blue);oval(11,9,10,8,red)
        rect(14,11,5,4,yellow);rect(24,10,2,2,lit)
    elif name=="hose":
        oval(4,4,24,24,red);oval(6,6,20,20,yellow)
        line([(10,23),(7,17),(9,11),(15,8),(20,10),(23,15),(20,20),(15,21),(12,18),(12,14),(16,12),(19,16),(16,17)],maroon,2)
        rect(16,23,12,4,yellow);rect(24,21,4,8,silver)
    elif name=="axe":
        line([(6,26),(21,8)],maroon,5);line([(6,26),(21,8)],yellow,2)
        poly([(10,6),(18,6),(22,9),(28,11),(24,20),(19,14),(14,9)],red)
        line([(23,18),(27,11)],silver,3)
        rect(17,7,3,4,lit)
    elif name=="boots":
        for x,y in [(6,5),(13,10)]:
            rect(x,y,10,17,blue);rect(x+2,y+3,6,9,metal)
            rect(x,y+1,10,3,yellow);rect(x,y+11,10,2,lit)
            rect(x,y+14,15,4,silver);rect(x,y+16,15,2,yellow)
    elif name=="fan":
        line([(4,27),(8,14),(24,14),(28,27),(4,27)],red,2)
        oval(5,4,22,22,silver);oval(7,6,18,18,inkblue)
        for x,y in [(12,6),(16,15),(7,15)]:oval(x,y,8,8,blue)
        oval(13,12,6,6,yellow)
    elif name=="extinguisher":
        rect(9,10,12,17,maroon);oval(9,7,12,9,red)
        rect(10,12,9,13,red);rect(11,14,7,7,white)
        rect(12,16,5,3,maroon)
        rect(13,4,4,6,inkblue);rect(8,4,15,2,metal)
        line([(17,7),(24,9),(25,15)],black)
        poly([(24,14),(26,14),(28,22),(22,22)],metal)
    elif name=="hook":
        line([(6,26),(23,9)],maroon,5)
        line([(9,22),(21,10)],yellow,3)
        poly([(14,9),(21,3),(28,4),(26,12),(21,16),(23,9)],metal)
        line([(17,8),(22,5),(26,5)],silver)
    elif name=="helmet":
        oval(6,6,19,17,maroon);oval(8,5,16,14,red)
        rect(14,4,4,12,lit)
        rect(4,16,24,3,yellow)
        poly([(7,19),(24,19),(22,25),(17,27),(9,24)],blue)
        rect(12,20,4,4,aqua);rect(15,11,4,4,yellow)
    else:
        rect(7,8,18,16,inkblue);rect(5,10,22,12,metal)
        rect(12,6,8,4,red);rect(11,22,10,4,red)
        oval(9,9,14,14,blue);oval(11,11,10,10,aqua)
        rect(13,12,3,5,white);rect(3,14,4,4,red);rect(25,14,4,4,red)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["bellgear."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["fire","rescue","equipment",name],
        theme=["modern","urban"], file=f"portable/bellgear/{name}.png",
        preview=f"portable/bellgear/{name}.png", version="0.1.0", style="pixel-art",
        source="source/bellgear.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"bellgear.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Bellgear   /   Rescue gear     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"bellgear-v0.1.0-contact-sheet.png")

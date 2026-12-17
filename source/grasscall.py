"""Draw sixteen grasscall sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/grasscall")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["elephant","giraffe","rhino","zebra","lion","buffalo","warthog","oryx","ostrich","vulture","secretary","meerkat","pangolin","porcupine","hyena","fox"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    tawny,sun,tusk,red,rust,tan,iron,black,coal,cream,gray,sky="#d27d38","#ffbd47","#fff4ca","#ae4134","#733a35","#c99765","#624957","#261e35","#403448","#f2d29a","#988087","#71b3b4"
    def l(p,c,w=2):draw.line(p,c,width=w)
    def eyes(x,y):rect(x,y,2,2,black)
    def legs(xs,y,c):
        for x in xs:
            rect(x,y,2,27-y,c)
            rect(x-1,25,3,2,coal)
    def tail(x,y,c):
        l([(x,y),(x+3,y+3),(x+3,y+7)],c)
        rect(x+2,y+6,3,3,coal)
    if name=="elephant":
        legs([10,14,20,24],17,iron)
        oval(8,8,19,14,gray);oval(5,9,11,11,gray)
        oval(10,9,8,10,iron);eyes(7,13)
        l([(6,16),(5,24),(3,24),(3,21)],gray,2)
        l([(11,17),(9,20),(6,20),(4,18)],tusk,1)
        tail(25,11,iron)
    elif name=="giraffe":
        legs([10,13,21,23],18,tawny)
        oval(9,13,16,8,sun);tail(24,14,tawny)
        l([(12,16),(9,6)],sun,5)
        rect(4,5,8,4,sun);rect(7,3,1,3,rust);rect(10,3,1,3,rust)
        rect(4,7,3,2,tan);eyes(8,6)
        for x,y in [(10,10),(12,14),(16,17),(21,15),(10,18)]:rect(x,y,3,2,rust)
    elif name=="rhino":
        legs([11,15,20,24],19,iron)
        oval(9,10,18,13,gray);oval(4,14,12,9,iron)
        poly([(7,17),(3,10),(3,18)],tusk)
        poly([(10,15),(8,11),(7,16)],cream)
        eyes(10,16);rect(12,11,2,5,iron)
        l([(19,12),(17,15),(17,21)],iron,1)
    elif name=="zebra":
        legs([10,14,20,23],18,cream);tail(23,14,black)
        oval(8,13,17,8,tusk);l([(11,16),(8,9)],cream,5)
        l([(13,14),(10,8),(7,8)],coal,3)
        poly([(8,8),(12,13),(4,16),(3,13)],tusk)
        rect(3,13,4,3,coal);eyes(7,10)
        for x in (10,14,18,22):l([(x,14),(x+2,17),(x+1,20)],coal)
    elif name=="lion":
        legs([11,15,20,23],18,tawny)
        oval(9,13,16,8,sun);tail(23,14,tawny)
        oval(3,8,14,15,rust);oval(4,10,9,10,red)
        oval(5,11,7,7,sun);rect(3,15,6,4,cream)
        rect(3,15,3,2,black);eyes(6,12);rect(6,12,1,1,tusk)
    elif name=="buffalo":
        legs([10,14,20,23],18,coal)
        oval(9,10,17,12,iron);tail(24,12,black)
        oval(4,12,11,10,coal)
        l([(3,8),(4,12),(9,11),(14,13),(17,9)],tan)
        eyes(7,14);rect(4,18,7,3,gray);rect(6,18,1,2,black)
    elif name=="warthog":
        legs([10,20],20,rust)
        oval(8,15,17,9,tan);oval(5,16,9,8,rust)
        rect(3,20,5,4,red);eyes(8,17)
        l([(8,21),(6,20),(5,17)],tusk)
        l([(11,12),(16,14),(19,15)],coal,3)
        l([(23,17),(26,10),(28,9)],rust,1)
    elif name=="oryx":
        legs([11,14,20,22],18,tan)
        oval(9,14,15,6,cream);l([(12,17),(8,11)],tan,4)
        oval(4,10,7,5,tusk)
        for x in (8,11):l([(x,11),(x+10,3)],black,1)
        rect(6,11,2,4,black);rect(4,13,3,2,rust);rect(7,11,1,1,sun);rect(12,18,9,2,coal);tail(23,14,coal)
    elif name=="ostrich":
        legs([15,19],18,tan)
        oval(9,11,17,10,black);oval(12,14,10,6,iron);poly([(21,14),(27,10),(26,15),(22,17)],cream)
        l([(12,16),(8,13),(9,6)],tan,3)
        oval(6,4,6,5,cream);rect(3,6,5,2,tawny);eyes(8,5)
    elif name=="vulture":
        legs([13,18],21,tawny)
        poly([(9,10),(17,9),(27,24),(14,22),(10,19)],coal)
        oval(11,11,11,11,rust);oval(7,9,10,5,cream);oval(6,5,7,7,red)
        poly([(7,8),(3,9),(3,13),(5,11),(8,11)],sun);eyes(8,7)
    elif name=="secretary":
        legs([13,17],15,red)
        poly([(9,10),(16,9),(28,21),(19,18),(10,15)],gray)
        l([(16,13),(25,22)],coal,3)
        l([(11,13),(8,7)],tusk,3);oval(6,5,7,5,tusk)
        for i in range(3):l([(11,6),(16+i,3+i*2)],iron,1)
        rect(3,7,6,2,tawny);eyes(8,6)
    elif name=="meerkat":
        oval(10,11,9,16,tawny);oval(9,6,11,9,tan)
        oval(10,8,6,4,rust);eyes(11,9);rect(7,11,5,2,cream)
        rect(11,15,4,10,cream);l([(16,15),(14,19),(11,17)],rust)
        l([(17,23),(24,26),(28,24)],tawny)
    elif name=="pangolin":
        legs([9,17],21,rust)
        poly([(3,23),(9,15),(17,15),(28,26),(17,23)],tan)
        for i in range(4):
            oval(7+i*3,12+abs(1-i)*2,8,9,rust)
            oval(7+i*3,12+abs(1-i)*2,6,7,tan)
        eyes(6,20)
        for x in (10,14,18):l([(x,17),(x+2,19),(x+3,17)],rust,1)
    elif name=="porcupine":
        legs([9,20],22,black)
        for i in range(8):
            l([(11,20),(11+2*i,6+i)],coal,3)
            l([(11+2*i,6+i),(11+2*i,9+i)],cream)
        oval(5,15,20,10,iron);rect(3,20,5,3,black);eyes(7,18);rect(7,18,1,1,tusk)
    elif name=="hyena":
        legs([10,13,21,23],20,rust)
        poly([(8,11),(15,11),(25,17),(24,22),(10,20)],tan)
        l([(9,10),(15,10),(22,14)],rust)
        oval(4,11,9,8,tawny);rect(3,15,6,4,coal);eyes(7,13)
        oval(6,8,4,5,rust);tail(24,16,rust)
        for i in range(4):rect(12+3*i,15+2*(i%2),2,2,rust)
    else:
        legs([10,21],20,coal)
        oval(8,16,15,7,rust)
        l([(21,20),(25,16),(27,9)],iron,4)
        oval(4,10,10,11,tawny)
        for x in (4,10):
            oval(x,5,6,9,coal);oval(x+1,6,4,6,red)
        rect(4,15,9,3,black);rect(6,16,2,1,tusk)
        rect(3,18,6,2,coal)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["grasscall."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["grassland","wildlife","animal",name],
        theme=["savanna","nature"], file=f"portable/grasscall/{name}.png",
        preview=f"portable/grasscall/{name}.png", version="0.1.0", style="pixel-art",
        source="source/grasscall.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"grasscall.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Grasscall   /   Savanna wildlife     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"grasscall-v0.1.0-contact-sheet.png")

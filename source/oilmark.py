"""Draw sixteen oilmark sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/oilmark")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["gnarl","twig","stump","wall","sheet","pole","hamper","steps","runner","press","mats","vat","jar","bottle","filter","sign"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    soil,bark,branch,hay,sand,sun,iron,grey,terracotta,clay,leaf,green,moss,oil="#392435","#6a3831","#995033","#dc9349","#f4c782","#fff0b9","#444459","#9a9290","#a93929","#e06234","#bbcb77","#829345","#2e563c","#eeca24"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def fruit(x,y,r):
        oval(x-r,y-r,2*r+1,2*r+1,moss)
        oval(x-r,y-r,2*r,2*r-2,green)
        rect(x-2,y-r,3,2,leaf)
        rect(x+1,y,2,2,soil)
    def stone(x,y,w,h):
        rect(x,y,w,h,iron)
        rect(x+1,y,w-2,h-1,grey)
        rect(x+1,y,w-3,1,sand)
    if name in ["gnarl","stump","twig"]:
        if name=="gnarl":
            poly([(8,27),(14,20),(9,11),(14,12),(18,17),(22,10),(21,19),(18,22),(22,27)],bark)
            line([(11,26),(17,20),(14,16)],branch)
            for x,y,r in [(8,12,5),(22,11,6),(15,8,6),(18,13,4)]:fruit(x,y,r)
        if name=="twig":
            rect(11,8,2,20,hay)
            line([(16,27),(16,14),(20,8)],bark)
            rect(11,17,7,2,clay)
            for x,y in [(19,14),(13,10),(21,7)]:fruit(x,y,3)
            oval(11,23,11,5,branch)
        if name=="stump":
            poly([(7,27),(12,21),(10,14),(21,14),(19,23),(25,27)],bark)
            oval(9,12,13,6,branch)
            oval(10,12,11,4,sand)
            rect(13,13,6,2,hay)
            line([(18,21),(24,12)],green)
            fruit(24,10,4)
    elif name=="wall":
        for j in range(3):
            for k in range(3):
                stone(4+k*7+j%2*2,22-6*j,7,6)
        rect(3,8,26,3,sand)
        for x in [4,7,8,24]:rect(x,9,2,x%5+2,green)
    elif name=="sheet":
        poly([(3,27),(7,14),(23,14),(28,27)],sand)
        for x in [8,22]:line([(x,14),(x-2 if x<10 else x+2,27)],terracotta)
        for x,y in [(12,22),(16,18),(18,23),(13,17),(20,20)]:rect(x,y,2,2,moss)
    elif name=="pole":
        line([(6,27),(21,8)],bark,3)
        line([(16,6),(26,14)],hay,3)
        for i in range(4):line([(16+3*i,6+2*i),(19+3*i,3+2*i)],branch,1)
    elif name=="hamper":
        oval(7,6,18,19,bark)
        oval(9,8,14,16,sand)
        for x in (10,15,21):fruit(x,15,4)
        poly([(4,15),(27,15),(23,27),(8,27)],branch)
        for j in range(3):rect(6+j,16+4*j,20-2*j,2,hay)
    elif name=="steps":
        for j in range(4):stone(3+5*j,23-5*j,6,5+5*j)
        rect(23,8,5,20,bark)
        rect(22,5,7,4,hay)
    elif name=="runner":
        oval(3,17,26,11,iron)
        oval(3,15,26,10,grey)
        oval(6,17,20,6,green)
        rect(10,5,3,15,bark)
        oval(13,7,12,14,iron)
        oval(13,7,9,13,grey)
        rect(14,10,2,6,sand)
        rect(9,13,20,3,branch)
    elif name=="press":
        stone(3,24,26,4)
        for x in [5,23]:rect(x,6,4,19,bark)
        rect(3,6,26,4,branch)
        rect(14,2,4,14,bark)
        rect(8,3,16,2,hay)
        rect(9,15,14,3,soil)
        for y in (18,20,22):rect(10,y,12,2,branch);rect(11,y,10,1,sand)
    elif name=="mats":
        for j in range(5):
            x=6+j%2
            oval(x,21-j*3,19,7,bark)
            oval(x,21-j*3,19,5,hay)
        oval(12,10,6,3,bark)
    elif name=="vat":
        rect(6,11,20,17,terracotta)
        oval(5,6,22,10,clay)
        oval(7,8,18,6,oil)
        rect(8,16,3,10,clay)
        rect(14,20,7,4,bark)
        rect(16,18,2,7,sand)
    elif name=="jar":
        for x in (6,18):
            oval(x,10,8,10,terracotta)
            oval(x+2,12,4,6,sand)
        oval(9,11,14,17,terracotta)
        rect(13,6,6,8,terracotta)
        rect(11,6,10,3,clay)
        rect(14,4,4,2,hay)
        rect(11,15,2,6,clay)
        rect(9,17,14,2,sand)
    elif name=="bottle":
        rect(13,8,6,13,moss)
        rect(12,6,8,3,branch)
        oval(9,13,14,14,green)
        rect(9,18,14,10,moss)
        rect(11,17,10,9,oil)
        rect(12,16,2,6,sun)
    elif name=="filter":
        for x in [5,24]:rect(x,10,3,18,bark)
        rect(5,11,21,3,branch)
        poly([(7,6),(24,6),(17,16),(17,19),(14,19),(14,16)],grey)
        oval(7,4,18,5,iron)
        oval(10,21,12,7,clay)
        rect(13,21,6,2,oil)
    else:
        rect(13,7,4,21,bark)
        rect(6,7,20,15,branch)
        rect(7,8,18,12,sand)
        line([(11,17),(20,10)],green)
        oval(10,10,5,5,moss)
        oval(16,14,5,5,soil)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["oilmark."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["olive","orchard","mill",name],
        theme=["rural","farm"], file=f"portable/oilmark/{name}.png",
        preview=f"portable/oilmark/{name}.png", version="0.1.0", style="pixel-art",
        source="source/oilmark.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"oilmark.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Oilmark   /   Olive harvest     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"oilmark-v0.1.0-contact-sheet.png")

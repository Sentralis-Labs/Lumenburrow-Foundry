"""Draw sixteen grovebag glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/grovebag")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["wingseed","burr","poppy","cone","morel","shelf","flute","puffballs","birch","resin","kindling","lichen","sloe","hips","fern","truffle"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    sap,oak,cream,cedar,leaf,sage,lime,ruby,rose,mist,plum,apricot="#714036","#a9562c","#ffe4a2","#492c39","#29705b","#76a748","#c0da56","#ae3650","#f37c62","#8ad7ad","#675295","#f8a347"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def dot(x,y,r,c):
        oval(x-r,y-r,2*r+1,r*2+1,c)
    def blade(x,y,u,v,c):
        poly([(x,y),(x+(u-x)//2-3,y+(v-y)//2),(u,v),(x+(u-x)//2+3,y+(v-y)//2)],c)
    if name=="wingseed":
        poly([(15,22),(5,18),(3,8),(9,5),(17,21)],sage)
        poly([(16,22),(20,6),(26,4),(29,10),(23,20)],lime)
        line([(7,10),(15,23),(25,9)],leaf)
        dot(14,23,4,oak);dot(20,22,3,sap);dot(13,22,1,cream)
    elif name=="burr":
        for x,y in [(4,16),(26,9),(16,3),(11,27),(5,7),(26,22),(23,28)]:
            line([(16,15),(x,y)],sage,3)
        dot(15,16,10,leaf);dot(15,16,8,sage);dot(18,15,6,sap);dot(17,14,4,oak);dot(19,13,1,apricot)
    elif name=="poppy":
        line([(14,27),(16,14)],leaf,3)
        blade(15,25,25,16,sage)
        oval(9,6,15,13,oak);rect(12,7,4,10,apricot)
        oval(8,4,17,7,sap)
        for x in (12,16,20):
            dot(x,7,1,cream)
    elif name=="cone":
        oval(8,4,16,24,sap)
        for i in range(4):
            for j in range(2+i%2):
                x=12+7*j-3*(i%2)
                poly([(x-3,9+4*i),(x+3,9+4*i),(x,14+4*i)],oak)
                rect(x-2,9+4*i,5,2,apricot)
        blade(16,8,6,3,sage)
    elif name=="morel":
        poly([(12,16),(20,16),(23,27),(10,27)],oak)
        rect(14,16,5,10,cream)
        oval(8,3,16,19,apricot)
        for x,y in [(14,7),(19,10),(12,13),(17,16),(21,15),(12,18)]:
            oval(x-2,y-2,4,5,sap)
    elif name=="shelf":
        line([(9,26),(18,7)],cedar,8)
        for x,y in [(6,8),(12,13),(4,18)]:
            oval(x,y,16,9,oak);oval(x,y,16,6,apricot);rect(x+5,y+1,6,2,ruby)
    elif name=="flute":
        poly([(12,26),(10,15),(4,8),(27,9),(19,16),(20,27)],oak)
        poly([(14,25),(12,14),(23,10),(17,16),(17,25)],gold)
        oval(3,4,25,11,apricot);oval(7,6,17,6,oak);oval(10,6,11,4,sap)
    elif name=="puffballs":
        for x,y,r in [(15,11,8),(9,20,6),(21,20,7)]:
            dot(x,y,r,sap);dot(x,y,r-1,cream)
            dot(x-1,y-3,2,oak);dot(x+2,y,1,apricot)
    elif name=="birch":
        poly([(7,5),(23,5),(26,27),(9,27)],cream)
        oval(6,3,18,8,oak);oval(10,5,12,4,cedar)
        for x,y in [(8,12),(18,15),(10,19),(19,23)]:
            rect(x,y,6,2,sap)
        line([(9,17),(14,14)],mist)
    elif name=="resin":
        poly([(4,22),(7,10),(13,12),(19,3),(24,17),(29,20),(23,27),(10,28)],oak)
        poly([(8,21),(18,6),(20,19),(15,25)],gold);dot(15,15,2,cream);dot(24,21,2,apricot)
    elif name=="kindling":
        for i in range(4):
            x=4+4*i
            line([(x,24),(x+10,7)],oak if i%2 else sap,3);dot(x,24,1,apricot)
        line([(8,12),(23,19)],cream,3);rect(13,13,5,5,sage)
    elif name=="lichen":
        poly([(3,24),(8,13),(21,11),(28,19),(26,26),(10,28)],plum)
        for x,y in [(9,16),(13,11),(18,14),(23,13),(17,19)]:
            dot(x,y,5,leaf);dot(x,y-1,4,mist);dot(x-1,y,2,sage)
    elif name=="sloe":
        line([(7,26),(17,10),(24,5)],sap,3)
        blade(17,11,4,4,sage);blade(17,11,26,8,leaf)
        for x,y in [(10,16),(21,15),(17,22)]:
            dot(x,y,5,cedar);dot(x,y-1,4,plum);dot(x-1,y-3,1,mist)
    elif name=="hips":
        line([(7,25),(14,10),(24,6)],oak)
        blade(14,12,4,6,sage)
        for x,y in [(10,20),(17,14),(23,21)]:
            rect(x-2,y-7,5,4,leaf);oval(x-4,y-5,9,12,ruby)
            oval(x-3,y-4,5,8,rose);rect(x-1,y-2,2,3,cream)
    elif name=="fern":
        line([(9,27),(16,17),(18,6)],leaf,3)
        for j in range(3):
            x,y=11+j*2,24-5*j
            blade(x,y,4+j*2,y-8,sage);blade(x,y,24+j*2,y-8,leaf)
        dot(18,7,5,sage);dot(19,8,3,leaf);dot(18,8,1,lime)
    elif name=="truffle":
        oval(4,11,23,16,cedar);dot(17,12,8,sap);dot(11,17,7,sap)
        for x,y in [(10,14),(18,8),(21,14),(16,17),(11,21),(20,22)]:
            dot(x,y,2,oak);rect(x-1,y-1,2,1,apricot)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["grovebag."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["forest","foraging","inventory",name],
        theme=["woodland","fantasy"], file=f"portable/grovebag/{name}.png",
        preview=f"portable/grovebag/{name}.png", version="0.1.0", style="pixel-art",
        source="source/grovebag.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"grovebag.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Grovebag   /   Forest finds     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"grovebag-v0.1.0-contact-sheet.png")

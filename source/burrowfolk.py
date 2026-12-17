"""Draw eight burrowfolk glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/burrowfolk")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (256, 32))
records = {}
for i, name in enumerate(["baker","smith","farmer","sage","ranger","scribe","bard","guard"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    skin = ["#df8c69","#975547","#ffb77d","#be714d","#f7b177","#f6a367","#c57958","#834439"][i]
    hair = [wood,ink,"#873432","#352543","#e8653f","#e8d7ae",ink,"#584347"][i]
    tunic = [teal,red,"#799142","#744697","#55876c",teal,red,"#42629b"][i]
    boots = "#874448"
    silver = "#b2d4ce"
    rect(10,23,5,6,shadow); rect(17,23,5,6,shadow)
    rect(9,27,6,3,boots); rect(17,27,6,3,boots)
    rect(9,27,4,1,wood); rect(19,27,4,1,wood)
    if name in ("baker","sage","bard"):
        poly([(11,14),(21,14),(24,26),(8,26)],ink)
        poly([(12,15),(20,15),(22,25),(10,25)],tunic)
        rect(12,23,8,2,gold)
    else:
        rect(10,14,12,11,ink); rect(11,14,10,10,tunic)
        rect(11,21,10,2,boots); rect(15,21,3,2,gold)
    for x in (7,21):
        rect(x,16,4,6,tunic); rect(x,20,4,3,skin)
    rect(10,7,12,9,hair); rect(11,9,10,7,skin)
    rect(10,11,12,2,skin); rect(13,11,2,3,ink); rect(18,11,2,3,ink)
    rect(15,15,2,1,boots)
    if name=="baker":
        for x,y in ((9,5),(13,2),(17,5)): oval(x-1,max(2,y-1),9,8,wood)
        for x,y in ((9,5),(13,2),(17,5)): oval(x,y,7,7,light)
        rect(14,2,5,1,wood); rect(11,8,10,2,silver)
        rect(13,17,6,5,light); rect(11,21,10,5,light)
        oval(3,14,9,7,wood); oval(3,13,9,6,gold)
        rect(5,14,1,2,light); rect(8,14,1,2,light)
    elif name=="smith":
        rect(9,6,14,4,boots); rect(11,4,9,4,boots)
        rect(9,8,14,2,red); rect(21,9,4,3,red)
        rect(11,17,10,8,boots); rect(11,24,10,1,gold); rect(13,18,5,2,wood)
        rect(20,19,4,4,silver); rect(6,11,2,14,wood)
        rect(3,9,9,5,shadow); rect(3,9,7,2,silver)
        rect(5,20,4,3,skin)
    elif name=="farmer":
        rect(11,5,10,4,gold); rect(13,3,6,3,gold)
        rect(10,7,12,2,wood); rect(6,9,20,2,gold)
        rect(14,17,4,3,light)
        rect(24,5,2,24,wood)
        for x in (22,25,28):rect(x,4,1,7,silver)
        rect(22,10,7,2,silver); rect(23,19,4,3,skin)
    elif name=="sage":
        poly([(7,10),(16,2),(24,10),(17,8)],tunic)
        rect(7,9,18,2,tunic); rect(9,8,14,1,gold)
        rect(8,11,3,7,hair); rect(21,11,3,7,hair)
        rect(5,9,2,20,wood); oval(3,5,6,7,teal); rect(5,6,2,4,sky)
        rect(13,17,6,2,sky); rect(15,19,2,3,gold)
    elif name=="ranger":
        poly([(8,10),(9,6),(18,3),(23,7),(24,10)],teal)
        rect(9,9,13,2,teal); rect(8,11,3,8,hair)
        draw.line([(10,9),(7,3)],wood,width=2)
        draw.line([(10,15),(20,23)],wood,width=3)
        draw.line([(23,10),(28,17),(28,21),(23,28)],gold,width=2)
        rect(23,11,1,17,boots)
    elif name=="scribe":
        oval(7,3,17,9,boots); oval(8,4,15,7,hair); rect(11,7,10,2,shadow)
        rect(11,11,10,1,boots)
        for x in (11,17):
            rect(x,11,5,4,boots); rect(x+1,12,3,2,sky)
        rect(11,16,10,3,light); rect(15,18,2,3,light)
        rect(4,16,9,10,red); rect(6,17,7,7,light); rect(5,19,2,3,skin)
        rect(24,12,1,12,wood); poly([(24,19),(24,13),(29,8),(28,14)],teal)
    elif name=="bard":
        oval(8,5,16,6,red); rect(9,9,14,2,wood)
        draw.line([(19,8),(25,3)],sky,width=3)
        rect(10,12,2,5,hair); rect(20,12,2,5,hair)
        draw.line([(12,23),(26,13)],wood,width=4)
        oval(7,18,12,10,gold); oval(11,20,5,5,boots)
        draw.line([(10,24),(27,12)],light)
        rect(24,11,4,4,gold)
    elif name=="guard":
        oval(9,4,14,12,shadow); oval(11,7,10,9,skin)
        rect(9,8,14,3,silver); rect(15,4,2,6,gold)
        rect(12,11,8,3,shadow); rect(14,12,4,1,gold)
        rect(23,7,2,23,wood); poly([(21,9),(24,2),(27,9)],silver)
        poly([(4,16),(15,16),(14,24),(9,28),(4,24)],gold)
        poly([(6,18),(13,18),(12,23),(9,26),(6,23)],teal)
        rect(9,19,2,5,sky)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["burrowfolk."+name] = dict(
        name=name.title(), description=f"Pixel-art {name} villager",
        region=[32*i,0,32,32], anchor=[16,30], dimensions_px=[32,32],
        category="character", subcategory=name, tags=["village","npc","character",name],
        theme=["medieval","travel"], file=f"portable/burrowfolk/{name}.png",
        preview=f"portable/burrowfolk/{name}.png", version="0.1.0", style="pixel-art",
        source="source/burrowfolk.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"burrowfolk.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,550),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Burrowfolk   /   Villagers     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"burrowfolk-v0.1.0-contact-sheet.png")

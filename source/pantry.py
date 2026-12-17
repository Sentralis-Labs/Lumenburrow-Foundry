"""Draw sixteen pantry glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pantry")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["pear","grapes","carrot","onion","pumpkin","turnip","leek","mushroom","cheese","pretzel","pie","egg","honey","jam","milk","cider"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    honey = "#e77834"
    leaf, lime, purple, cream, pink = "#508645","#b5cb62","#7b487e","#ffe5a0","#fb9c78"
    def berry(x,y,r,c):
        oval(x-r,y-r,2*r+1,2*r+1,ink)
        oval(x-r+1,y-r+1,2*r-1,2*r-1,c)
        rect(x-r+2,y-r+2,2,2,cream)
    def stem(x,y):
        rect(x,y,2,6,ink)
        poly([(x+1,y+3),(x+4,y),(x+9,y),(x+6,y+4),(x+1,y+5)],leaf)
        rect(x+4,y+1,4,1,lime)
    if name=="pear":
        stem(15,3)
        oval(10,8,12,13,ink); oval(6,14,20,15,ink)
        oval(11,9,10,13,lime); oval(7,15,18,13,lime)
        rect(10,17,3,5,light); rect(13,11,2,4,cream)
        rect(13,25,7,2,gold)
    elif name=="grapes":
        stem(14,3)
        for x,y in [(15,24),(11,18),(19,18),(8,12),(23,12),(15,11),(15,16)]:
            berry(x,y,4,purple)
    elif name=="carrot":
        for pts in [[(17,14),(16,4),(20,3),(21,12)],[(18,12),(26,3),(28,6),(22,14)],[(18,13),(28,10),(28,15)]]:
            poly(pts,leaf)
        poly([(3,28),(12,11),(18,9),(23,14),(21,19)],ink)
        poly([(5,26),(13,12),(18,10),(22,15),(20,18)],honey)
        draw.line((9,20,15,12),gold,2); rect(12,15,4,1,wood);rect(13,20,4,1,wood)
    elif name=="onion":
        oval(5,10,22,18,ink); poly([(8,13),(14,6),(15,3),(19,6),(24,14)],ink)
        oval(7,11,18,15,gold); poly([(10,13),(16,6),(21,14)],gold)
        draw.line((15,9,11,15,11,21,14,24),cream,2)
        draw.line((18,11,21,16,21,21,18,25),wood,2)
        rect(13,27,6,2,wood)
    elif name=="pumpkin":
        stem(14,5)
        for x,y,w,h,c in [(3,11,26,15,wood),(7,9,18,19,honey),(11,9,10,19,gold)]:
            oval(x,y,w,h,ink);oval(x+1,y+1,w-2,h-2,c)
        rect(14,12,2,5,cream)
    elif name=="turnip":
        for dx in (-6,0,6):
            draw.line((16,14,16+dx,5+abs(dx)//2),leaf,4)
            rect(15+dx,4+abs(dx)//2,3,4,lime)
        poly([(6,14),(26,14),(24,21),(16,29),(9,21)],ink)
        poly([(8,15),(24,15),(22,20),(16,27),(10,20)],light)
        oval(6,10,21,10,ink);oval(7,11,19,8,purple); rect(9,13,7,2,pink)
    elif name=="leek":
        for dx,dy,c in [(-5,0,teal),(1,-2,leaf),(4,4,lime)]:
            draw.line((14,17,22+dx,6+dy),ink,6)
            draw.line((14,17,22+dx,6+dy),c,4)
        draw.line((6,25,15,16),ink,6)
        draw.line((6,26,15,16),light,5)
        draw.line((11,16,16,21),wood,2)
    elif name=="mushroom":
        oval(10,11,13,18,ink);oval(11,12,11,15,light)
        oval(4,5,24,16,ink);oval(5,6,22,13,wood)
        oval(8,7,14,8,honey);rect(11,8,5,2,cream)
        rect(8,17,16,2,gold)
    elif name=="cheese":
        poly([(3,16),(22,5),(28,12),(28,24),(3,26)],ink)
        poly([(5,17),(22,7),(26,12),(25,23),(5,24)],gold)
        poly([(5,16),(22,7),(26,13)],light)
        for x,y,r in [(8,20,3),(16,17,4),(22,20,3),(20,10,2)]: oval(x,y,r,r,wood)
    elif name=="pretzel":
        for c,w in [(ink,7),(honey,4)]:
            draw.line([(8,25),(24,15),(24,10),(20,7),(16,10),(11,7),(6,10),(6,15),(24,25)],c,w,joint="curve")
            draw.line((7,23,24,23),c,w)
        for x,y in [(7,12),(11,9),(21,11),(16,21),(12,17)]:rect(x,y,2,2,cream)
    elif name=="pie":
        oval(3,11,26,16,ink);oval(5,12,22,13,wood)
        oval(3,7,26,15,ink);oval(4,8,24,12,gold);oval(7,9,18,10,red)
        for x in (8,13,18):
            draw.line((x,16,x+5,10),cream,2);draw.line((x,10,x+5,17),gold,2)
    elif name=="egg":
        oval(4,10,24,17,ink);oval(5,11,22,15,cream)
        oval(8,5,17,20,ink);oval(9,6,15,18,"#fff6da")
        berry(16,16,6,gold)
    elif name=="honey":
        oval(5,10,22,18,ink);oval(6,11,20,15,wood)
        rect(8,7,16,7,ink);rect(10,9,12,6,gold)
        rect(7,6,18,4,ink);rect(9,7,14,2,cream)
        for x,h in [(9,9),(13,5),(18,13)]:rect(x,11,3,h,gold)
        rect(10,11,12,2,light)
    elif name=="jam":
        rect(7,8,18,20,ink);rect(9,10,14,16,red)
        rect(6,5,20,7,ink);rect(7,6,18,5,light)
        for x in (8,14,20):rect(x,6,3,5,pink)
        rect(10,15,12,8,cream);oval(13,16,6,6,purple);rect(18,15,3,2,leaf)
    elif name=="milk":
        poly([(11,4),(20,4),(20,11),(25,16),(25,28),(7,28),(7,16),(11,11)],ink)
        poly([(13,6),(18,6),(18,12),(23,17),(23,26),(9,26),(9,17),(13,12)],light)
        rect(10,4,12,4,ink);rect(11,5,10,2,red)
        rect(9,17,14,5,teal);rect(11,14,2,10,"#ffffff")
    else:
        oval(16,11,13,14,ink);oval(18,13,9,10,gold);oval(20,15,5,6,ink)
        rect(4,9,18,19,ink);rect(6,10,14,16,honey)
        rect(9,12,2,13,gold);rect(15,12,2,13,wood)
        for x,y in [(5,6),(11,4),(15,7)]:oval(x,y,8,7,cream)
        rect(5,10,15,3,light)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["pantry."+name] = dict(
        name=name.title(), description=f"Pixel-art {name} provision",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["food","inventory","provision",name],
        theme=["medieval","travel"], file=f"portable/pantry/{name}.png",
        preview=f"portable/pantry/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pantry.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"pantry.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Pantry Row   /   Provisions     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pantry-v0.1.0-contact-sheet.png")

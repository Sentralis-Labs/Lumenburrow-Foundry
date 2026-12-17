"""Draw sixteen storecell glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/storecell")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["slices","braid","spices","vinegar","pickle","jerky","butter","kraut","ham","saltfish","rusks","chestnuts","mead","oats","tallow","juniper"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    umber,claret,brick,clay,toast,wheat,cream,leaf,pine,slate,ice,rose="#663345","#982d4c","#cd4b37","#a75531","#da8542","#ffc971","#fff0c8","#94b455","#2d6863","#4e4265","#8ed3ba","#f58d70"
    def d(x,y,r,c):
        oval(x-r,y-r,2*r+1,2*r+1,c)
    def ln(p,c,w=2):
        draw.line(p,c,width=w)
    if name=="slices":
        for i in range(3):
            x,y=9+6*i,11+4*i
            d(x,y,6,clay);d(x,y-1,5,wheat)
            oval(x-3,y-7,7,6,wheat);d(x,y,2,toast)
            rect(x-1,y-1,2,2,umber)
    elif name=="braid":
        ln([(15,4),(18,14),(15,24)],leaf,4)
        for i in range(5):
            x=10+10*(i%2)
            y=9+i*4
            oval(x-5,y-4,11,9,clay);oval(x-4,y-3,8,6,toast)
            rect(x-1,y-5,3,3,wheat);rect(x-2,y-2,2,3,cream)
    elif name=="spices":
        poly([(7,5),(24,5),(21,11),(27,21),(24,27),(7,27),(4,19),(11,11)],clay)
        rect(9,9,14,4,wheat);oval(7,14,18,11,toast)
        for x,y in [(11,20),(18,17),(20,22)]:
            d(x,y,2,umber)
    elif name=="vinegar":
        oval(14,8,14,13,clay);oval(16,10,10,9,ink)
        rect(11,5,7,12,pine);rect(12,3,5,4,toast)
        oval(5,12,19,16,pine);rect(6,18,17,6,ice)
        poly([(11,20),(15,17),(20,20),(15,24)],brick)
    elif name=="pickle":
        oval(5,7,22,21,clay);rect(7,8,18,5,umber)
        rect(5,7,22,3,toast);rect(8,5,16,2,leaf)
        for x in (11,16,21):
            poly([(x-2,17),(x,15),(x+2,17),(x,22)],cream)
    elif name=="jerky":
        for i in range(3):
            x=5+i*7
            poly([(x,6+i),(x+6,4+i),(x+5,23),(x+1,27)],claret)
            ln([(x+2,8),(x+4,14),(x+2,21)],rose)
        rect(4,12,23,3,wheat)
    elif name=="butter":
        poly([(3,14),(10,9),(28,13),(23,23),(4,21)],ice)
        rect(6,12,15,9,toast);rect(6,10,15,7,wheat)
        draw.line([(5,10),(10,6),(25,6),(26,16)],clay,2)
        poly([(6,10),(11,7),(25,7),(21,11)],cream)
        poly([(21,11),(25,7),(25,16),(21,21)],gold)
        rect(3,22,25,3,pine)
    elif name=="kraut":
        rect(6,12,20,14,brick);rect(8,23,16,5,claret)
        for x in (10,15,20):
            d(x,12,5,leaf);d(x,11,3,cream)
        rect(4,14,24,4,clay);rect(6,18,20,2,wheat)
    elif name=="ham":
        ln([(10,18),(24,7)],cream,5);d(23,6,3,cream);d(26,9,3,cream)
        oval(4,9,19,18,claret);oval(4,13,16,13,rose);d(10,19,3,cream)
    elif name=="saltfish":
        poly([(16,8),(5,5),(9,22),(16,28),(23,22),(27,5)],slate)
        for s in (-1,1):
            poly([(16,11),(16+9*s,7),(16+5*s,21),(16,25)],cream)
            for y in (13,16,19):
                ln([(16,y+2),(16+6*s,y)],toast,1)
        rect(15,9,3,17,brick)
    elif name=="rusks":
        for i in range(3):
            x=5+i*5;y=16-i*5
            rect(x,y,11,11,clay);rect(x,y,11,9,wheat)
            for k in (2,6):
                rect(x+k,y+3,2,2,toast)
    elif name=="chestnuts":
        for x,y in [(16,10),(9,19),(22,20)]:
            d(x,y,6,umber);oval(x-5,y-5,9,8,clay)
            oval(x-4,y+2,9,4,wheat)
            ln([(x-2,y-3),(x+2,y+1)],cream,1)
            ln([(x+2,y-3),(x-2,y+1)],cream,1)
    elif name=="mead":
        rect(10,8,12,19,clay);oval(8,11,16,17,toast)
        rect(12,4,8,7,brick);rect(11,7,10,2,wheat)
        rect(8,16,16,7,leaf);d(16,19,4,cream);d(16,19,2,gold)
    elif name=="oats":
        poly([(3,11),(28,11),(23,26),(9,26)],pine)
        oval(3,7,26,12,ice);oval(5,8,22,9,wheat)
        for x in (8,13,18):
            ln([(x,13),(x+2,10)],clay)
        ln([(20,13),(27,4)],umber,3)
    elif name=="tallow":
        oval(5,13,21,14,slate);rect(5,11,21,8,slate)
        oval(5,8,21,10,ice)
        for x,y in [(11,10),(19,12),(16,7)]:
            rect(x-5,y-4,10,9,clay);rect(x-4,y-3,8,7,wheat);rect(x-4,y-3,8,5,cream)
    elif name=="juniper":
        ln([(5,26),(23,6)],umber,3)
        for x,y in [(11,19),(16,13),(21,10)]:
            ln([(x,y),(x-4,y-6)],leaf,3)
            ln([(x,y),(x+6,y+1)],pine,3)
            d(x+1,y+3,3,slate);rect(x,y+1,2,2,ice)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["storecell."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["food","preserved","provisions",name],
        theme=["village","winter"], file=f"portable/storecell/{name}.png",
        preview=f"portable/storecell/{name}.png", version="0.1.0", style="pixel-art",
        source="source/storecell.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"storecell.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Storecell   /   Winter stores     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"storecell-v0.1.0-contact-sheet.png")

"""Draw sixteen syruprow glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/syruprow")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["spiral","brittle","twist","jaggery","nougat","caramel","ribbon","crystals","bonbon","molasses","cane","honeycomb","drop","marzipan","syrup","rolls"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    berry,cherry,blush,cream,toffee,caramel,cocoa,bean,syrup,mint,pine,snow,purple="#a12e53","#f34158","#ff8d8a","#ffcc79","#ff9727","#b65423","#713438","#442238","#f4c537","#69d6af","#238481","#fff6da","#7e487b"
    def stroke(points,c,w=2):
        draw.line(points,c,width=w)
    def shine(x,y):
        rect(x,y,4,2,snow);rect(x-1,y+2,2,2,cream)
    if name=="spiral":
        stroke([(15,16),(25,28)],caramel,4)
        stroke([(15,16),(24,28)],cream)
        oval(3,3,21,21,berry);oval(4,4,19,18,cherry)
        stroke([(8,19),(6,13),(10,7),(17,7),(20,13),(16,18),(11,17),(10,12),(14,10),(16,13)],cream,2)
        rect(7,7,2,2,snow)
    elif name=="brittle":
        poly([(4,9),(22,5),(28,18),(22,25),(9,27),(3,19)],caramel)
        poly([(4,8),(22,4),(28,15),(22,21),(9,23),(3,17)],toffee)
        for x,y in [(5,12),(12,7),(18,13),(10,17),(21,8)]:
            oval(x,y,6,4,cocoa);oval(x,y,5,3,cream)
        rect(11,24,6,1,cream)
    elif name=="twist":
        for s in [-1,1]:
            poly([(16+s*6,16),(16+s*12,8),(16+s*13,20),(16+s*10,23)],pine)
            stroke([(16+s*7,16),(16+s*12,12)],mint)
        oval(8,8,17,17,berry);oval(9,7,15,15,blush)
        stroke([(11,19),(18,8)],cherry,3);stroke([(16,22),(23,12)],cherry,3)
        shine(12,9)
    elif name=="jaggery":
        oval(3,17,26,11,cocoa)
        poly([(4,20),(8,6),(23,6),(28,20),(19,25),(11,24)],caramel)
        poly([(7,19),(10,7),(18,7),(19,22),(12,22)],toffee)
        oval(7,4,17,7,cream);oval(10,5,11,4,syrup)
        stroke([(10,12),(8,18)],cream)
    elif name=="nougat":
        for x,y in [(4,14),(8,6)]:
            poly([(x,y+3),(x+14,y),(x+20,y+6),(x+20,y+11),(x+6,y+14),(x,y+9)],caramel)
            poly([(x,y+3),(x+14,y),(x+20,y+6),(x+6,y+9)],cream)
            for i,c in enumerate([berry,pine,cocoa]):rect(x+5+4*i,y+4-i,3,3,c)
            rect(x+10,y+10,4,2,syrup)
    elif name=="caramel":
        oval(3,19,25,9,purple);oval(4,18,23,8,blush)
        oval(6,14,19,10,toffee);rect(6,9,19,10,cream)
        oval(6,5,19,9,caramel)
        for x,h in [(7,5),(12,9),(18,6),(21,4)]:rect(x,10,3,h,caramel)
        shine(10,7)
    elif name=="ribbon":
        for j in range(3):
            x=4+7*j
            stroke([(x,21),(x,10),(x+3,6),(x+6,11),(x+6,22)],berry,5)
            stroke([(x,21),(x,10),(x+3,6),(x+6,11),(x+6,22)],blush)
            oval(x-1,18,9,7,cherry);oval(x+1,19,5,3,cream)
    elif name=="crystals":
        for x,y,c in [(9,11,pine),(15,5,berry),(21,9,caramel)]:
            rect(x,y,2,28-y,c)
            for j in range(3):
                yy=y+j*4
                poly([(x,yy-3),(x+4,yy),(x,yy+4),(x-4,yy)],c)
                rect(x-1,yy-1,2,2,cream)
    elif name=="bonbon":
        for x,y in [(4,9),(13,14),(12,4)]:
            oval(x,y+3,15,12,cocoa);oval(x+1,y,13,12,berry)
            stroke([(x+2,y+6),(x+5,y+4),(x+8,y+7),(x+12,y+5)],blush)
            rect(x+4,y+2,3,2,snow)
    elif name=="molasses":
        rect(11,7,10,7,cocoa);oval(6,10,20,18,caramel)
        oval(7,11,17,15,bean);rect(10,3,12,6,caramel);rect(9,7,14,3,toffee)
        rect(7,15,18,8,cream)
        poly([(16,15),(20,20),(18,22),(14,22),(12,20)],caramel)
        rect(10,12,4,2,cream)
    elif name=="cane":
        stroke([(8,27),(21,12),(21,8),(17,6),(13,9)],berry,7)
        stroke([(8,27),(21,12),(21,8),(17,6),(13,9)],cherry,5)
        for x,y in [(8,24),(12,19),(16,14),(19,9),(14,4)]:stroke([(x,y),(x+4,y+2)],snow)
        stroke([(4,18),(11,21),(7,14)],pine,4)
    elif name=="honeycomb":
        for x,y in [(5,7),(11,14),(18,6)]:
            poly([(x,y+2),(x+7,y),(x+10,y+8),(x+6,y+13),(x,y+10)],caramel)
            oval(x,y,10,10,syrup)
            for a,b in [(2,2),(6,4),(3,6)]:rect(x+a,y+b,2,2,toffee)
            rect(x+4,y+1,2,2,snow)
    elif name=="drop":
        poly([(3,15),(10,7),(17,4),(26,9),(29,17),(21,26),(11,26),(4,21)],pine)
        oval(6,6,20,18,mint)
        oval(10,9,13,12,pine);oval(12,10,9,9,mint)
        shine(9,9)
    elif name=="marzipan":
        oval(6,9,20,19,berry);oval(7,8,18,17,blush)
        stroke([(15,10),(17,16),(15,23)],cherry)
        stroke([(16,12),(16,6)],cocoa,3)
        poly([(15,8),(20,3),(28,4),(23,9),(19,10)],pine)
        shine(10,12)
    elif name=="syrup":
        oval(4,14,24,14,cocoa);oval(4,11,24,13,caramel);oval(6,12,20,9,toffee)
        stroke([(10,16),(18,18),(24,16)],cream)
        stroke([(9,15),(21,5)],cocoa,3)
        oval(17,3,10,8,syrup);rect(23,9,2,6,syrup);rect(20,4,4,2,snow)
    else:
        for x,y in [(4,14),(11,8)]:
            rect(x,y,14,13,berry);oval(x,y-3,14,10,blush)
            rect(x+1,y+3,12,6,cherry);oval(x+1,y-1,12,7,cream)
            oval(x+4,y,6,4,blush)
            for i in [2,6,10]:rect(x+i,y+6,2,2,snow)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["syruprow."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["sugar","food","confection",name],
        theme=["rural","fantasy"], file=f"portable/syruprow/{name}.png",
        preview=f"portable/syruprow/{name}.png", version="0.1.0", style="pixel-art",
        source="source/syruprow.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"syruprow.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Syruprow   /   Cane sweets     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"syruprow-v0.1.0-contact-sheet.png")

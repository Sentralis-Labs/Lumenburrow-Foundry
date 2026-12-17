"""Draw sixteen emberling sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/emberling")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["puffer","mule","glaze","lookout","mixer","sweep","alcove","cradle","gantry","perch","kiln","sockets","tongs","brush","paste","cores"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    dark,rust,clay,ash,sea,bronze="#672934","#943331","#d87740","#70616f","#134747","#b07c42"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def ball(x,y,r,c):oval(x-r,y-r,2*r+1,2*r+1,c)
    def core(x,y):
        ball(x,y,5,rust)
        ball(x,y-1,4,clay)
        poly([(x,y-5),(x+3,y),(x,y+3),(x-3,y)],gold)
        rect(x-1,y-2,2,3,light)
    def body(x,y,w):
        for s in [-1,1]:
            a=x+s*(w-2)
            rect(a-1,y+9,3,27-y-9,ash)
            rect(a-3,25,6,3,rust)
        rect(x-w,y+6,2*w+1,7,rust)
        rect(x-2,y+8,5,4,clay)
        oval(x-6,y,13,9,clay)
        rect(x-5,y+3,11,4,ink)
        for s in [-1,1]:rect(x+2*s,y+4,2,2,light)
        rect(x-7,y,15,2,sea)
        rect(x-6,y,9,1,teal)
    if name=="puffer":
        body(12,11,5)
        rect(10,5,4,6,rust)
        rect(9,5,6,2,clay)
        poly([(14,21),(25,13),(28,22),(17,24)],dark)
        for j in range(3):line([(18+j*3,19-j*2),(20+j*3,23-j)],gold)
        rect(10,21,8,2,ash)
    elif name=="mule":
        body(11,11,6)
        rect(18,19,11,3,bronze)
        for j in range(4):
            rect(19+j%2,15-4*j,8,4,rust)
            rect(19+j%2,15-4*j,7,3,clay)
        rect(23,22,3,6,sea)
    elif name=="glaze":
        body(16,7,6)
        for x in (6,25):
            rect(x-2,13,5,6,teal)
            oval(x-4,16,9,9,sea)
            rect(x-3,13,7,2,sky)
            rect(x-3,18,7,3,teal)
            rect(x-2,18,2,2,sky)
    elif name=="lookout":
        body(16,4,6)
        for x in (12,20):
            rect(x-2,18,5,3,bronze)
            rect(x-3,24,6,2,clay)
        line([(21,16),(27,9)],rust,3)
        rect(25,5,4,6,sea)
        rect(24,5,5,2,gold)
    elif name=="mixer":
        body(16,10,8)
        line([(8,17),(14,24),(24,17)],dark,4)
        oval(6,20,21,8,bronze)
        oval(6,18,21,6,sea)
        oval(9,19,15,4,clay)
        rect(14,18,5,2,gold)
    elif name=="sweep":
        body(18,9,5)
        line([(7,23),(27,15)],bronze)
        poly([(3,27),(6,20),(11,20),(13,27)],gold)
        rect(5,21,7,2,rust)
        for x in [6,9]:rect(x,25,1,3,clay)
    elif name=="alcove":
        rect(5,7,22,21,rust)
        oval(5,3,22,15,clay)
        oval(9,7,14,15,ink)
        rect(9,14,14,14,ink)
        for y in range(12,26,4):rect(11,y,10,2,teal)
        rect(4,25,24,3,bronze)
    elif name=="cradle":
        rect(12,19,8,9,sea)
        rect(7,25,18,3,bronze)
        line([(6,12),(10,20),(22,20),(26,12)],teal,3)
        core(16,13)
    elif name=="gantry":
        for x in (5,24):
            rect(x,5,3,23,sea)
            rect(x-2,25,7,3,bronze)
        rect(3,5,26,4,bronze)
        ball(16,8,4,dark)
        ball(16,8,2,gold)
        line([(15,11),(13,21),(19,21),(19,17)],ash)
    elif name=="perch":
        rect(8,7,5,13,sea)
        rect(7,5,8,6,teal)
        rect(7,16,18,5,clay)
        rect(8,20,16,2,dark)
        rect(13,22,6,4,ash)
        rect(7,26,18,2,bronze)
        rect(21,12,3,6,bronze)
    elif name=="kiln":
        rect(17,3,6,10,rust)
        oval(5,8,22,19,clay)
        rect(5,16,22,12,rust)
        oval(10,13,12,13,ink)
        rect(10,20,12,7,ink)
        poly([(11,25),(12,19),(15,22),(17,15),(20,25)],gold)
        rect(4,25,24,3,dark)
    elif name=="sockets":
        rect(4,15,24,13,sea)
        for x,y in [(9,15),(16,12),(23,15)]:
            ball(x,y,4,clay)
            ball(x,y,2,ink)
        rect(4,18,24,3,teal)
        rect(14,20,4,4,gold)
    elif name=="tongs":
        line([(6,27),(20,8),(24,6),(25,10)],ash,3)
        line([(23,27),(12,8),(8,6),(7,10)],sea,3)
        ball(15,16,2,gold)
    elif name=="brush":
        rect(13,14,5,14,bronze)
        poly([(9,5),(22,7),(20,15),(11,15)],sky)
        rect(10,13,11,4,teal)
        rect(15,7,2,5,light)
    elif name=="paste":
        oval(6,12,20,16,teal)
        rect(9,10,14,5,sea)
        rect(7,9,18,3,gold)
        rect(13,5,6,4,clay)
        poly([(16,15),(20,22),(16,25),(12,22)],light)
    else:
        oval(4,20,24,8,sea)
        for x,y in [(10,20),(22,20),(16,13)]:core(x,y)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["emberling."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["ceramic","maintenance","workshop",name],
        theme=["fantasy","workshop"], file=f"portable/emberling/{name}.png",
        preview=f"portable/emberling/{name}.png", version="0.1.0", style="pixel-art",
        source="source/emberling.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"emberling.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Emberling   /   Kiln helpers     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"emberling-v0.1.0-contact-sheet.png")

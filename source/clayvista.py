"""Draw sixteen clayvista sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/clayvista")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["limehouse","clayhouse","tower","gate","terrace","shade","pitchers","herbs","dates","nook","lights","keeper","well","palm","grille","tapestry"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    clay,sand,lime,rust,night,leaf="#ca7147","#e89c62","#ffe5a6","#8b3541","#20414b","#42968b"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def wall(x,y,w,c):
        rect(x,y,w,28-y,c)
        rect(x,y,3,28-y,wood)
        rect(x-1,y-1,w+2,2,lime)
        for j in range(x+1,x+w-1,4):rect(j,y+1,2,2,ink)
    def door(x,y):
        oval(x,y,8,9,night)
        rect(x,y+5,8,23-y,night)
        rect(x+2,y+3,4,25-y,teal)
        rect(x+4,y+6,2,2,gold)
    def jar(x,y):
        oval(x,y+4,10,11,wood)
        oval(x+2,y+4,8,9,sand)
        rect(x+2,y,6,5,clay)
        rect(x+1,y,8,2,lime)
        rect(x,y+8,10,2,teal)
    if name=="limehouse":
        wall(10,7,14,sand)
        wall(4,15,24,lime)
        door(15,17)
        rect(14,10,6,3,night)
        rect(8,21,4,4,clay)
    elif name=="clayhouse":
        wall(5,11,21,clay)
        wall(20,17,8,sand)
        door(8,15)
        rect(17,15,6,5,night)
        rect(16,20,8,2,rust)
        rect(19,15,1,5,lime)
    elif name=="tower":
        wall(10,9,12,sand)
        rect(8,6,16,8,clay)
        rect(7,4,18,2,lime)
        for x in [10,15,20]:rect(x,7,2,5,night)
        rect(15,18,3,6,wood)
    elif name=="gate":
        wall(5,12,22,clay)
        oval(10,15,12,14,night)
        rect(10,21,12,8,(0,0,0,0))
        oval(12,17,8,10,(0,0,0,0))
        for x in (5,22):rect(x,8,5,3,lime)
    elif name=="terrace":
        for j in range(5):
            wall(4+4*j,23-j*4,5,sand)
        rect(24,6,4,22,clay)
    elif name=="shade":
        for x in [5,25]:rect(x,8,2,20,wood)
        for j in range(6):
            x=4+j*4
            rect(x,8,4,7+j%2,rust if j%2 else lime)
        rect(3,6,26,2,clay)
    elif name=="pitchers":
        jar(6,13)
        jar(17,10)
        rect(16,25,12,3,wood)
    elif name=="herbs":
        for j in range(6):
            x=5+4*j
            line([(x,21),(x-2,14-j%3),(x+1,10+j%4)],teal if j%2 else leaf,3)
            rect(x,9+j%4,2,3,lime)
        rect(5,19,22,9,clay)
        rect(4,18,24,3,sand)
        rect(7,23,18,2,rust)
    elif name=="dates":
        for x in [6,24]:rect(x,7,3,21,wood)
        rect(4,9,24,13,sand)
        for j in range(5):
            for k in range(3):
                rect(6+4*j,10+k*4,3,3,rust if (k+j)%3 else wood)
    elif name=="nook":
        rect(4,14,24,14,clay)
        rect(6,15,20,9,night)
        rect(7,18,8,5,rust)
        rect(16,16,8,7,teal)
        rect(4,23,24,3,lime)
    elif name=="lights":
        rect(15,5,3,23,wood)
        rect(5,8,22,2,ink)
        for x,y in [(5,13),(21,16)]:
            rect(x+2,10,2,y-10,wood)
            rect(x,y,6,8,rust)
            rect(x+1,y+1,4,6,gold)
            rect(x+2,y+2,2,3,light)
        rect(12,25,9,3,clay)
    elif name=="keeper":
        rect(11,23,4,5,ink)
        rect(17,23,4,5,ink)
        poly([(12,13),(20,13),(23,24),(8,24)],teal)
        oval(11,6,11,10,wood)
        rect(16,10,2,2,ink)
        rect(10,5,12,4,lime)
        rect(8,8,6,10,sand)
        rect(13,17,11,3,clay)
        rect(23,9,2,19,wood)
        rect(21,7,6,4,gold)
    elif name=="well":
        oval(4,15,24,13,wood)
        rect(4,14,24,9,clay)
        oval(4,10,24,9,lime)
        oval(7,12,18,5,night)
        rect(11,14,9,2,leaf)
        for x in [8,16,24]:rect(x,20,2,4,sand)
    elif name=="palm":
        line([(14,27),(17,19),(15,10)],wood,5)
        for x,y in [(3,15),(5,6),(14,3),(26,5),(28,14),(23,18)]:
            poly([(15,11),((x+15)//2,y-1),(x,y),(x, y+3)],leaf if x%2 else teal)
        oval(11,11,6,5,clay)
        oval(17,11,5,7,rust)
    elif name=="grille":
        rect(7,6,18,21,wood)
        rect(9,8,14,17,night)
        for j in range(3):
            rect(11+4*j,8,2,17,sand)
            rect(9,11+5*j,14,1,clay)
        rect(4,25,24,3,lime)
    else:
        rect(6,9,20,15,rust)
        for y in [7,23]:rect(4,y,24,2,wood)
        for x in range(7,26,4):rect(x,25,2,3,sand)
        poly([(16,9),(23,16),(16,22),(9,16)],lime)
        poly([(16,12),(20,16),(16,19),(12,16)],teal)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["clayvista."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["village","courtyard","adobe",name],
        theme=["dryland","fantasy"], file=f"portable/clayvista/{name}.png",
        preview=f"portable/clayvista/{name}.png", version="0.1.0", style="pixel-art",
        source="source/clayvista.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"clayvista.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Clayvista   /   Dryland village     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"clayvista-v0.1.0-contact-sheet.png")

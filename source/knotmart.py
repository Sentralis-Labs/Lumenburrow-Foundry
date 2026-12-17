"""Draw sixteen knotmart sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/knotmart")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["merchant","cascade","kilim","round","pillow","rolls","frame","whip","shears","weights","knot","fringe","felt","spindle","comb","seat"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    dark,russet,red,orange,gold,cream,ink,blue,teal,leaf,skin="#342138","#7e3135","#bd3337","#e06134","#f3b34b","#ffe4a0","#1d3348","#185579","#228b88","#a1bc54","#e39c6c"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def gem(x,y,r,c):
        poly([(x-r,y),(x,y-r),(x+r,y),(x,y+r)],c)
    def dot(x,y,r,c):oval(x-r,y-r,r*2+1,2*r+1,c)
    if name=="merchant":
        for x in [9,18]:rect(x,24,5,4,gold)
        poly([(12,11),(19,11),(25,25),(6,25)],teal)
        rect(14,14,3,11,gold)
        rect(7,16,17,3,blue)
        dot(15,10,6,skin)
        rect(10,10,2,2,ink)
        rect(17,10,2,2,ink)
        oval(7,3,17,7,red)
        gem(15,6,3,gold)
        line([(22,16),(26,11)],skin,3)
    elif name=="cascade":
        for j in range(4):
            x=8-j
            y=5+5*j
            rect(x,y,16+2*j,8,[red,gold,blue,russet][j])
            for k in (0,1):rect(x+2+k*(11+j*2),y,2,7,cream)
    elif name=="kilim":
        for x in range(7,25,3):rect(x,3,1,25,gold)
        rect(6,5,20,21,red)
        rect(8,6,16,19,ink)
        for y in [10,16,22]:gem(15,y,4,gold);gem(15,y,2,orange)
    elif name=="round":
        for r,c in [(12,blue),(10,cream),(9,teal),(5,red)]:dot(16,15,r,c)
        gem(16,15,4,gold)
    elif name=="pillow":
        poly([(3,19),(10,8),(27,9),(24,23),(7,25)],russet)
        poly([(4,16),(10,6),(27,7),(22,20),(6,22)],orange)
        gem(15,14,6,red);gem(15,14,3,ink)
    elif name=="rolls":
        for j in range(3):
            x=10+j*6
            y=6+j%2*3
            rect(x-4,y,8,26-y,[red,teal,gold][j])
            dot(x,y,4,cream)
            dot(x,y,2,russet)
        rect(6,16,20,3,dark)
    elif name=="frame":
        for x in [5,24]:rect(x,4,3,24,russet)
        rect(3,5,26,3,orange)
        for j in range(3):
            rect(9+j*5,7,4,15-j*2,[red,cream,teal][j])
            rect(9+j*5,16-j*2,4,2,gold)
    elif name=="whip":
        line([(8,27),(16,15)],russet,3)
        dot(20,10,7,orange)
        dot(20,10,5,blue)
        line([(17,14),(24,7)],gold)
    elif name=="shears":
        for x in [10,22]:
            dot(x,22,5,gold)
            dot(x,22,2,red)
        for s in [-1,1]:line([(16+5*s,19),(16-7*s,4)],teal,3)
        dot(16,14,2,gold)
    elif name=="weights":
        for j in range(3):
            x=8+8*j
            y=15-j*4
            dot(x,y,4,gold)
            dot(x,y,2,russet)
            rect(x-3,y+3,7,24-y,orange)
            rect(x-4,24,8,3,russet)
    elif name=="knot":
        for x in [11,20]:
            dot(x,15,8,blue);dot(x,15,4,gold)
        rect(13,12,6,6,red)
        for x in [8,21]:rect(x,21,3,7,teal)
    elif name=="fringe":
        for j in range(5):
            x=6+j*5
            rect(x-1,8,3,17-j%2*4,[teal,red,gold][j%3])
            dot(x,21-j%2*4,2,orange)
        rect(4,5,24,6,blue)
        rect(4,9,24,2,gold)
    elif name=="felt":
        for j in range(4):
            x=5+j%2*2
            rect(x,22-5*j,20,5,[red,orange,blue,teal][j])
            rect(x,22-5*j,17,1,cream)
    elif name=="spindle":
        line([(10,27),(21,3)],russet,3)
        for j in range(6):
            line([(8+j,18-j*2),(18+j,22-j*2)],orange if j%2 else red,3)
        line([(6,20),(19,26)],teal,3)
    elif name=="comb":
        rect(13,5,6,16,russet)
        rect(6,15,19,5,gold)
        for x in range(7,26,3):rect(x,19,2,8,teal)
    else:
        for x in [9,21]:rect(x,14,3,14,russet)
        oval(5,8,23,12,blue)
        oval(5,6,23,11,teal)
        gem(16,11,5,gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["knotmart."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["woven","rugs","merchant",name],
        theme=["medieval","fantasy"], file=f"portable/knotmart/{name}.png",
        preview=f"portable/knotmart/{name}.png", version="0.1.0", style="pixel-art",
        source="source/knotmart.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"knotmart.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Knotmart   /   Carpet market     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"knotmart-v0.1.0-contact-sheet.png")

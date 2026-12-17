"""Draw sixteen tariffway sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/tariffway")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["crown","ruts","parapet","refuge","arch","marker","booth","scale","press","chest","tariff","hurdle","pass","purse","collector","wagon"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    dark,mid,rock,stone,sand,wall,sea,mint,brass,cocoa,clay,cream="#403248","#5a4e62","#89757d","#af9588","#d2ae88","#ebc092","#205465","#5cbbae","#cf8448","#623035","#a65431","#f5d191"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def blocks(x,y):
        rect(x,y,7,28-y,rock)
        for i in range(y,25,5):rect(x,i,7,2,stone)
    def road():
        poly([(4,27),(10,5),(22,5),(28,27)],rock)
        for i in range(5):
            y=7+i*4
            for j in range(3):
                rect(10-i+j*(4+i),y,3+i,3,stone if (i+j)%2 else sand)
    def coin(x,y):
        oval(x-3,y-3,7,7,brass)
        oval(x-3,y-3,6,5,gold)
        rect(x-1,y-2,2,3,light)
    if name=="crown":
        road()
        line([(5,27),(10,5)],mid)
        line([(27,27),(22,5)],mid)
    elif name=="ruts":
        road()
        for x,u in [(13,9),(19,23)]:
            line([(x,8),(u,27)],mid,3)
            line([(x,8),(u,27)],dark,1)
    elif name=="parapet":
        rect(4,13,24,14,rock)
        for x in [4,13,22]:rect(x,7,6,7,stone)
        for y in [13,19,25]:
            rect(4,y,24,2,mid)
            for x in [8,17]:rect(x+y%4,y-4,2,5,mid)
    elif name=="refuge":
        rect(6,8,19,17,rock)
        for x in [4,22]:blocks(x,9)
        rect(9,18,14,4,clay)
        rect(9,17,14,2,brass)
        rect(11,22,2,6,cocoa)
        rect(19,22,2,6,cocoa)
    elif name=="arch":
        blocks(4,13)
        blocks(22,13)
        line([(6,14),(9,8),(16,5),(23,8),(26,14)],rock,5)
        rect(13,4,7,9,sea)
        coin(16,8)
        for x in (6,24):rect(x,16,3,6,sea)
    elif name=="marker":
        poly([(9,24),(12,11),(16,4),(20,11),(23,24)],stone)
        rect(7,23,18,5,mid)
        rect(11,10,11,4,sea)
        for y in [15,18,21]:rect(14,y,5,1,cocoa)
    elif name=="booth":
        rect(6,10,21,18,cocoa)
        rect(10,11,13,11,dark)
        for x in [7,22]:rect(x,12,4,8,clay)
        rect(5,19,23,3,brass)
        rect(8,22,17,6,sea)
        poly([(3,11),(16,3),(29,11)],sea)
        rect(8,7,17,2,mint)
    elif name=="scale":
        rect(15,6,3,21,cocoa)
        rect(11,25,11,3,rock)
        rect(6,8,21,2,brass)
        for x in [7,25]:
            line([(x-4,20),(x,9),(x+4,20)],mid,1)
            oval(x-4,18,9,5,gold)
        coin(16,8)
    elif name=="press":
        for x in (5,23):rect(x,18,4,10,cocoa)
        rect(4,16,24,6,clay)
        rect(17,7,4,12,mid)
        rect(10,7,13,3,rock)
        rect(11,4,3,10,cocoa)
        rect(8,3,9,3,brass)
        rect(6,15,10,3,cream)
    elif name=="chest":
        rect(5,10,22,17,cocoa)
        rect(5,10,22,6,clay)
        for x in [6,12,19,24]:rect(x,9,2,18,mid)
        for y in (15,23):rect(4,y,24,3,rock)
        rect(13,15,7,7,gold)
        rect(15,17,3,4,mid)
    elif name=="tariff":
        for x in (5,25):rect(x,3,3,25,cocoa)
        rect(4,5,25,3,clay)
        rect(9,10,15,13,sea)
        for y in (11,15,19):
            rect(10,y,3,3,gold)
            rect(15,y,6,2,wall)
        for x in [10,21]:rect(x,7,2,4,brass)
    elif name=="hurdle":
        for x in (6,23):line([(x,7),(x,25),(x-3,27)],cocoa,3)
        for y in (9,18):
            rect(3,y,26,5,sea)
            for x in range(5,27,5):line([(x,y+3),(x+2,y+1)],gold)
    elif name=="pass":
        rect(7,6,18,20,cream)
        for y in (5,24):rect(5,y,22,4,brass)
        for y in (10,14,18):rect(10,y,9,2,mid)
        oval(17,16,9,9,red)
        rect(20,18,3,5,light)
    elif name=="purse":
        oval(7,9,18,18,cocoa)
        poly([(9,4),(23,4),(19,12),(13,12)],clay)
        rect(10,10,12,3,brass)
        for x,y in [(12,19),(21,23),(8,24)]:coin(x,y)
    elif name=="collector":
        for x in (8,17):rect(x,20,5,8,cocoa)
        rect(8,13,14,10,sea)
        oval(10,5,13,10,brass)
        rect(18,10,2,2,ink)
        oval(7,3,17,7,sea)
        rect(8,7,17,3,mint)
        line([(11,15),(15,19),(24,15)],cream,3)
        coin(24,14)
    else:
        for x in (7,20):oval(x-1,19,9,9,dark)
        rect(4,13,24,9,clay)
        for x in (6,14,20):oval(x,7,7,11,brass)
        rect(4,16,24,3,cocoa)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["tariffway."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["road","toll","customs",name],
        theme=["medieval","fantasy"], file=f"portable/tariffway/{name}.png",
        preview=f"portable/tariffway/{name}.png", version="0.1.0", style="pixel-art",
        source="source/tariffway.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"tariffway.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Tariffway   /   Customs road     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"tariffway-v0.1.0-contact-sheet.png")

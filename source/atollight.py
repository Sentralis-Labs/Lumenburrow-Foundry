"""Draw sixteen atollight sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/atollight")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["kelp","anemone","antler","fan","sponge","urchin","clam","conch","star","crab","turtle","ray","tang","jelly","eel","shrimp"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    deep,sea,aqua,mint,kelp,leaf,sun,peach,coral,red,grape,lilac="#232246","#2d5470","#188e9f","#74ebd0","#217163","#91cd76","#ffe28c","#fa9960","#eb545d","#973554","#633c80","#b980c6"
    def line(p,c,w=2):
        draw.line(p,c,width=w,joint="curve")
    def rock():
        oval(6,21,20,7,deep);oval(9,21,15,4,sea)
    def eye(x,y):
        rect(x,y,3,3,deep);rect(x,y,1,1,light)
    if name=="kelp":
        rock()
        for j,x in enumerate((9,15,22)):
            top=(8,3,10)[j]
            line([(x,24),(x+3,17),(x-2,12),(x,top)],kelp,4)
            oval(x-4,top,5,7,leaf);oval(x,14,5,6,mint)
    elif name=="anemone":
        rock()
        for j in range(6):
            x=6+j*4
            y=6+((j*3)%5)
            line([(16,23),(x,16),(x-1,y)],grape,3)
            oval(x-3,y-2,5,5,lilac)
        oval(8,18,16,8,red);oval(10,18,12,4,coral)
    elif name=="antler":
        rock()
        for x,y in ((6,9),(13,4),(22,7),(26,14)):
            line([(15,25),(15,18),(x,14),(x,y)],red,4)
            line([(15,23),(16,17),(x,13),(x,y)],coral)
            rect(x-1,y,3,3,peach)
    elif name=="fan":
        rock()
        for j in range(7):
            x=4+j*4
            y=5+abs(j-3)*2
            line([(16,23),(x,y)],peach,3)
            rect(x-1,y,3,4,sun)
        line([(7,14),(16,10),(25,14)],coral)
        line([(10,19),(16,16),(22,19)],red)
    elif name=="sponge":
        rock()
        for x,y in ((5,12),(12,5),(19,10)):
            rect(x,y,8,15 if y>10 else 17,peach)
            oval(x,y-2,8,5,sun);oval(x+2,y,4,2,red)
            rect(x+1,y+6,2,5,sun)
    elif name=="urchin":
        for x,y in ((3,14),(7,7),(14,4),(23,6),(27,12),(27,22),(22,26),(9,26),(4,22)):
            line([(15,18),(x,y)],grape,3)
        oval(7,11,18,17,deep)
        for x,y in ((10,17),(13,14),(18,15),(21,19),(14,21)):
            rect(x,y,2,2,lilac)
    elif name=="clam":
        oval(4,7,24,20,grape)
        for x in (7,13,19,24):
            line([(16,21),(x,10)],lilac,3)
        oval(4,18,24,10,red);oval(11,13,10,10,mint);oval(12,13,7,7,light)
        line([(5,21),(15,25),(26,21)],peach,3)
    elif name=="conch":
        poly([(3,26),(8,16),(18,12),(26,6),(28,26)],red)
        for x,y in ((10,21),(16,17),(22,12)):
            oval(x-4,y-3,10,10,peach)
            rect(x-2,y-1,3,4,sun)
        oval(18,18,12,10,coral);oval(21,20,8,7,deep)
    elif name=="star":
        poly([(16,5),(19,13),(28,13),(21,19),(24,27),(16,22),(7,27),(10,18),(3,12),(13,13)],coral)
        for x,y in ((16,11),(10,15),(20,15),(13,20),(19,21)):
            rect(x,y,2,2,sun)
    elif name=="crab":
        for s in (-1,1):
            for j in range(3):
                line([(16,20),(16+s*(7+j*2),23-j),(16+s*(8+j*2),27-j)],red)
            oval(12+s*9,10,7,9,coral)
            rect(14+s*9,9,2,5,deep)
        oval(7,15,18,10,coral);eye(11,14);eye(18,14)
    elif name=="turtle":
        for x in (8,19):
            oval(x,4,5,23,kelp)
        oval(6,9,18,15,leaf);oval(9,11,12,10,kelp)
        oval(20,10,9,9,mint);eye(24,12)
        rect(13,13,4,5,leaf)
    elif name=="ray":
        line([(15,13),(16,22),(10,26)],sea)
        poly([(3,7),(15,11),(28,7),(21,20),(15,22),(9,19)],aqua)
        line([(4,8),(15,13),(27,8)],mint,2)
        eye(11,13);eye(18,13)
    elif name=="tang":
        poly([(3,10),(13,16),(3,23)],sun)
        oval(8,8,20,17,aqua)
        poly([(8,18),(11,12),(21,11),(14,15),(17,20)],deep)
        eye(22,13);rect(20,21,5,3,sun)
    elif name=="jelly":
        for j in range(4):
            x=8+5*j
            line([(x,14),(x-2,20),(x+1,26)],lilac)
        oval(6,5,20,15,grape);oval(8,5,16,10,lilac)
        rect(10,9,5,2,light)
    elif name=="eel":
        rock();line([(19,22),(13,19),(12,12),(17,8),(24,9)],kelp,7)
        line([(17,20),(14,13),(17,10),(22,11)],mint,2);eye(21,7)
    else:
        for j in range(3):
            line([(10+j*4,17),(8+j*5,22),(5+j*8,25)],red)
        oval(6,9,18,13,peach);rect(6,13,9,4,coral)
        eye(19,10);line([(23,12),(25,6),(28,4)],peach,1)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["atollight."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["reef","underwater","sprite",name],
        theme=["marine","tropical"], file=f"portable/atollight/{name}.png",
        preview=f"portable/atollight/{name}.png", version="0.1.0", style="pixel-art",
        source="source/atollight.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"atollight.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Atollight   /   Reef life     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"atollight-v0.1.0-contact-sheet.png")

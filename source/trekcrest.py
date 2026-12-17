"""Draw sixteen trekcrest sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/trekcrest")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["guide","porter","herder","woodman","warden","weaver","scout","healer","trader","drummer","mule","yak","hound","goat","pony","falcon"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    soot,slate,haze,umber,clay,rust,leather,linen,cream,rose,red,sun,green,sea,sky="#312638","#504265","#827ba4","#5a3131","#8a4938","#b85832","#dc8350","#ffc173","#ffe49d","#ed6444","#ac3041","#ffb82c","#566338","#1d7871","#5ad1ae"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def eye(x,y):
        rect(x,y,2,2,soot)
    if index<10:
        skin=[leather,rust,linen,leather,linen,clay,linen,leather,clay,linen][index]
        coat=[red,green,sea,clay,slate,red,green,sea,rust,slate][index]
        y=[9,10,11,12,10,11,9,11,10,11][index]
        if name=="porter":
            for j in range(3):
                rect(3,5+j*6,10,6,umber);rect(4,6+j*6,8,4,leather)
            rect(7,4,2,20,sun)
        if name=="woodman":
            for j in range(4):
                line([(5+j,6),(12+j,22)],clay,3)
                rect(4+j,5+j,2,3,linen)
        for x in [12,19]:
            line([(x,21),(x+(-2 if x==12 else 1),26)],umber,4)
            rect(x-3 if x==12 else x-1,26,6,2,slate)
        poly([(13,y+3),(20,y+3),(23,23),(10,23)],coat)
        rect(11,19,11,2,umber);rect(17,19,3,2,sun)
        oval(10,y-5,13,11,umber);oval(14,y-3,10,9,skin)
        eye(20,y)
        line([(12,y+4),(17,y+6),(23,y+4)],sky if index%2 else sun)
        if name=="guide":
            poly([(8,9),(13,3),(19,3),(26,8)],leather)
            rect(7,7,20,2,clay)
            line([(25,27),(26,9)],leather)
            rect(23,14,5,3,skin)
            rect(25,10,4,2,rose)
        elif name=="porter":
            rect(13,6,10,3,rose)
            line([(12,13),(18,18),(22,14)],green,3)
            rect(21,13,3,3,skin)
        elif name=="herder":
            line([(25,27),(25,6),(21,4),(18,7)],leather)
            oval(9,4,11,6,slate);rect(9,8,14,2,haze)
            rect(23,16,5,3,skin);rect(8,17,5,7,clay)
        elif name=="woodman":
            oval(10,5,12,6,cream)
            poly([(12,14),(19,17),(24,14),(22,20),(16,21)],linen)
            line([(25,26),(24,12)],leather)
            rect(23,9,6,5,haze);rect(27,8,2,7,slate)
        elif name=="warden":
            poly([(9,10),(12,5),(19,3),(23,9)],sea)
            rect(10,8,14,2,sky)
            line([(13,14),(21,22)],leather)
            rect(22,16,6,8,umber);rect(23,17,4,5,sun)
            rect(23,15,3,2,skin)
        elif name=="weaver":
            for x in [4,9,14]:
                rect(x,4,4,6,[rose,sun,sky][(x-4)//5])
            rect(4,9,14,3,leather)
            rect(6,13,5,10,slate)
            for h in [14,18]:rect(6,h,5,2,sky)
        elif name=="scout":
            line([(12,13),(5,18),(6,25)],green,5)
            poly([(10,11),(8,5),(16,3),(22,6)],green)
            line([(17,17),(21,11),(26,11)],clay,3)
            rect(20,8,8,4,slate);rect(26,7,2,6,sky)
        elif name=="healer":
            oval(12,3,10,7,haze);rect(10,8,13,3,linen)
            rect(13,6,10,3,sea);rect(11,18,9,7,cream)
            poly([(12,23),(14,20),(18,19),(17,22)],green)
        elif name=="trader":
            rect(8,5,13,5,red);rect(10,8,13,2,rose)
            line([(13,15),(8,19),(9,22)],rust,4)
            oval(4,18,8,8,leather);rect(6,18,5,2,cream)
            oval(20,16,8,9,sun);rect(23,18,2,5,clay)
        else:
            rect(10,7,12,3,sky)
            oval(7,5,6,6,slate);rect(8,6,4,2,rose)
            rect(10,17,14,8,clay);rect(11,17,12,2,cream)
            for x in [10,15,20]:line([(x,19),(x+2,24),(x+4,19)],sun,1)
            line([(23,18),(27,11)],leather)
    elif name=="mule":
        for x in [7,17]:rect(x,19,3,9,umber)
        oval(5,12,17,12,haze)
        for x in [19,23]:rect(x,4,3,9,slate)
        oval(18,9,10,11,haze);eye(23,12);rect(23,16,6,4,linen)
        rect(4,11,13,9,clay);rect(5,12,11,3,red);rect(10,12,2,7,sun)
        line([(6,15),(3,21)],slate)
    elif name=="yak":
        for x in [6,11,18,22]:rect(x,19,3,9,umber)
        oval(4,9,20,15,clay);rect(5,16,17,9,umber)
        for x in [6,11,16]:rect(x,18,2,6,rust)
        line([(14,15),(11,13),(10,8)],cream,3)
        line([(24,14),(27,12),(27,7)],cream,3)
        oval(15,12,12,12,slate);rect(19,19,8,5,linen)
        eye(18,16);eye(24,16)
    elif name=="hound":
        line([(10,19),(4,17),(5,12),(9,14)],rust,3)
        oval(8,15,15,10,linen)
        for x in [11,19]:rect(x,21,3,7,clay)
        poly([(15,17),(13,6),(20,10),(24,5),(26,17)],rust)
        rect(21,14,8,5,cream);rect(26,13,3,3,soot);eye(22,11)
        rect(15,18,9,3,sea)
    elif name=="goat":
        for x in [9,18]:rect(x,20,3,8,slate)
        oval(6,14,16,10,leather);line([(7,18),(4,13)],linen,3)
        line([(19,12),(14,5),(10,7)],umber,3)
        line([(24,12),(20,4),(17,4)],clay,2)
        oval(15,10,11,10,linen);rect(22,16,5,3,rust);eye(21,13)
        rect(16,19,7,2,red);rect(20,21,4,4,sun)
    elif name=="pony":
        for x in [10,19]:rect(x,19,3,9,clay)
        line([(10,15),(5,16),(4,23)],umber,4)
        oval(7,12,17,11,rust);oval(16,5,8,13,umber)
        oval(19,7,9,10,leather);eye(23,9)
        rect(24,14,5,4,linen);rect(9,12,11,6,sea);rect(9,17,11,2,sky)
    else:
        line([(4,24),(19,24),(25,27)],clay,3)
        oval(9,9,13,14,slate);oval(16,5,10,9,haze)
        eye(22,8);poly([(24,9),(29,11),(24,12)],sun)
        poly([(16,11),(16,18),(5,24),(9,11)],sea)
        rect(15,19,3,5,sun)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["trekcrest."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["character","caravan","traveler",name],
        theme=["mountain","rural"], file=f"portable/trekcrest/{name}.png",
        preview=f"portable/trekcrest/{name}.png", version="0.1.0", style="pixel-art",
        source="source/trekcrest.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"trekcrest.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Trekcrest   /   Pass travelers     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"trekcrest-v0.1.0-contact-sheet.png")

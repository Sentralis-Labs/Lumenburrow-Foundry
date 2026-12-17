"""Draw sixteen limbcrest sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/limbcrest")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["tarsier","loris","glider","snail","chameleon","weaver","quetzal","draco","orangutan","ayeaye","civet","spider","gecko","kangaroo","flyingfox","paradise"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    midnight,denim,plum,mahogany,russet,tan,cream,orange,gold,haze,sea,fern,leaf,scarlet="#292444","#475481","#704165","#803a39","#c15c32","#df9058","#ffcf8d","#ff8125","#ffbd32","#75e4cf","#127374","#5e982d","#a2cd38","#cd2e4d"
    def stroke(p,c,w=2):
        draw.line(p,c,width=w)
    def eye(x,y,r=2):
        oval(x-r,y-r,2*r+1,2*r+1,midnight);rect(x,y-r+1,1,1,cream)
    def toe(x,y):
        rect(x,y,5,2,tan);rect(x+3,y+1,2,2,cream)
    if name=="tarsier":
        stroke([(13,22),(5,25),(3,20),(5,18)],russet)
        oval(10,14,14,13,mahogany);oval(13,16,9,10,tan)
        for x in (7,21):oval(x,6,7,10,russet)
        oval(9,5,17,15,tan)
        for x in [13,21]:
            oval(x-4,8,9,10,gold);eye(x,12,3)
        rect(16,16,3,2,mahogany)
        toe(9,25);toe(21,25)
    elif name=="loris":
        stroke([(5,24),(25,24),(28,18)],mahogany,4)
        oval(5,9,21,15,russet)
        for x in [8,20]:oval(x,17,5,10,tan)
        oval(7,4,18,15,cream)
        for x in [12,20]:
            oval(x-3,7,7,10,mahogany);eye(x,12)
        rect(15,14,3,2,midnight)
    elif name=="glider":
        stroke([(16,19),(15,25),(8,27),(5,23)],denim,3)
        poly([(3,6),(16,12),(28,6),(23,15),(26,23),(16,19),(6,23),(8,15)],plum)
        poly([(6,9),(16,14),(26,9),(21,18),(12,19)],tan)
        oval(11,7,11,14,cream)
        for x in [10,18]:oval(x,5,5,6,denim)
        oval(10,8,13,8,haze);rect(15,8,3,5,denim)
        eye(13,12,1);eye(20,12,1)
    elif name=="snail":
        oval(4,21,24,6,fern)
        for x in [20,26]:
            stroke([(22,23),(x,10)],leaf);oval(x-3,7,6,7,leaf);eye(x,10)
        oval(4,7,17,17,sea);oval(6,9,13,13,haze)
        stroke([(9,20),(16,19),(17,13),(12,11),(9,14),(12,16),(14,15)],denim)
    elif name=="chameleon":
        stroke([(15,21),(9,25),(4,22),(5,17),(9,16),(10,20)],sea,3)
        oval(9,10,17,13,fern);oval(16,7,13,13,leaf)
        poly([(15,13),(17,4),(26,9)],leaf)
        oval(19,8,9,9,gold);eye(24,12)
        for x in [11,17]:
            stroke([(x,13),(x+3,17),(x,20)],haze)
            stroke([(x+3,20),(x+2,25),(x+6,25)],fern)
    elif name=="weaver":
        for x in [10,15,18]:
            stroke([(x,18),(x-2,23),(x+1,27)],plum)
            stroke([(x,17),(x-2,11),(x-4,11)],mahogany)
        oval(3,12,10,10,russet);oval(13,14,7,6,scarlet);oval(19,11,10,11,orange)
        stroke([(23,12),(21,7),(16,5)],russet);stroke([(26,12),(28,6)],russet)
        eye(25,15);rect(5,14,3,2,gold)
    elif name=="quetzal":
        for i in [0,3]:
            stroke([(16+i,15),(12+i,24),(4+i,27)],sea if i else fern,3)
        oval(12,8,13,14,sea);oval(17,11,8,10,scarlet)
        oval(12,4,13,10,fern);poly([(13,10),(8,6),(18,4)],leaf)
        poly([(24,8),(29,10),(24,12)],gold)
        eye(21,8);toe(18,21)
        stroke([(15,12),(12,17),(10,18)],haze)
    elif name=="draco":
        stroke([(16,21),(12,26),(7,26)],sea,3)
        for s in [-1,1]:
            poly([(16,12),(16+s*11,6),(16+s*12,16),(16+s*7,22),(16,18)],orange)
            stroke([(16,12),(16+s*10,15)],scarlet)
            stroke([(16,12),(16+s*6,19)],gold)
        oval(13,6,7,17,sea);oval(12,4,9,8,leaf)
        eye(13,7,1);eye(19,7,1)
    elif name=="orangutan":
        stroke([(5,4),(27,5)],tan,3)
        stroke([(7,5),(9,16),(17,19),(25,11),(24,4)],russet,5)
        oval(10,11,14,15,russet);oval(9,7,16,13,orange)
        oval(11,10,12,10,mahogany);oval(13,15,9,6,tan)
        eye(14,13,1);eye(20,13,1)
        toe(10,25);toe(20,25)
    elif name=="ayeaye":
        stroke([(18,21),(9,24),(4,21),(6,15),(11,14)],plum,5)
        oval(12,13,13,14,denim)
        for x in (7,20):
            oval(x,3,9,12,plum);oval(x+2,5,5,7,tan)
        oval(11,8,14,12,denim)
        for x in (15,21):oval(x-3,11,6,6,gold);eye(x,14,1)
        stroke([(22,19),(24,22),(28,16)],tan,2);toe(17,25)
    elif name=="civet":
        stroke([(11,19),(4,16),(6,8),(10,5)],denim,4)
        for x,y in [(4,11),(7,7),(5,15)]:rect(x,y,3,3,tan)
        for x in [10,20]:rect(x,19,4,9,russet)
        oval(8,13,16,11,tan)
        for x in [11,15,19]:rect(x,16,2,3,mahogany)
        poly([(17,17),(16,6),(22,10),(26,7),(27,17)],mahogany)
        oval(16,10,13,8,cream);rect(17,12,11,3,plum)
        eye(24,13,1);rect(27,15,2,2,midnight)
    elif name=="spider":
        for s in [-1,1]:
            for j in range(4):
                stroke([(16+s*3,14+j),(16+s*(10+j%2*2),5+j*6),(16+s*(8+j%2*4),10+j*6)],denim)
                rect(15+s*(10+j%2*2),5+j*6,3,3,orange)
        oval(10,6,13,13,plum);oval(13,8,7,8,scarlet)
        oval(11,14,11,10,denim)
        eye(14,18);eye(19,18)
    elif name=="gecko":
        stroke([(17,18),(11,25),(5,23),(5,18)],sea,4)
        for x,y in [(9,11),(16,21),(18,7),(24,14)]:
            stroke([(17,15),(x,y)],haze);oval(x-2,y-2,5,5,fern)
        oval(12,10,10,12,sea);oval(16,5,11,10,haze)
        for x,y in [(17,8),(24,12)]:eye(x,y)
        for x,y in [(14,15),(17,18),(10,23)]:rect(x,y,2,2,gold)
    elif name=="kangaroo":
        stroke([(14,18),(7,24),(4,18),(4,12)],russet,4)
        oval(9,12,14,15,mahogany);oval(15,13,8,12,cream)
        for x in (13,19):oval(x,3,4,8,russet)
        oval(13,8,13,8,tan);eye(21,10);rect(25,12,3,3,midnight)
        stroke([(16,17),(21,20),(26,18)],russet,3);rect(12,25,11,3,tan)
    elif name=="flyingfox":
        stroke([(4,4),(27,4)],tan,3)
        for x in (12,19):rect(x,4,3,7,mahogany)
        poly([(13,6),(21,6),(26,14),(21,23),(11,22),(7,13)],denim)
        stroke([(9,13),(20,20),(24,12)],plum,3)
        oval(11,16,11,11,orange);eye(13,21,1);eye(19,21,1)
        rect(15,24,4,3,midnight)
    else:
        for j in range(4):
            stroke([(18,17),(12-j*2,9),(5+j*2,4)],scarlet if j%2 else gold,3)
        oval(12,13,12,12,sea);oval(19,10,8,9,gold);eye(23,13,1)
        poly([(26,14),(29,16),(26,17)],tan)
        oval(10,15,10,7,haze);toe(16,25)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["limbcrest."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["animal","canopy","tree",name],
        theme=["rainforest","tropical"], file=f"portable/limbcrest/{name}.png",
        preview=f"portable/limbcrest/{name}.png", version="0.1.0", style="pixel-art",
        source="source/limbcrest.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"limbcrest.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Limbcrest   /   Canopy dwellers     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"limbcrest-v0.1.0-contact-sheet.png")

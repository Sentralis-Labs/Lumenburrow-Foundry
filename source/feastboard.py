"""Draw sixteen feastboard glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/feastboard")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["horn","smelt","stew","rye","skyr","carver","roots","cheese","jug","berries","platter","shank","salmon","comb","roll","tankard"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    coal,oak,cedar,sienna,honey,cream,flax,wine,berry,moss,leaf,lake,frost="#202137","#613143","#974532","#cf7134","#ffbc4c","#fff1b5","#efb77c","#9d3140","#fa5352","#285641","#75b542","#30718a","#72d7ce"
    def line(p,c,w=1):
        draw.line(p,c,width=w)
    def bowl(c,d):
        oval(4,10,24,16,c)
        rect(10,24,12,3,c)
        oval(4,8,24,13,d);oval(6,10,20,9,oak)
        rect(8,21,16,2,d);rect(15,21,3,2,cream)
    if name=="horn":
        poly([(3,10),(15,4),(17,16),(21,21),(27,19),(29,15),(28,23),(22,27),(14,25),(8,20)],sienna)
        poly([(5,10),(14,7),(15,17),(20,23),(25,23),(21,25),(14,22)],flax)
        line([(8,17),(16,13)],lake,3);line([(14,24),(18,20)],lake,3)
        oval(3,4,13,8,honey);oval(4,5,11,5,oak);rect(6,8,8,2,sienna)
        rect(27,14,3,5,honey)
    elif name=="smelt":
        for j in range(3):
            x=7+j*8;y=7+(j%2)*3
            poly([(x,y+11),(x-3,y+16),(x+3,y+16)],cedar)
            oval(x-3,y,7,13,lake);rect(x,y+1,2,10,frost)
            rect(x+1,y+2,2,2,coal);rect(x-3,y+6,6,1,flax)
        line([(4,4),(15,7),(27,4)],sienna,2)
        for x in [7,15,23]:rect(x-1,5,2,4,honey)
    elif name=="stew":
        bowl(lake,frost);oval(6,12,20,7,sienna)
        rect(9,13,4,3,honey);rect(18,14,4,3,cream);rect(14,12,3,3,leaf)
        line([(17,15),(26,4)],cedar,3)
        for x in [10,15]:line([(x,9),(x+1,6),(x,4)],flax)
    elif name=="rye":
        oval(3,8,25,17,cedar);oval(4,6,23,15,sienna)
        for x in [8,14,20]:
            line([(x,14),(x+4,9)],oak,3);line([(x,13),(x+3,9)],honey)
        oval(18,12,11,14,oak);oval(19,13,9,11,flax)
        for x,y in [(23,16),(21,19),(25,20)]:rect(x,y,2,1,sienna)
    elif name=="skyr":
        bowl(cedar,sienna)
        for x,y in [(7,10),(14,10),(12,6)]:oval(x,y,11,8,cream)
        for x,y in [(10,9),(16,7),(19,10)]:oval(x,y,5,5,wine);rect(x+1,y,3,3,berry)
        poly([(16,8),(9,7),(7,3),(13,4)],leaf)
    elif name=="carver":
        line([(7,25),(23,8)],oak,7);line([(6,24),(23,7)],sienna,4)
        oval(14,3,14,15,cedar);oval(15,3,13,13,honey);oval(17,4,10,10,sienna)
        oval(19,5,8,6,cedar)
        for i in [0,4]:line([(6+i,20-i),(11+i,25-i)],lake,2)
    elif name=="roots":
        for j in range(2):
            x=11+j*10
            poly([(x,13),(x-6,9),(x-6,4),(x,8),(x+4,3),(x+6,7)],moss)
            rect(x,6,2,8,leaf)
            oval(x-6,11,12,12,[wine,sienna][j]);oval(x-5,14,9,8,[berry,honey][j])
            line([(x,21),(x-2,26),(x+1,27)],[wine,sienna][j],2)
    elif name=="cheese":
        poly([(4,14),(17,6),(27,11),(27,23),(4,26)],sienna)
        poly([(4,14),(17,6),(27,11),(18,16)],honey)
        poly([(5,15),(18,17),(18,23),(5,24)],flax)
        rect(9,17,3,3,sienna);rect(14,21,2,2,sienna)
        line([(20,16),(25,13)],wine,2)
    elif name=="jug":
        oval(16,8,12,12,honey);oval(18,10,8,8,oak)
        rect(10,5,9,11,lake);oval(5,11,19,16,lake)
        oval(6,12,13,12,frost);rect(7,18,15,3,honey)
        rect(9,4,11,3,honey);rect(11,3,7,2,cedar)
        rect(11,18,3,3,cedar);rect(17,18,3,3,cedar)
    elif name=="berries":
        for j in range(3):
            for i in range(3-j):
                x,y=5+7*i+j*3,10+j*5
                oval(x,y,9,9,wine);oval(x+1,y,6,6,berry);rect(x+2,y+1,2,2,cream)
        poly([(16,11),(7,8),(5,3),(13,4)],moss)
        poly([(16,11),(17,5),(25,4),(22,10)],leaf)
    elif name=="platter":
        oval(3,8,26,17,oak);oval(3,6,26,17,honey);oval(5,8,22,13,cedar)
        oval(8,10,16,9,sienna)
        poly([(11,14),(15,11),(20,14),(15,17)],honey)
        rect(3,13,4,3,lake);rect(25,13,4,3,lake)
    elif name=="shank":
        line([(8,24),(17,15)],flax,5)
        oval(4,20,5,6,cream);oval(7,23,6,6,cream)
        oval(10,5,18,17,oak);oval(10,5,15,15,cedar);oval(11,5,13,10,sienna)
        for i in [0,4]:line([(14+i,8),(17+i,13)],honey,2)
        rect(9,23,3,3,cedar)
    elif name=="salmon":
        oval(4,6,24,20,lake);oval(5,6,22,17,berry)
        oval(10,10,12,10,cream);oval(13,12,6,6,cedar)
        poly([(15,15),(19,15),(22,27),(13,27)],cream)
        line([(9,10),(13,13)],wine,2);line([(19,12),(24,9)],wine,2)
    elif name=="comb":
        for x,y in [(5,5),(14,5),(10,13),(19,13)]:
            poly([(x,y+3),(x+4,y),(x+9,y+3),(x+9,y+8),(x+5,y+11),(x,y+8)],sienna)
            oval(x+2,y+2,6,7,honey);rect(x+4,y+3,3,2,cream)
        rect(13,22,3,5,sienna);rect(21,21,2,4,honey)
    elif name=="roll":
        oval(4,4,24,23,cedar);oval(4,4,22,20,honey)
        line([(6,17),(6,11),(11,7),(18,7),(23,12),(21,18),(16,21),(11,18),(11,13),(15,11),(18,14),(15,16)],sienna,3)
        rect(12,4,5,2,cream);rect(5,12,2,4,cream)
    else:
        poly([(4,8),(20,8),(26,27),(5,27)],lake)
        rect(6,12,13,14,frost)
        for j in range(4):
            x=6+4*j
            line([(x,9),(x+3,26)],lake,2)
        rect(4,7,17,3,oak);oval(3,4,19,6,honey)
        oval(5,5,14,4,cedar);line([(19,13),(26,11),(28,16),(24,20)],sienna,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["feastboard."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["feast","food","table",name],
        theme=["medieval","rural"], file=f"portable/feastboard/{name}.png",
        preview=f"portable/feastboard/{name}.png", version="0.1.0", style="pixel-art",
        source="source/feastboard.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"feastboard.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Feastboard   /   Hall supper     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"feastboard-v0.1.0-contact-sheet.png")

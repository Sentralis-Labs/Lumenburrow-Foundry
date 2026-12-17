"""Draw sixteen chimecrew sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/chimecrew")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["rector","choirmaster","geometer","herbalist","steward","scribe","reader","drummer","runner","probationer","whistler","ringer","owl","satchelcat","quillmouse","goose"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,bark,honey,peach,rose,brick,plum,blue,teal,mint,cream,gold,umber,clay,slate="#433454","#623546","#dc8543","#fca776","#ef6956","#b13b44","#754372","#375184","#217777","#65cfa2","#f7ca89","#ffc542","#874036","#b96242","#7496ba"
    ink="#231a34"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def eyes(y):
        for x in (13,19):
            rect(x,y,2,3,ink)
    if index<12:
        h=[9,9,10,10,11,11,12,13,14,13,14,14][index]
        skin=[peach,clay,honey,peach,clay,peach,honey,peach,clay,honey,peach,clay][index]
        hair=[slate,plum,bark,cream,umber,honey,brick,ink,umber,bark,clay,bark][index]
        coat=[brick,blue,plum,teal,brick,blue,teal,plum,blue,brick,teal,blue][index]
        for x in (11,18):
            rect(x,22,4,6,ink)
        w=[9,6,8,9,6,7,5,8,5,7,6,5][index]
        poly([(11,h+3),(21,h+3),(16+w,25),(16-w,25)],coat)
        line([(11,h+4),(16,h+8),(21,h+4)],gold)
        oval(9,h-5,15,12,hair)
        oval(10,h-3,13,9,skin)
        eyes(h)
        if name=="rector":
            poly([(10,12),(16,14),(22,12),(20,18),(16,21),(12,18)],cream)
            rect(8,5,17,3,blue);rect(11,3,11,3,brick)
            line([(6,27),(6,11)],honey);oval(4,9,5,5,gold)
        elif name=="choirmaster":
            for x in (8,20):oval(x,3,6,6,hair)
            rect(10,4,13,3,rose)
            line([(10,15),(6,20),(5,14)],blue,4);rect(4,12,4,4,skin)
            line([(6,13),(3,6)],cream,1)
            line([(21,16),(25,13)],gold,3)
        elif name=="geometer":
            poly([(7,8),(14,2),(22,4),(25,8)],blue)
            for x in (11,17):draw.rectangle((x,9,x+5,13),outline=gold)
            poly([(12,18),(22,16),(23,23),(12,24)],cream)
            line([(14,22),(17,19),(20,21),(14,22)],brick,1)
        elif name=="herbalist":
            oval(7,2,9,9,hair)
            rect(9,6,14,3,mint)
            rect(12,18,9,7,cream)
            line([(22,22),(26,13)],mint)
            oval(22,13,5,4,teal);oval(24,9,5,6,gold)
            rect(21,19,4,4,skin)
        elif name=="steward":
            oval(9,4,15,6,gold);rect(6,8,17,2,honey)
            rect(9,20,15,3,bark)
            for x in (9,14):rect(x,20,4,5,gold);rect(x+1,21,2,2,bark)
            line([(21,17),(26,20),(27,24)],brick,4)
        elif name=="scribe":
            for j in range(3):oval(6,11+4*j,5,6,hair)
            rect(9,7,12,2,teal)
            rect(15,18,10,7,bark);rect(16,18,8,5,cream)
            line([(18,22),(25,14)],ink)
            oval(24,10,4,7,mint)
        elif name=="reader":
            oval(10,5,11,6,hair)
            for s in [-1,1]:
                poly([(16,21),(16+8*s,18),(16+8*s,24),(16,26)],cream)
                line([(16,26),(16+8*s,24)],brick)
            rect(16,21,1,5,honey)
        elif name=="drummer":
            rect(10,9,14,3,rose);oval(20,5,7,7,hair)
            rect(9,20,15,6,brick)
            for x in [9,14,19]:line([(x,21),(x+2,25),(x+4,21)],gold,1)
            rect(9,19,15,2,cream)
            line([(8,15),(13,21)],honey);line([(24,14),(20,20)],honey)
        elif name=="runner":
            poly([(8,11),(11,6),(21,6),(26,12)],teal)
            line([(14,18),(5,15),(3,17)],rose,3)
            line([(20,19),(12,24)],gold);rect(6,20,7,6,umber);rect(7,21,5,2,honey)
        elif name=="probationer":
            oval(5,8,7,8,hair);oval(21,8,7,8,hair)
            rect(9,10,14,2,gold)
            rect(12,19,9,8,cream);rect(13,21,7,2,teal)
            rect(10,22,4,3,skin);rect(19,22,4,3,skin)
        elif name=="whistler":
            for x in (9,15,19):oval(x,6,6,7,hair)
            line([(15,17),(26,23)],gold,3)
            rect(18,18,3,4,skin);rect(23,20,3,4,skin)
            oval(24,7,4,3,rose);rect(27,4,1,5,rose)
        elif name=="ringer":
            poly([(9,12),(14,5),(24,6),(21,12)],plum)
            oval(22,5,5,5,gold)
            line([(12,20),(7,16)],blue,4)
            rect(6,12,3,6,bark);oval(4,9,7,6,gold);rect(3,14,9,2,honey)
    elif name=="owl":
        rect(11,24,4,4,gold);rect(18,24,4,4,gold)
        oval(7,10,19,16,bark);oval(11,13,11,12,honey)
        for x in [8,17]:
            poly([(x,13),(x,5),(x+8,12)],bark)
            oval(x,9,8,9,cream);rect(x+3,11,3,5,ink)
        poly([(14,17),(18,17),(16,20)],gold)
        rect(7,21,19,4,cream);rect(17,21,4,4,brick)
    elif name=="satchelcat":
        line([(13,22),(5,21),(4,13),(7,11)],honey,4)
        oval(9,12,13,15,honey)
        for x in [11,19]:
            rect(x,23,4,5,cream)
            poly([(x,11),(x+1,4),(x+6,10)],clay)
        oval(10,8,16,10,honey);eyes(11)
        rect(8,17,12,9,teal);rect(8,18,12,3,mint);rect(13,19,3,4,gold)
    elif name=="quillmouse":
        line([(14,24),(5,26),(3,23),(6,20)],rose)
        oval(8,16,13,12,slate);oval(12,13,13,10,slate)
        oval(9,10,9,9,plum);oval(11,12,5,5,rose)
        rect(19,16,2,3,ink);rect(24,18,3,2,bark)
        line([(22,27),(6,7)],gold)
        poly([(6,11),(3,3),(10,6),(12,13)],mint)
        rect(17,22,4,3,peach)
    else:
        for x in [10,17]:rect(x,22,3,6,honey)
        oval(5,15,18,9,cream);oval(18,6,9,10,cream)
        rect(19,11,5,10,cream);rect(22,9,2,3,ink);rect(24,13,6,3,gold)
        poly([(4,11),(16,17),(13,21),(7,20)],slate)
        rect(17,17,9,3,brick);rect(20,20,3,3,gold)
        oval(15,4,11,4,teal)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["chimecrew."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["school","character","village",name],
        theme=["medieval","fantasy"], file=f"portable/chimecrew/{name}.png",
        preview=f"portable/chimecrew/{name}.png", version="0.1.0", style="pixel-art",
        source="source/chimecrew.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"chimecrew.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#514163")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Chimecrew   /   Choir school     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"chimecrew-v0.1.0-contact-sheet.png")

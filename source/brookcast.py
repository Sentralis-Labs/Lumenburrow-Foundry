"""Draw sixteen brookcast sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/brookcast")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["creel","net","tackle","lures","pike","perch","catfish","trout","float","reel","boots","pail","rod","trap","bobbers","boat"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    bark,cedar,oak,reed,mint,river,ice,coral,olive,pearl="#302b40","#754336","#c57e45","#ffce7c","#a5dc93","#347786","#8ed8de","#e1684e","#698c51","#e9ede0"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w,joint="curve")
    def ovalrim(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),outline=c,width=2)
    oval(6,24,20,5,bark)
    if name=="creel":
        line([(7,18),(6,8),(19,4),(25,10),(23,21)],cedar,3)
        oval(5,10,22,17,oak);rect(5,13,22,9,oak)
        for y in (17,21):
            for x in range(7,24,5):
                rect(x,y,3,2,reed)
        oval(4,9,24,8,reed);oval(9,11,14,4,cedar)
        rect(14,14,4,7,cedar)
    elif name=="net":
        line([(5,27),(17,16)],oak,4)
        for j in range(3):
            line([(13+j*4,9),(17+j*4,15)],ice,1)
            line([(14+j*4,15),(18+j*4,8)],river,1)
        ovalrim(10,4,19,16,ice)
        line([(5,26),(9,22)],cedar,4)
    elif name=="tackle":
        rect(10,4,12,8,bark);rect(12,6,8,5,river)
        rect(4,10,24,16,teal);rect(3,9,26,7,coral)
        rect(6,11,20,1,reed)
        for x in (7,21):
            rect(x,14,4,6,pearl);rect(x+1,16,2,2,bark)
        rect(11,22,10,2,ice)
    elif name=="lures":
        rect(5,5,22,22,cedar);rect(6,6,20,18,oak)
        for j,c in enumerate((mint,coral,ice)):
            x=8+6*j
            rect(x+1,7,2,15,bark);oval(x,8+j*2,5,9,c)
            rect(x+1,10+j*2,3,2,pearl)
            rect(x,21,5,2,bark);rect(x+4,19,1,3,bark)
    elif name=="pike":
        poly([(3,14),(13,12),(22,12),(29,8),(26,16),(29,21),(20,18),(7,18),(3,17)],olive)
        poly([(17,13),(21,7),(23,13)],teal)
        rect(5,17,16,2,mint)
        rect(9,13,2,2,bark)
        for x in (13,17,21):
            rect(x,14,2,1,reed)
    elif name=="perch":
        poly([(8,14),(12,7),(15,10),(17,6),(21,14)],olive)
        oval(4,10,20,13,mint);poly([(21,16),(28,10),(28,21)],coral)
        for x in (12,16,20):
            rect(x,11,2,6,river)
        rect(7,14,3,3,bark);rect(12,20,5,3,coral)
    elif name=="catfish":
        line([(10,16),(20,13),(26,17)],river,7)
        oval(5,10,14,12,river);rect(6,17,10,3,ice)
        poly([(22,17),(27,12),(29,24)],river)
        line([(9,18),(4,20),(3,24)],teal)
        line([(11,19),(10,24)],teal)
        rect(7,13,3,2,pearl);rect(14,13,3,2,pearl)
    elif name=="trout":
        poly([(3,17),(10,11),(19,8),(25,10),(29,6),(27,12),(29,16),(23,14),(12,21),(6,21)],teal)
        line([(7,18),(20,12),(24,12)],coral)
        poly([(14,12),(13,6),(19,9)],river)
        poly([(15,17),(20,21),(21,14)],ice)
        rect(6,16,2,2,bark)
        for x,y in ((11,13),(15,11),(19,10)):
            rect(x,y,2,2,pearl)
    elif name=="float":
        line([(14,26),(17,4)],bark,3)
        oval(9,9,14,14,pearl);oval(9,7,14,11,red)
        rect(12,9,3,4,reed);rect(13,22,5,3,river)
        rect(16,4,3,4,coral)
    elif name=="reel":
        oval(4,4,23,23,bark);oval(6,6,19,19,river);ovalrim(8,8,15,15,ice)
        rect(13,14,13,3,reed);rect(24,13,4,8,cedar);rect(13,13,5,5,oak)
        rect(10,25,13,3,river)
    elif name=="boots":
        for x,y in ((5,4),(15,8)):
            rect(x,y,9,17,olive);oval(x,y-1,9,6,reed);oval(x+1,y,7,4,bark)
            rect(x,y+13,13,6,teal);rect(x,y+17,13,2,bark)
            rect(x+1,y+6,2,6,mint)
    elif name=="pail":
        line([(6,17),(8,7),(18,3),(25,12)],river)
        poly([(5,13),(27,13),(23,26),(9,26)],river)
        oval(5,8,22,10,pearl);oval(7,10,18,6,teal)
        rect(10,12,7,2,ice);rect(10,18,3,6,sky)
    elif name=="rod":
        line([(7,26),(12,12),(18,5),(24,5)],cedar,3)
        line([(24,6),(25,21),(21,21),(21,17)],river)
        oval(8,16,8,8,river);oval(10,18,4,4,ice)
        line([(5,27),(8,20)],oak,4)
    elif name=="trap":
        oval(4,6,24,20,oak)
        for y in (9,14,19):
            rect(8,y,16,2,reed)
        for x in (9,13,17,21):
            rect(x,8,2,15,cedar)
        oval(14,8,13,16,bark);ovalrim(13,7,15,18,reed)
        ovalrim(16,11,9,10,oak)
    elif name=="bobbers":
        for x,y in ((5,12),(13,6),(21,10)):
            rect(x+2,y-3,2,27-y,cedar);oval(x,y,6,12,reed)
            oval(x,y,6,7,coral);rect(x,y+7,6,2,river)
        rect(4,23,24,4,oak);rect(6,24,19,1,reed)
    elif name=="boat":
        poly([(16,3),(26,13),(24,26),(8,26),(6,13)],cedar)
        poly([(16,6),(23,14),(21,24),(11,24),(9,14)],oak)
        for y in (13,20):
            rect(7,y,18,2,reed)
        line([(3,8),(26,26)],river,3)
        line([(28,8),(6,26)],ice,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["brookcast."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["river","fishing","sprite",name],
        theme=["rural","water"], file=f"portable/brookcast/{name}.png",
        preview=f"portable/brookcast/{name}.png", version="0.1.0", style="pixel-art",
        source="source/brookcast.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"brookcast.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Brookcast   /   River fishing     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"brookcast-v0.1.0-contact-sheet.png")

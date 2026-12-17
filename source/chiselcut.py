"""Draw sixteen chiselcut glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/chiselcut")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["maul","point","wedge","saw","caliper","plumb","rasp","square","bust","scroll","keystone","wheel","divider","brush","mask","block"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    navy,blue,iron,silver,ivory,tan,oak,russet,pine,jade="#252038","#393f67","#656895","#a9b5dd","#f9f2dc","#e7b979","#714036","#ad6346","#196060","#47b9a6"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def dot(x,y,r,c):oval(x-r,y-r,r*2+1,r*2+1,c)
    def haft():
        line([(6,25),(21,10)],oak,6)
        line([(6,24),(20,10)],tan,2)
        line([(10,24),(7,21)],red,3)
    if name=="maul":
        haft()
        line([(12,6),(25,19)],blue,9)
        line([(13,5),(26,18)],iron,4)
        line([(10,8),(15,3)],silver,3)
    elif name=="point":
        poly([(4,27),(10,17),(21,6),(26,11),(15,22)],iron)
        line([(5,26),(23,8)],silver)
        line([(19,4),(27,12)],navy,4)
        line([(10,18),(15,23)],jade,4)
    elif name=="wedge":
        poly([(6,7),(17,7),(12,27)],blue)
        poly([(15,7),(25,7),(21,27)],iron)
        rect(10,5,11,4,russet)
        poly([(10,9),(21,9),(16,22)],tan)
        rect(6,13,3,9,silver)
    elif name=="saw":
        line([(5,22),(6,8),(25,8),(26,22)],oak,4)
        for j in range(5):rect(8+j*4,21,2,4,blue)
        rect(4,18,24,5,iron)
        rect(6,18,20,2,silver)
        rect(10,5,12,3,jade)
    elif name=="caliper":
        line([(9,24),(5,17),(15,5),(26,17),(22,24)],blue,4)
        line([(7,16),(24,16)],russet,3)
        dot(15,7,4,pine);dot(15,7,2,jade)
        rect(20,12,3,9,tan)
    elif name=="plumb":
        rect(14,4,3,13,oak)
        poly([(7,15),(16,10),(25,15),(16,28)],pine)
        poly([(16,10),(25,15),(16,28)],jade)
        rect(11,10,11,4,blue)
        rect(11,4,11,2,russet)
    elif name=="rasp":
        haft()
        line([(12,19),(24,7)],navy,9)
        line([(12,18),(24,6)],iron,6)
        for j in range(4):
            line([(11+j*3,16-j*3),(15+j*3,20-j*3)],silver)
    elif name=="square":
        rect(6,4,5,23,blue);rect(6,21,21,6,iron)
        line([(10,8),(23,21)],jade,4)
        for i in range(5):rect(10+3*i,22,1,3,navy)
    elif name=="bust":
        rect(7,24,18,4,blue)
        poly([(8,24),(10,19),(15,17),(12,9),(17,5),(23,10),(23,19),(18,19),(24,24)],iron)
        poly([(8,13),(12,6),(20,4),(24,10),(15,12),(11,17)],silver)
        rect(15,12,6,3,navy);rect(12,20,7,2,ivory)
    elif name=="scroll":
        rect(5,5,22,22,iron);rect(7,7,18,18,silver)
        line([(10,22),(10,12),(14,10),(21,10),(22,17),(19,20),(15,17),(16,14)],blue,3)
        rect(10,7,10,2,ivory)
    elif name=="keystone":
        poly([(5,5),(27,5),(21,27),(11,27)],iron)
        poly([(5,5),(24,5),(19,23),(12,23)],silver)
        poly([(11,9),(20,9),(16,18)],ivory)
        rect(7,5,17,3,jade)
    elif name=="wheel":
        dot(16,16,12,oak);dot(16,16,10,iron)
        for x,y in [(16,9),(22,19),(10,19)]:dot(x,y,2,silver)
        dot(16,16,4,navy);dot(16,16,2,tan)
    elif name=="divider":
        line([(6,25),(17,6),(24,25)],navy,4)
        line([(14,18),(27,18)],iron,3)
        rect(21,13,4,9,russet);dot(17,7,4,jade)
    elif name=="brush":
        line([(7,25),(19,13)],oak,6)
        poly([(12,13),(16,4),(27,4),(27,16),(20,20)],russet)
        line([(14,12),(21,19)],jade,4)
        for j in range(3):
            line([(17+j*3,10+j*3),(19+j*3,6+j*3)],tan)
    elif name=="mask":
        poly([(6,6),(26,6),(25,20),(16,27),(7,20)],blue)
        poly([(8,8),(24,8),(21,20),(16,24),(11,20)],silver)
        for x in (10,18):rect(x,12,5,3,navy)
        rect(14,19,5,2,pine)
    else:
        poly([(5,11),(14,5),(26,8),(28,21),(18,27),(4,24)],blue)
        poly([(5,11),(17,14),(18,27),(4,24)],iron)
        poly([(5,11),(14,5),(26,8),(17,14)],silver)
        line([(6,19),(10,16),(13,20),(16,18)],navy)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["chiselcut."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["quarry","marble","stonework",name],
        theme=["medieval","craft"], file=f"portable/chiselcut/{name}.png",
        preview=f"portable/chiselcut/{name}.png", version="0.1.0", style="pixel-art",
        source="source/chiselcut.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"chiselcut.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Chiselcut   /   Stone carving     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"chiselcut-v0.1.0-contact-sheet.png")

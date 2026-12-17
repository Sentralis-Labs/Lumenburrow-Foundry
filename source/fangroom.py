"""Draw sixteen fangroom sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/fangroom")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["coffer","chomp","clock","carpet","wardrobe","chair","mirror","door","hearth","portrait","lights","bed","key","bell","ghost","guest"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    black,plum,oak,rust,rose,blood,bronze,brass,ivory,slate,mint,lime,mauve="#171526","#493047","#603544","#87444b","#a54e50","#e35852","#c78356","#edbd71","#ffe5a3","#245461","#93daad","#c8df63","#9b6993"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def eye(x,y):
        oval(x-4,y-3,9,7,black)
        oval(x-3,y-2,7,5,lime)
        rect(x,y-2,1,5,black)
    def bite(x,y,n):
        rect(x,y,4*n,6,black)
        for j in range(n):
            u=x+j*4
            poly([(u,y),(u+2,y),(u+1,y+3)],ivory)
            poly([(u+2,y+5),(u+3,y+3),(u+3,y+5)],ivory)
    if name=="coffer":
        oval(4,10,24,14,rust)
        rect(4,16,24,12,oak)
        for x in (6,23):rect(x,13,3,15,bronze)
        rect(4,18,24,2,black)
        rect(13,17,6,6,brass)
        rect(15,19,2,3,black)
    elif name=="chomp":
        rect(4,16,24,12,rust)
        poly([(4,16),(6,8),(24,4),(27,12)],bronze)
        bite(4,15,6)
        eye(15,11)
        line([(14,19),(15,24),(22,25),(26,22)],blood,3)
    elif name=="clock":
        rect(10,10,12,18,oak)
        rect(7,25,18,3,bronze)
        oval(7,3,18,15,rust)
        oval(9,4,14,12,brass)
        eye(16,10)
        line([(16,16),(14,22)],brass)
        oval(11,20,6,5,brass)
    elif name=="carpet":
        poly([(3,26),(5,12),(10,6),(18,7),(23,17),(29,22),(27,27),(9,28)],rose)
        line([(5,23),(8,13),(13,9),(20,15),(22,19),(27,22)],brass)
        eye(13,13)
        bite(7,18,4)
    elif name=="wardrobe":
        rect(4,6,24,22,rust)
        rect(12,8,8,20,black)
        for x in (6,21):rect(x,9,5,16,bronze)
        rect(3,4,26,4,brass)
        eye(16,14)
        line([(16,20),(12,26),(6,27)],mint,3)
    elif name=="chair":
        for x in (5,23):rect(x,13,4,15,bronze)
        rect(8,6,16,16,rose)
        oval(8,3,16,10,rust)
        eye(16,9)
        bite(8,16,4)
    elif name=="mirror":
        oval(6,3,20,23,brass)
        oval(8,5,16,19,slate)
        oval(11,8,10,12,mint)
        for x in (12,17):rect(x,13,3,4,black)
        rect(4,25,24,3,bronze)
    elif name=="door":
        rect(5,5,22,23,bronze)
        rect(8,8,16,20,black)
        poly([(8,8),(18,12),(18,25),(8,28)],rust)
        rect(14,17,3,3,brass)
        eye(16,6)
    elif name=="hearth":
        poly([(8,17),(13,4),(23,4),(21,9),(24,17)],rust)
        rect(4,14,24,14,oak)
        rect(3,12,26,4,bronze)
        oval(8,15,16,13,black)
        rect(8,21,16,7,black)
        poly([(10,27),(11,19),(14,23),(18,16),(22,27)],mint)
        oval(13,23,6,5,lime)
    elif name=="portrait":
        rect(5,3,22,25,brass)
        rect(7,5,18,21,plum)
        oval(9,7,14,14,mauve)
        poly([(9,25),(16,15),(23,25)],black)
        eye(16,13)
    elif name=="lights":
        rect(15,3,2,23,bronze)
        line([(5,16),(9,23),(16,25),(23,23),(27,16)],brass,3)
        for x,y in [(5,17),(11,22),(21,22),(27,17)]:
            rect(x-1,y-6,3,7,ivory)
            oval(x-2,y-10,5,5,mint)
    elif name=="bed":
        for x in (5,24):rect(x,6,3,22,bronze)
        poly([(3,12),(16,3),(29,12)],rose)
        rect(6,17,20,7,plum)
        rect(7,16,8,4,ivory)
        rect(14,16,12,7,blood)
        rect(5,23,22,2,brass)
    elif name=="key":
        oval(12,5,15,14,brass)
        eye(19,12)
        line([(17,15),(5,27)],brass,4)
        line([(8,22),(14,27)],brass,3)
    elif name=="bell":
        rect(4,23,24,5,oak)
        rect(14,8,4,6,oak)
        rect(11,7,10,3,bronze)
        oval(6,11,20,14,brass)
        eye(16,18)
        rect(4,22,24,2,bronze)
    elif name=="ghost":
        oval(7,4,18,20,mint)
        poly([(7,13),(24,15),(27,25),(20,22),(15,28),(10,23),(4,26)],mint)
        for x in (11,18):rect(x,11,3,6,black)
        oval(14,18,4,4,slate)
    else:
        line([(5,24),(11,25),(16,18),(22,21),(25,27)],black,4)
        line([(14,19),(18,12)],mauve,7)
        line([(6,12),(10,16),(19,13),(24,17),(28,11)],rose,3)
        oval(14,3,11,10,brass)
        rect(16,6,3,3,ivory)
        rect(17,7,2,2,black)
        rect(20,9,4,3,black)
        rect(12,3,11,3,oak)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["fangroom."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["haunted","mimic","furniture",name],
        theme=["fantasy","dungeon"], file=f"portable/fangroom/{name}.png",
        preview=f"portable/fangroom/{name}.png", version="0.1.0", style="pixel-art",
        source="source/fangroom.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"fangroom.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Fangroom   /   Midnight lodgings     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"fangroom-v0.1.0-contact-sheet.png")

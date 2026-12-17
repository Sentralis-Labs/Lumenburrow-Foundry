"""Draw sixteen mothsigil glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/mothsigil")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["cloak","songstone","flute","compass","brooch","crown","harp","hourglass","conch","vial","gauntlet","lantern","key","scroll","mirror","boots"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    plum,indigo,blue,pool,wave,ice,reed,leaf,peach,coral,brick,bark="#382c56","#4e4b89","#497fb8","#339ca3","#60d6bc","#c4edeb","#b6ca68","#598658","#ffc389","#fa784f","#a75550","#644253"
    def d(x,y,r,c):
        oval(x-r,y-r,2*r+1,2*r+1,c)
    def ln(p,c,w=2):
        draw.line(p,c,width=w)
    def eye(x,y):
        d(x,y,2,plum);rect(x,y-1,1,1,ice)
    def glint(x,y):
        rect(x-2,y,5,1,ice);rect(x,y-2,1,5,ice)
    def gem(x,y,c):
        poly([(x,y-5),(x+4,y),(x,y+5),(x-4,y)],plum)
        poly([(x,y-4),(x+3,y),(x,y+3),(x-3,y)],c)
        rect(x-1,y-2,2,2,ice)
    if name=="cloak":
        for s in [-1,1]:
            poly([(16,7),(16+s*9,10),(16+s*13,24),(16+s*7,22),(16+s*3,28),(16,24)],indigo)
            ln([(16+s*5,11),(16+s*9,20)],blue,3)
            d(16+s*8,18,2,wave)
        d(16,8,6,pool);d(16,9,4,plum);gem(16,13,peach)
    elif name=="songstone":
        poly([(4,24),(8,8),(17,4),(24,9),(27,24),(17,28)],blue)
        poly([(9,23),(12,10),(19,7),(23,24)],indigo)
        ln([(15,19),(15,12),(22,10),(22,16)],ice)
        d(13,20,2,wave);d(20,17,2,wave);glint(7,8)
    elif name=="flute":
        ln([(6,25),(24,7)],brick,7)
        ln([(5,24),(23,6)],peach,4)
        for j in range(4):
            d(11+j*3,19-j*3,1,bark)
        for x,y in [(7,23),(22,8)]: ln([(x-2,y-2),(x+3,y+3)],wave)
        glint(24,16);glint(14,6)
    elif name=="compass":
        d(16,17,12,brick);d(16,17,10,peach);d(16,17,8,pool)
        poly([(10,23),(14,14),(23,10),(18,19)],ice)
        d(16,17,2,plum)
        oval(6,3,9,5,leaf);oval(15,2,9,6,reed)
    elif name=="brooch":
        for s in [-1,1]:
            poly([(16,14),(16+s*12,5),(16+s*11,17),(16+s*6,23),(16,20)],indigo)
            poly([(16,15),(16+s*10,9),(16+s*8,16)],wave)
            d(16+s*6,18,2,peach)
            ln([(16,14),(16+s*4,5)],bark)
        gem(16,16,coral);gem(16,24,blue)
    elif name=="crown":
        for s in [-1,1]:
            ln([(16,23),(16+8*s,21),(16+11*s,8)],coral,4)
            ln([(16+8*s,17),(16+5*s,13),(16+5*s,9)],brick,3)
            d(16+11*s,8,2,pool)
        rect(14,5,4,18,coral);rect(6,21,21,5,brick)
        gem(16,19,wave);d(16,6,3,peach)
    elif name=="harp":
        for j in range(4):
            rect(10+4*j,12-j,1,14,brick)
        ln([(7,7),(7,24),(22,25),(27,7),(20,10),(12,9),(7,7)],leaf,4)
        oval(3,6,10,5,reed);oval(20,16,9,4,reed);gem(10,23,coral)
    elif name=="hourglass":
        poly([(7,7),(25,7),(17,16),(25,25),(7,25),(15,16)],pool)
        poly([(11,9),(21,9),(16,15)],peach)
        poly([(9,24),(16,18),(23,24)],peach)
        for y in (4,25): rect(5,y,22,4,bark);rect(8,y,16,2,coral)
        rect(16,14,1,6,brick);glint(25,14)
    elif name=="conch":
        poly([(3,17),(9,7),(19,4),(27,9),(28,19),(20,26),(6,27),(12,22)],coral)
        d(17,14,8,peach);d(17,14,5,brick);d(18,13,3,coral);glint(11,9)
        ln([(7,26),(17,24),(24,19)],ice)
    elif name=="vial":
        ln([(10,6),(5,15),(11,24),(21,24),(26,15),(21,6)],brick,3)
        rect(13,5,6,10,ice);rect(12,4,8,4,peach)
        d(16,18,7,blue);d(16,20,5,wave);glint(14,16)
        gem(16,24,coral)
    elif name=="gauntlet":
        rect(9,11,14,13,indigo)
        for j in range(4):
            y=[7,4,5,8][j]
            rect(8+j*4,y,3,15-y,blue);rect(8+j*4,y,3,3,ice)
        ln([(11,21),(5,14)],blue,5)
        rect(8,22,17,6,pool);rect(9,25,15,2,wave)
        gem(16,17,peach)
    elif name=="lantern":
        d(16,8,5,brick);d(16,8,3,plum)
        rect(8,10,16,16,pool);rect(11,13,10,10,peach)
        poly([(12,22),(18,13),(20,22)],coral)
        poly([(5,13),(16,6),(27,13)],wave)
        rect(6,24,20,4,blue);glint(14,19)
    elif name=="key":
        d(10,10,7,bark);d(10,10,5,peach)
        ln([(12,12),(26,26)],brick,5)
        ln([(12,12),(26,26)],peach,2)
        for i in (20,25):
            ln([(i,i),(i+3,i-3)],bark,3)
        gem(10,10,blue)
    elif name=="scroll":
        rect(8,7,16,17,peach)
        for y in (6,23):
            rect(4,y,24,4,bark);rect(7,y,18,3,brick)
        ln([(10,10),(22,20)],coral,3)
        ln([(10,20),(22,10)],coral,3)
        gem(16,15,wave)
    elif name=="mirror":
        rect(14,20,4,9,bark);d(16,12,10,brick)
        d(16,12,8,pool);d(16,12,6,wave)
        ln([(12,13),(17,8)],ice)
        ln([(16,16),(20,12)],ice)
        gem(16,22,coral)
    elif name=="boots":
        for x,y,c in [(12,5,indigo),(4,9,blue)]:
            rect(x,y,10,15,c);rect(x,y,11,3,pool)
            rect(x,y+12,16,6,c);rect(x,y+17,17,2,plum)
            for j in (4,7,10):
                rect(x+5,y+j,6,1,peach)
        gem(7,18,coral)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["mothsigil."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["quest","treasure","inventory",name],
        theme=["medieval","fantasy"], file=f"portable/mothsigil/{name}.png",
        preview=f"portable/mothsigil/{name}.png", version="0.1.0", style="pixel-art",
        source="source/mothsigil.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"mothsigil.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Mothsigil   /   Quest rewards     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"mothsigil-v0.1.0-contact-sheet.png")

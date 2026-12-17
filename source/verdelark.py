"""Draw sixteen verdelark sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/verdelark")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["toucan","dartfrog","armadillo","sloth","treesnake","tapir","leafbug","macaw","jaguar","monkey","caiman","morpho","anteater","basilisk","coati","hornbill"]):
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
    if name=="toucan":
        rect(11,21,2,6,peach);rect(16,20,2,7,peach)
        poly([(3,25),(8,12),(18,9),(21,18),(13,22)],plum)
        oval(7,14,9,5,indigo);oval(14,9,6,10,ice)
        d(15,9,6,indigo);d(16,9,4,reed);eye(16,8)
        poly([(19,5),(25,5),(29,9),(29,14),(26,12),(19,12)],coral)
        rect(19,6,7,3,peach);rect(26,10,3,3,brick)
    elif name=="dartfrog":
        ln([(7,25),(4,17),(10,14),(14,23),(8,26)],blue,4)
        oval(8,12,16,11,wave);d(21,13,6,pool)
        d(21,10,4,ice);eye(22,10)
        ln([(15,18),(20,26),(26,26)],blue,3)
        for x,y in [(11,16),(6,18),(16,14),(13,20),(20,24)]:
            d(x,y,1,plum)
        rect(22,16,6,1,plum)
    elif name=="armadillo":
        ln([(3,25),(8,18),(11,17)],brick,3)
        for x in (9,17):
            rect(x,21,3,6,bark)
        oval(5,9,18,15,brick)
        for x in range(9,19,3):
            ln([(x,11),(x-1,16),(x,21)],peach)
        poly([(18,14),(20,8),(23,14),(29,23),(19,22)],coral)
        eye(22,17);d(27,22,1,plum)
    elif name=="sloth":
        ln([(4,9),(26,6)],brick,4)
        oval(5,11,19,15,bark)
        for x in (7,14):
            ln([(x+3,19),(x,10),(x+2,6)],brick,5)
            rect(x,5,4,2,peach)
        d(21,18,7,peach)
        for x in (18,24):
            d(x,17,2,bark);rect(x-1,17,2,1,ice)
        ln([(19,21),(21,22),(23,21)],plum,1)
    elif name=="treesnake":
        ln([(3,24),(13,20),(27,20)],bark,4)
        ln([(4,18),(8,23),(12,15),(16,23),(20,14),(16,9),(20,6)],leaf,5)
        d(21,8,5,reed);eye(22,7)
        ln([(25,10),(28,11),(29,13)],coral,1)
        for x in (7,15):
            rect(x,20,3,2,wave)
    elif name=="tapir":
        for x in (6,11,17,20):
            rect(x,19,3,8,plum)
        oval(4,10,19,13,plum);oval(5,10,11,12,ice)
        rect(7,19,9,3,wave)
        d(21,13,6,plum);d(19,7,3,ice);d(19,7,2,indigo)
        ln([(24,12),(27,20),(25,23)],plum,4)
        d(23,12,1,peach)
    elif name=="leafbug":
        for j in range(3):
            for s in (-1,1):
                ln([(16,11+4*j),(16+8*s,7+6*j),(16+11*s,11+7*j)],leaf)
        poly([(16,8),(9,14),(10,21),(16,28),(21,21),(23,14)],reed)
        ln([(16,11),(16,26)],leaf)
        for s in (-1,1):
            ln([(16,18),(16+s*5,14)],leaf)
            ln([(16,9),(16+s*4,3)],plum,1)
        d(16,9,3,leaf);d(17,8,1,peach)
    elif name=="macaw":
        poly([(4,28),(9,11),(20,11),(17,20)],blue)
        rect(16,20,3,7,bark)
        oval(9,8,13,15,coral);oval(7,13,11,8,peach)
        oval(6,17,9,5,blue);d(19,9,6,coral)
        d(21,10,4,ice);eye(21,9)
        poly([(24,8),(28,10),(26,16),(24,13)],plum)
    elif name=="jaguar":
        ln([(10,18),(5,16),(4,10),(7,8)],peach,3)
        for x in (9,13,19,23):
            rect(x,19,3,8,peach);rect(x,26,4,2,bark)
        oval(7,12,18,11,peach)
        for x in (18,25):
            d(x,8,3,bark)
        d(22,13,6,peach);eye(24,12)
        rect(24,15,5,3,ice);d(28,15,1,bark)
        for x,y in [(10,16),(13,19),(16,15),(19,18),(20,12),(22,22)]:
            d(x,y,1,bark)
    elif name=="monkey":
        ln([(14,21),(5,20),(4,12),(8,9),(11,13),(8,15)],bark,3)
        oval(12,14,12,13,brick)
        d(13,11,4,coral);d(24,10,4,coral)
        d(18,11,7,bark);oval(13,9,12,8,peach)
        eye(16,11);eye(22,11)
        ln([(20,18),(22,23),(27,19)],bark,3)
        rect(17,25,7,3,peach)
    elif name=="caiman":
        poly([(3,12),(9,19),(17,15),(24,19),(29,19),(28,24),(9,24),(4,21)],leaf)
        for x in (10,16):
            ln([(x,21),(x-2,26),(x+3,26)],reed,3)
        for x in (9,13,17):
            poly([(x-2,18),(x,12),(x+2,18)],reed)
        d(21,16,4,peach);eye(22,16)
        rect(22,21,7,1,plum)
        for x in (22,25,28):
            rect(x,22,1,2,ice)
    elif name=="morpho":
        for s in (-1,1):
            def wing(p,c):
                poly([(16+s*x,y) for x,y in p],c)
            wing([(0,13),(12,4),(13,13),(9,17),(12,21),(8,27),(2,25)],plum)
            wing([(1,14),(11,7),(10,14),(2,17)],pool)
            wing([(1,17),(9,19),(8,24),(4,23)],blue)
            ln([(16,14),(16+s*4,8)],bark,1)
            d(16+s*7,21,1,ice)
        rect(15,12,3,11,plum)
    elif name=="anteater":
        poly([(3,23),(3,13),(7,9),(15,17),(12,22)],bark)
        for x in (11,18):
            rect(x,18,4,9,bark)
        oval(9,11,14,11,brick)
        poly([(16,11),(22,12),(29,23),(22,20)],peach)
        ln([(10,13),(18,20),(21,15)],ice,3)
        d(21,14,1,plum);d(28,22,1,plum)
    elif name=="basilisk":
        ln([(4,24),(11,20),(23,13)],leaf,4)
        poly([(8,20),(14,10),(17,15),(18,6),(22,12),(22,20)],reed)
        d(23,13,5,leaf);eye(25,12)
        for x in (12,21):
            ln([(x,18),(x-3,23),(x+3,27)],pool,3)
        rect(21,16,7,1,peach)
    elif name=="coati":
        ln([(10,19),(6,11),(10,4)],brick,5)
        for y in (7,12,16):
            rect(6,y,5,2,peach)
        oval(8,14,15,10,brick)
        for x in (11,18):
            rect(x,21,3,7,bark)
        d(20,11,3,bark);d(22,16,5,coral)
        poly([(20,17),(25,14),(29,21),(23,21)],ice)
        eye(23,15);d(28,20,1,plum)
    elif name=="hornbill":
        rect(14,19,3,8,bark)
        poly([(3,26),(11,10),(20,12),(20,21)],plum)
        oval(8,15,10,6,indigo);rect(6,21,6,2,ice)
        d(17,10,6,plum);eye(17,10)
        oval(19,4,8,5,coral)
        poly([(20,8),(27,8),(29,16),(25,13),(20,13)],peach)
        rect(23,8,4,2,brick)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["verdelark."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["wildlife","rainforest","fauna",name],
        theme=["nature","tropical"], file=f"portable/verdelark/{name}.png",
        preview=f"portable/verdelark/{name}.png", version="0.1.0", style="pixel-art",
        source="source/verdelark.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"verdelark.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Verdelark   /   Rainforest creatures     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"verdelark-v0.1.0-contact-sheet.png")

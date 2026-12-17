"""Draw sixteen miredawn sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/miredawn")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["rail","egret","coot","grebe","muskrat","otter","shrew","mink","diver","dragonfly","strider","mayfly","stickleback","loach","tadpole","lamprey"]):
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
    if name=="rail":
        for x in (11,17):
            ln([(x,18),(x-1,26),(x+3,27)],coral)
        poly([(4,10),(13,14),(20,11),(19,21),(10,22)],blue)
        oval(6,14,11,7,indigo);d(20,11,5,brick);eye(21,10)
        poly([(24,10),(29,13),(24,13)],peach)
    elif name=="egret":
        ln([(11,17),(9,27),(13,27)],peach)
        ln([(10,19),(17,24),(15,27)],coral)
        oval(4,13,15,8,ice);oval(5,15,10,4,wave)
        ln([(17,16),(13,10),(20,6)],ice,4)
        d(20,6,4,ice);eye(20,5)
        poly([(23,5),(29,7),(23,8)],coral)
    elif name=="coot":
        rect(4,25,23,1,blue);oval(5,14,19,10,plum)
        oval(7,16,11,6,indigo);d(21,12,5,plum)
        rect(23,8,3,7,ice);rect(24,13,5,2,ice);d(21,11,1,coral)
    elif name=="grebe":
        rect(4,24,22,2,pool)
        oval(4,16,20,8,bark);oval(5,17,14,5,brick)
        ln([(19,20),(21,11)],peach,4)
        poly([(18,14),(14,6),(20,9),(22,4),(25,13)],plum)
        d(21,13,4,coral);eye(22,12);rect(25,13,5,2,peach)
    elif name=="muskrat":
        ln([(4,25),(3,21),(10,19)],brick)
        oval(7,10,17,16,bark);oval(12,16,13,10,brick)
        d(21,15,6,bark);d(18,9,3,brick)
        oval(21,16,8,5,peach);eye(23,13)
        rect(26,16,3,2,plum);rect(15,25,10,2,coral)
    elif name=="otter":
        ln([(4,24),(13,23),(19,16)],bark,5)
        oval(9,17,14,9,brick);oval(14,15,9,10,peach)
        d(19,12,6,brick);d(14,8,2,bark);d(23,8,2,bark)
        oval(15,13,9,4,peach);rect(18,13,3,2,plum)
        for x in (16,22):
            rect(x,10,2,2,plum)
        d(14,20,2,bark);d(22,20,2,bark)
    elif name=="shrew":
        ln([(3,19),(5,24),(11,24)],peach)
        oval(8,14,14,12,indigo)
        poly([(14,15),(21,16),(28,23),(14,24)],blue)
        d(15,14,3,indigo);eye(20,19);d(27,23,1,coral)
        rect(12,25,5,2,peach)
    elif name=="mink":
        ln([(4,13),(7,19),(13,21)],plum,4)
        oval(8,17,17,7,indigo)
        for x in (11,21):
            rect(x,21,4,6,plum)
        d(22,14,5,indigo);d(19,9,2,plum)
        rect(22,16,7,3,peach);eye(24,13)
    elif name=="diver":
        for s in (-1,1):
            ln([(16+s*5,16),(16+s*11,23),(16+s*12,26)],wave)
            ln([(16+s*4,13),(16+s*10,8)],blue)
        oval(7,6,18,22,reed);oval(9,7,14,19,plum)
        rect(10,11,12,2,pool);rect(15,11,2,14,pool)
        rect(18,15,2,6,blue)
    elif name=="dragonfly":
        poly([(20,16),(7,6),(15,5),(21,11)],wave)
        poly([(21,15),(12,3),(19,4),(24,14)],ice)
        ln([(4,17),(18,15),(23,16)],blue,4)
        for x in (6,10,14):
            rect(x,15,1,4,wave)
        d(21,15,4,pool);d(25,14,4,reed);eye(26,13)
        ln([(20,18),(23,23),(26,22)],indigo)
    elif name=="strider":
        for s in (-1,1):
            ln([(14,18),(8,18+s*7),(4,18+s*7)],blue)
            ln([(19,16),(24,16+s*9),(28,16+s*9)],blue)
            ln([(20,16),(26,16+s*4)],pool)
        oval(6,15,18,5,plum);d(22,16,3,brick)
        rect(13,15,5,2,peach)
    elif name=="mayfly":
        for y in (13,20,25):
            ln([(4,y),(15,17)],pool,1)
        oval(10,5,9,13,wave);oval(16,4,6,14,ice)
        ln([(11,17),(21,17),(27,22)],coral,3)
        d(22,16,3,peach);eye(23,15)
    elif name=="stickleback":
        poly([(4,10),(10,15),(21,11),(28,17),(19,23),(11,19),(4,24)],pool)
        for i in (13,17,21):
            poly([(i,14),(i-2,8),(i+2,14)],reed)
        oval(12,15,13,6,coral);eye(23,15)
    elif name=="loach":
        ln([(5,11),(9,19),(18,18),(25,21)],peach,6)
        for x in (10,15,20):
            ln([(x,16),(x+1,20)],brick)
        eye(24,19);ln([(23,22),(27,26)],brick,1)
        poly([(4,15),(3,7),(11,8)],coral)
    elif name=="tadpole":
        ln([(3,10),(5,18),(15,22),(22,17)],wave,4)
        ln([(4,13),(6,18),(16,21)],indigo)
        d(21,15,7,blue);eye(25,13);rect(18,10,4,2,wave)
    elif name=="lamprey":
        ln([(4,23),(14,19),(12,12),(20,9),(24,14)],indigo,5)
        d(23,16,6,peach);d(23,16,4,brick);d(23,16,2,plum)
        rect(10,11,3,2,wave)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["miredawn."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["wildlife","wetland","creature",name],
        theme=["nature","marsh"], file=f"portable/miredawn/{name}.png",
        preview=f"portable/miredawn/{name}.png", version="0.1.0", style="pixel-art",
        source="source/miredawn.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"miredawn.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Miredawn   /   Twilight wetlands     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"miredawn-v0.1.0-contact-sheet.png")

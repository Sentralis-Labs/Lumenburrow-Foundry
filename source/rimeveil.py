"""Draw sixteen rimeveil sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/rimeveil")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["cluster","spire","bridge","pool","vent","block","fossil","chimney","marker","drill","probe","beacon","fronds","lily","morels","lichen"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    deep,blue,cyan,pale,white,coal,fir,amber,verm,plum="#2e3165","#4369b3","#42bdda","#a3eef3","#edfff7","#34334b","#24747a","#ffc868","#d45337","#934c96"
    def stroke(p,c,w=2):
        draw.line(p,c,width=w)
    def shard(x,y,dx,h,r):
        poly([(x-r,y),(x-r,y-h//2),(x+dx,y-h),(x+r,y-h//3),(x+r,y)],blue)
        poly([(x-r,y-h//2),(x+dx,y-h),(x,y),(x-r,y)],cyan)
        stroke([(x-r,y-h//2),(x+dx,y-h),(x+1,y-h//2)],white,1)
    def drift():
        oval(4,23,24,5,blue);oval(5,21,20,5,pale);rect(9,21,9,2,white)
    if name=="cluster":
        shard(10,25,-6,14,5);shard(16,25,2,22,6);shard(22,26,6,17,4);drift()
    elif name=="spire":
        shard(16,27,-5,24,8)
        stroke([(9,22),(21,15),(16,22),(23,19)],pale,1)
    elif name=="bridge":
        poly([(3,27),(4,14),(10,7),(22,7),(28,14),(28,27),(22,27),(20,15),(12,15),(9,27)],blue)
        stroke([(5,23),(6,14),(11,9),(22,9),(26,14)],cyan,4)
        stroke([(4,14),(10,7),(22,7),(27,13)],white)
        poly([(14,13),(18,13),(16,21)],pale)
    elif name=="pool":
        oval(3,15,26,13,blue);oval(3,13,26,13,white);oval(6,15,20,9,deep)
        stroke([(6,20),(13,20),(16,17),(23,17)],cyan)
        rect(16,21,6,1,pale)
    elif name=="vent":
        shard(12,26,-3,11,6);shard(20,26,3,11,6)
        oval(8,14,16,7,pale);oval(11,16,10,4,deep)
        for x,y in ((14,11),(18,7),(12,4)):
            oval(x-2,y-1,5,4,cyan);rect(x-1,y-1,2,1,white)
    elif name=="block":
        poly([(5,10),(18,5),(27,10),(27,22),(14,27),(5,23)],blue)
        poly([(5,10),(14,15),(14,27),(5,23)],cyan)
        poly([(5,10),(18,5),(27,10),(14,15)],pale)
        stroke([(6,10),(14,14),(26,10)],white)
        stroke([(19,13),(16,17),(21,18),(18,22)],deep,1)
    elif name=="fossil":
        oval(4,8,24,20,blue);oval(5,7,21,18,fir)
        stroke([(8,19),(13,13),(21,13),(23,18),(17,21),(13,18),(17,16)],pale)
        rect(8,14,3,2,white)
    elif name=="chimney":
        for x,h in [(6,12),(20,17),(12,22)]:
            rect(x,27-h,8,h,blue);rect(x,27-h,3,h,cyan)
            oval(x-1,25-h,10,6,pale);oval(x+1,26-h,6,3,deep)
        drift()
    elif name=="marker":
        rect(10,4,3,22,coal);rect(10,4,1,20,pale);poly([(13,4),(27,8),(13,14)],verm)
        rect(14,7,5,2,amber);drift()
    elif name=="drill":
        rect(14,9,4,18,coal);rect(15,9,1,18,pale)
        for y in range(12,26,4):
            stroke([(11,y+2),(20,y-1)],cyan)
        rect(7,4,18,6,verm);rect(9,5,10,2,amber);rect(21,6,6,5,coal)
    elif name=="probe":
        stroke([(5,26),(15,10),(26,26)],coal,3);stroke([(5,26),(15,10),(26,26)],cyan,1);rect(14,11,3,16,verm)
        rect(8,6,16,7,amber);rect(6,5,5,9,deep);rect(22,5,5,9,fir)
        rect(12,7,6,2,white)
    elif name=="beacon":
        poly([(9,22),(12,8),(20,8),(23,22)],verm)
        rect(12,13,8,7,amber);rect(13,14,4,4,white)
        rect(7,22,18,5,coal);rect(10,23,11,2,blue)
        for p in [[(16,3),(16,6)],[(5,7),(8,10)],[(23,10),(26,7)]]:
            stroke(p,amber)
    elif name=="fronds":
        for s in [-1,1]:
            for j in range(3):
                x=16+s*(4+j*4)
                poly([(16,27),(x,5+j*5),(x-s*5,11+j*5)],fir)
                stroke([(16,26),(x,5+j*5)],cyan,1)
                rect(x-1,4+j*5,3,3,pale)
        drift()
    elif name=="lily":
        oval(5,21,22,7,fir)
        for x,y in ((16,5),(6,10),(26,10),(9,16),(23,16)):
            poly([(16,23),(x-3,y+4),(x,y),(x+2,y+3)],plum)
            stroke([(x,y),(16,21)],pale,1)
        oval(12,16,9,6,amber)
    elif name=="morels":
        for x,y,r in ((12,5,7),(22,14,5)):
            rect(x-2,y+6,5,21-y,pale);oval(x-r,y,r*2,10,plum)
            rect(x-r,y+7,r*2,3,deep);rect(x-2,y+2,3,2,white)
        drift()
    elif name=="lichen":
        oval(3,16,26,12,deep)
        for x,y in [(8,17),(23,16),(14,13),(19,20),(10,22)]:
            oval(x-4,y-5,9,9,fir);oval(x-3,y-5,7,6,cyan)
            rect(x-1,y-4,3,2,white)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["rimeveil."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["ice","cavern","exploration",name],
        theme=["fantasy","underground"], file=f"portable/rimeveil/{name}.png",
        preview=f"portable/rimeveil/{name}.png", version="0.1.0", style="pixel-art",
        source="source/rimeveil.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"rimeveil.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Rimeveil   /   Glacial cave     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"rimeveil-v0.1.0-contact-sheet.png")

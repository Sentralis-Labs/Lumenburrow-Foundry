"""Draw sixteen bullseye sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/bullseye")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["target","bow","armguard","quiver","arrow","feather","flag","line","stand","tent","beads","medal","cup","wind","glove","scores"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,soil,wood,cream,sun,pink,red,berry,sage,moss,teal,plum="#452130","#6e3741","#b66845","#ffe8b8","#ffb834","#ff9696","#e84455","#941c4b","#95b545","#438660","#2a5856","#894168"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    cherry,leaf,dark,blue,yellow,lightwood,leather,paper="#c73a4a","#267c54","#2e2141","#3b66a4","#ffc547","#d6894e","#874130","#fff6d7"
    def disc(u,v,r,c):oval(u-r,v-r,r*2+1,r*2+1,c)
    def aim(f):
        for j,c in enumerate((leather,paper,dark,blue,cherry,yellow)):disc(16,16,12-2*j,c)
        line([(16,16),(20+f,20+f)],lightwood)
        rect(19+f,19+f,3,3,leaf)
    if name=="target":aim(0)
    elif name=="bow":
        line([(5,5),(17,9),(22,16),(17,22),(5,27)],lightwood,3)
        line([(5,5),(5,27)],paper,1);rect(19,13,5,7,leather)
    elif name=="armguard":
        poly([(7,7),(24,4),(21,25),(11,27)],leather)
        for v in (9,14,19):line([(10,v),(22,v+1)],yellow)
    elif name=="quiver":
        for u in (7,13,19):
            line([(u,5),(u+5,21)],paper);rect(u-1,4,4,6,leaf)
        poly([(8,13),(23,11),(24,25),(14,27)],leather);rect(9,14,15,3,yellow)
    elif name=="arrow":
        line([(6,25),(24,7)],leather,3)
        poly([(18,6),(27,4),(26,15)],blue)
        poly([(4,19),(5,27),(13,27),(13,23),(8,23),(8,18)],leaf)
    elif name=="feather":
        poly([(6,23),(7,12),(25,5),(21,21)],cherry)
        line([(5,26),(21,9)],dark);rect(9,11,6,2,yellow)
    elif name=="flag":
        rect(6,4,3,24,dark);poly([(9,6),(27,11),(9,18)],leaf);disc(13,11,3,yellow)
    elif name=="line":
        rect(4,7,3,20,leather);rect(24,7,3,20,leather)
        for u in (7,15):poly([(u,10),(u+8,10),(u+4,20)],cherry)
    elif name=="stand":
        for s in (-1,1):line([(16,6),(16+s*10,26)],lightwood,3)
        rect(8,14,16,4,leather);disc(16,10,6,yellow)
    elif name=="tent":
        poly([(3,15),(16,4),(28,15)],cherry)
        poly([(10,15),(16,4),(21,15)],paper)
        for u in (5,23):rect(u,15,3,11,lightwood)
    elif name=="beads":
        rect(5,6,22,20,leaf)
        for j in range(3):
            rect(7,9+j*6,18,1,paper)
            for k in range(j+1):disc(10+k*5,9+j*6,2,yellow)
    elif name=="medal":
        poly([(5,4),(14,4),(16,12),(19,4),(27,4),(16,20)],blue)
        disc(16,20,7,yellow);disc(16,20,4,cherry)
    elif name=="cup":
        rect(14,12,4,13,leather);rect(8,23,16,4,dark)
        oval(6,6,20,14,yellow);rect(5,5,22,5,leather)
    elif name=="wind":
        for u,v in ((14,7),(21,13),(17,19)):line([(5,v),(u,v),(u+4,v+3),(u,v+6)],blue,3)
    elif name=="glove":
        for j in range(4):rect(9+4*j,5+j%2*2,3,15,leather)
        rect(9,14,15,12,lightwood);line([(5,15),(10,21)],leather,4)
    else:
        rect(8,5,16,22,lightwood);rect(10,8,12,16,paper)
        for j in range(3):rect(12,10+5*j,8,2,leaf)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["bullseye."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["archery","tournament","sports",name],
        theme=["archery","tournament"], file=f"portable/bullseye/{name}.png",
        preview=f"portable/bullseye/{name}.png", version="0.1.0", style="pixel-art",
        source="source/bullseye.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




scoring=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    aim(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'target.png').tobytes()
    unique.add(cell.tobytes())
    scoring.paste(cell,(32*frame,0))
assert len(unique)==8
scoring.save(out/"scoring.png")
records["bullseye.target"]["animations"]={"aim":dict(file="portable/bullseye/scoring.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"bullseye.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Archery Green Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"bullseye-v0.1.0-contact-sheet.png")

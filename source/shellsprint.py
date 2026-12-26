"""Draw sixteen shellsprint sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/shellsprint")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["crab","fiddler","swimmer","decorator","spider","hermit","fluted","scallop","spiral","crystal","stacks","conch","pool","pearl","star","kelp"]):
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
    shell,coral,foam,aqua,sea,sand,rock="#eb5944","#ff9b67","#f6ffcd","#4adec3","#135577","#ffcf77","#8e4651"
    def scuttle(f):
        x=[0,1,2,1,0,-1,-2,-1][f]
        y=[-1,0,1,2,1,0,-1,-2][f]
        for s in (-1,1):
            for j in range(3):
                u=16+s*(4+3*j)+x
                line([(16+x+s*4,18),(u,18+j),(u,25-(f+j+(s+1))%3)],rock)
            u=16+s*10+x
            line([(16+x,19),(u,15+y)],shell,3)
            oval(u-3,9+y,6,7,shell);rect(u-3,6+y,2,5,coral);rect(u+1,7+y,2,4,coral)
        oval(8+x,13,16,10,shell);rect(12+x,20,8,2,coral)
        for s in (-1,1):oval(14+x+s*4,10,4,6,foam);rect(15+x+s*4,11,2,3,ink)
    def legs(c):
        for s in (-1,1):
            for k in (5,8,11):line([(16,17),(16+s*k,15),(16+s*k,23)],rock)
            oval(12+s*9,10,7,6,c)
        oval(8,11,16,11,c)
        for u in (11,18):rect(u,10,3,5,ink)
    def beach():
        oval(3,19,26,9,sand)
    if name=="crab":scuttle(0)
    elif name=="fiddler":
        legs(shell);oval(18,5,11,12,coral);rect(23,4,3,6,rock)
    elif name=="swimmer":
        legs(sea);rect(6,16,20,2,aqua)
        for u in (3,22):oval(u,20,7,6,aqua)
    elif name=="decorator":
        legs(sea)
        for u in range(8,23,4):oval(u,6+u%3,5,5,aqua)
    elif name=="spider":
        for s in (-1,1):
            for k in (5,9,12):line([(16,16),(16+s*k,7+k//2),(16+s*(k-1),26)],coral)
        oval(10,8,12,14,shell)
        for u in (12,18):rect(u,7,2,6,ink)
    elif name=="hermit":
        oval(10,3,18,18,sand);oval(13,6,12,12,rock);oval(16,8,8,7,coral)
        oval(5,14,17,11,shell)
        for u in (6,12):rect(u,11,3,7,ink)
        for u in (4,12,20):oval(u,20,7,6,coral)
    elif name=="fluted":
        legs(rock);oval(8,6,16,12,coral)
        for u in (11,15,19):rect(u,8,2,7,shell)
    elif name=="scallop":
        beach()
        for u in range(5,28,4):
            line([(16,23),(u,6+abs(u-16)//2)],coral if u%8==5 else shell,4)
        oval(11,16,10,10,foam)
    elif name=="spiral":
        beach();oval(5,3,22,22,rock)
        line([(7,15),(11,7),(20,7),(24,13),(20,20),(13,20),(11,14),(17,11),(19,15)],foam)
    elif name=="crystal":
        beach()
        for u,v,c in [(9,12,sea),(16,4,aqua),(23,9,teal)]:
            poly([(u-4,21),(u-4,v+5),(u,v),(u+4,v+5),(u+4,21)],c);rect(u-2,v+4,2,9,foam)
    elif name=="stacks":
        beach()
        for u,v in [(6,10),(14,4),(21,15)]:
            rect(u,v,7,23-v,rock)
            for h in range(v,22,5):rect(u-1,h,9,2,coral)
    elif name=="conch":
        beach()
        for j in range(5):oval(4+5*j,11-2*j,14-2*j,14-2*j,shell if j%2 else foam)
        oval(5,15,10,8,rock)
    elif name=="pool":
        beach();oval(3,8,26,17,rock);oval(6,10,20,12,aqua);rect(9,13,8,2,foam);rect(17,18,6,1,foam)
    elif name=="pearl":
        oval(5,5,22,22,teal);oval(6,4,19,19,foam);oval(9,8,7,7,aqua);rect(11,9,4,3,cream)
    elif name=="star":
        poly([(16,3),(19,12),(29,12),(21,18),(24,27),(16,21),(8,27),(11,18),(3,12),(13,12)],shell)
        oval(13,13,6,6,sand)
    else:
        for u in (7,14,21):line([(u,26),(u+4,17),(u-2,11),(u,5)],aqua,4)
        oval(4,22,23,6,sea)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["shellsprint."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["shore","shell","crab",name],
        theme=["shore","shell"], file=f"portable/shellsprint/{name}.png",
        preview=f"portable/shellsprint/{name}.png", version="0.1.0", style="pixel-art",
        source="source/shellsprint.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




scuttling=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    scuttle(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'crab.png').tobytes()
    unique.add(cell.tobytes())
    scuttling.paste(cell,(32*frame,0))
assert len(unique)==8
scuttling.save(out/"scuttling.png")
records["shellsprint.crab"]["animations"]={"scuttle":dict(file="portable/shellsprint/scuttling.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"shellsprint.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Shell Beach Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"shellsprint-v0.1.0-contact-sheet.png")

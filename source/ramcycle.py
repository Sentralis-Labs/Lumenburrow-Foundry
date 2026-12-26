"""Draw sixteen ramcycle sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/ramcycle")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["press","ram","rollers","hopper","controls","skip","tv","washer","radio","oven","fan","vacuum","caution","stop","shards","recycle"]):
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
    steel,iron,aqua,gold,cyan,rust="#686880","#323451","#25817d","#fda534","#70e6ce","#de4335"
    def crush(f):
        y=[8,10,14,17,20,19,15,11][f]
        rect(3,4,26,24,iron)
        rect(7,8,18,16,steel)
        for x in (4,25):rect(x,7,3,17,aqua)
        for x in (10,19):rect(x,5,3,y-3,cream)
        rect(8,y,16,4,gold)
        for x in (9,14,19):line([(x,y+3),(x+2,y)],iron,1)
        if f<4:rect(11,max(17,y+4),10,24-max(17,y+4),rust)
        elif f>4:
            for x in (9,14,21):rect(x,22,3,2,rust)
    if name=="press":crush(0)
    elif name=="ram":
        for x in (7,19):
            rect(x,4,5,17,steel)
            rect(x+1,4,2,16,cream)
        rect(4,19,24,8,gold)
        for x in range(5,24,5):line([(x,25),(x+3,20)],iron)
    elif name=="rollers":
        rect(3,10,26,11,iron)
        for x in range(4,28,4):rect(x,11,3,7,steel)
        for x in (4,24):rect(x,21,4,6,aqua)
        rect(3,19,26,3,gold)
    elif name=="hopper":
        for x in (8,21):rect(x,15,3,13,iron)
        poly([(3,7),(28,7),(19,23),(12,23)],aqua)
        rect(3,6,26,4,gold)
        rect(10,13,12,3,cyan)
    elif name=="controls":
        rect(10,16,12,12,steel)
        rect(4,6,24,16,iron)
        for j in range(3):rect(7+j*4,12-j*2,3,4+j*2,cyan)
        oval(20,10,6,6,rust)
        rect(7,18,17,2,gold)
    elif name=="skip":
        rect(5,9,22,16,aqua)
        rect(3,8,26,4,gold)
        for x in range(6,27,5):rect(x,12,2,15,iron)
    elif name=="tv":
        line([(10,4),(15,11),(21,4)],steel)
        rect(4,10,24,16,iron)
        rect(6,12,15,11,aqua)
        rect(7,14,10,2,cyan)
        for y in (13,19):rect(23,y,3,3,gold)
    elif name=="washer":
        rect(5,3,22,26,steel)
        rect(6,4,20,24,cream)
        rect(6,5,20,5,steel)
        rect(19,6,5,3,cyan)
        oval(9,11,14,14,iron)
        oval(12,14,8,8,aqua)
    elif name=="radio":
        rect(9,6,14,10,iron)
        rect(12,8,8,6,steel)
        rect(25,4,2,10,steel)
        rect(3,12,26,14,rust)
        for x in (5,9,13):rect(x,14,2,10,iron)
        rect(18,14,9,3,gold)
        oval(20,18,5,5,iron)
    elif name=="oven":
        rect(3,10,26,15,steel)
        for x in (5,17):rect(x,7,9,3,iron)
        rect(5,12,16,11,iron)
        rect(7,15,12,6,aqua)
        for y in (13,19):rect(23,y,3,3,gold)
    elif name=="fan":
        rect(13,18,5,10,iron)
        rect(7,26,18,3,aqua)
        oval(6,3,20,20,aqua)
        rect(14,4,4,18,cream)
        rect(7,11,18,4,cream)
        oval(13,10,6,6,gold)
    elif name=="vacuum":
        line([(15,20),(24,20),(24,5),(20,5)],steel,3)
        rect(4,10,15,14,gold)
        rect(7,7,9,4,iron)
        for x in (4,14):oval(x,21,6,6,iron)
    elif name=="caution":
        poly([(3,26),(16,4),(28,26)],gold)
        rect(14,12,4,7,iron)
        rect(14,21,4,3,iron)
    elif name=="stop":
        rect(5,18,22,9,iron)
        rect(11,12,10,7,steel)
        rect(6,6,20,9,rust)
        rect(8,7,14,2,pink)
    elif name=="shards":
        for x,y in [(4,20),(7,8),(17,14),(22,6),(20,23)]:poly([(x,y),(x+5,y+3),(x+1,y+5)],gold if x<15 else aqua)
    else:
        for pts in [[(4,19),(13,4),(17,10)],[(18,5),(27,21),(20,21)],[(25,26),(6,26),(9,20)]]:
            line(pts,aqua,4)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["ramcycle."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["industry","recycling","salvage",name],
        theme=["industry","recycling"], file=f"portable/ramcycle/{name}.png",
        preview=f"portable/ramcycle/{name}.png", version="0.1.0", style="pixel-art",
        source="source/ramcycle.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




pressing=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    crush(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'press.png').tobytes()
    unique.add(cell.tobytes())
    pressing.paste(cell,(32*frame,0))
assert len(unique)==8
pressing.save(out/"pressing.png")
records["ramcycle.press"]["animations"]={"crush":dict(file="portable/ramcycle/pressing.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"ramcycle.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Reclamation Yard Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"ramcycle-v0.1.0-contact-sheet.png")

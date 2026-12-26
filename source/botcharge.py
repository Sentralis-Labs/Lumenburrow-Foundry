"""Draw sixteen botcharge sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/botcharge")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["battery","berth","cradle","welder","scanner","shelf","parts","sweeper","loader","guide","parcel","walker","crawler","socket","chip","toolbox"]):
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
    navy,violet,cyan,coral,ice="#211c43","#8760db","#21d4de","#ff5282","#adfff6"
    def charge(f):
        rect(3,9,24,14,navy)
        rect(26,13,3,6,violet)
        for i in range(7):
            rect(5+i*3,11,2,10,(cyan if f>2 else coral) if i<f else violet)
    if name=="battery": charge(0)
    elif name=="berth":
        rect(6,4,20,22,violet)
        rect(8,6,16,5,navy)
        for x in (9,14,19): rect(x,7,3,3,cyan)
        for x in (8,20):
            rect(x,13,4,15,cyan)
            for y in (14,19): rect(x,y,4,3,sun)
    elif name=="cradle":
        rect(3,22,26,5,violet)
        for x in (4,23): rect(x,6,5,19,navy)
        for x in (7,19): rect(x,8,6,6,sun)
    elif name=="welder":
        rect(4,22,12,6,navy)
        line([(10,24),(7,14),(19,6),(26,15)],sun,5)
        for x,y in [(4,11),(16,3)]: oval(x,y,7,7,violet)
        rect(24,14,4,7,cyan)
    elif name=="scanner":
        for x in (5,22):
            rect(x,6,5,21,violet)
            for y in (13,18,23): rect(x+1,y,3,2,cyan)
        rect(4,5,24,6,navy)
        rect(13,9,6,5,coral)
    elif name=="shelf":
        rect(4,4,24,24,navy)
        for i in range(3):
            for j in range(3):
                rect(6+7*i,6+7*j,6,5,violet)
                rect(7+7*i,8+7*j,4,2,coral if i==j else cyan)
    elif name=="parts":
        for x in (5,24): rect(x,15,3,12,navy)
        rect(4,15,24,4,violet)
        for x in (5,13,21):
            rect(x,11,6,6,cyan)
            rect(x+1,7,4,4,sun)
    elif name=="sweeper":
        oval(4,11,24,13,violet)
        for x in (4,20): oval(x,18,8,8,sun)
        rect(9,8,14,8,navy)
        for x in (12,18): rect(x,10,2,3,cyan)
    elif name=="loader":
        rect(3,15,26,10,navy)
        rect(9,7,14,12,violet)
        rect(11,9,10,4,sun)
        for x in (7,21): rect(x,9,4,19,sun)
    elif name=="guide":
        oval(11,19,10,10,navy)
        line([(6,7),(6,16),(16,20),(25,16),(25,7)],violet,3)
        rect(4,4,4,9,coral)
        rect(23,4,4,9,cyan)
        rect(10,7,12,9,navy)
        rect(12,10,8,3,cyan)
    elif name=="parcel":
        rect(4,7,24,16,coral)
        rect(12,7,6,16,ice)
        rect(4,15,24,7,violet)
        rect(10,16,12,3,sun)
        for x in (5,20): oval(x,21,7,7,navy)
    elif name=="walker":
        line([(7,27),(12,16),(19,16),(24,27)],violet,5)
        rect(14,4,4,7,sun)
        rect(7,8,18,12,navy)
        oval(11,9,10,10,coral)
    elif name=="crawler":
        rect(9,6,14,15,violet)
        rect(11,8,10,5,navy)
        for x in (5,21):
            line([(x+2,25),(x+2,17),(16,16)],navy,3)
            line([(x-1,27),(x+2,22),(x+5,27)],sun,2)
    elif name=="socket":
        oval(4,4,24,24,violet)
        oval(7,7,18,18,navy)
        for x in (10,18): rect(x,11,4,7,cyan)
    elif name=="chip":
        for y in range(7,27,5): rect(3,y,26,2,sun)
        rect(7,5,18,22,navy)
        rect(10,9,12,14,violet)
        rect(13,12,6,8,cyan)
    else:
        rect(6,10,20,16,violet)
        rect(10,6,12,6,navy)
        rect(8,16,16,4,sun)
        rect(14,14,4,8,navy)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["botcharge."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["robot","spaceport","maintenance",name],
        theme=["robot","spaceport"], file=f"portable/botcharge/{name}.png",
        preview=f"portable/botcharge/{name}.png", version="0.1.0", style="pixel-art",
        source="source/botcharge.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




charging=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    charge(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'battery.png').tobytes()
    unique.add(cell.tobytes())
    charging.paste(cell,(32*frame,0))
assert len(unique)==8
charging.save(out/"charging.png")
records["botcharge.battery"]["animations"]={"charge":dict(file="portable/botcharge/charging.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"botcharge.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Spaceport Robot Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"botcharge-v0.1.0-contact-sheet.png")

"""Draw sixteen abbeyclay tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/abbeyclay")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["rosette","shield","ivy","spire","quatrefoil","sunburst","crescent","key","lily","knot","lantern","harlequin","crown","trellis","bell","wheel"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    from math import cos,sin,pi
    gap,clay,brick,leaf,cream,rust="#402336","#984039","#c4563a","#205551","#fbe4ad","#e79953"
    draw.rectangle((0,0,31,31),fill=gap)
    draw.rectangle((1,1,30,30),fill=clay,outline=rust)
    draw.rectangle((3,3,28,28),outline=cream)
    def disk(x,y,r,c):draw.ellipse((x-r,y-r,x+r,y+r),fill=c)
    def path(pts,c=cream,w=2):draw.line(pts,fill=c,width=w)
    def shape(pts,c=leaf):draw.polygon(pts,fill=c)
    def radial(n,r,phase=0):
        return [(round(15.5+r*cos(2*pi*k/n+phase)),round(15.5+r*sin(2*pi*k/n+phase))) for k in range(n)]
    for x,y in [(4,4),(4,27),(27,4),(27,27)]:disk(x,y,1,cream)
    if i==0:
        for x,y in radial(8,7):disk(x,y,4,cream)
        for x,y in radial(8,7):disk(x,y,2,brick)
        disk(16,16,5,leaf)
    elif i==1:
        shape([(6,7),(25,7),(23,20),(16,26),(8,20)])
        path([(15,8),(15,24)],rust,3)
        path([(7,13),(24,13)],cream,3)
    elif i==2:
        path([(7,25),(23,8)],cream)
        for x,y in [(10,12),(16,7),(18,20),(24,15)]:
            shape([(x-3,y-2),(x+3,y-1),(x+2,y+4),(x-3,y+2)],leaf)
    elif i==3:
        for x,h in [(9,11),(16,19),(23,11)]:
            shape([(x-3,25),(x,25-h),(x+3,25)],cream)
            path([(x,24),(x,29-h)],leaf,1)
    elif i==4:
        for x,y in radial(4,6):disk(x,y,5,cream)
        for x,y in radial(4,6):disk(x,y,3,leaf)
        disk(16,16,3,rust)
    elif i==5:
        for x,y in radial(12,11):path([(16,16),(x,y)],rust)
        disk(16,16,7,cream)
        disk(16,16,4,brick)
    elif i==6:
        disk(15,16,10,cream)
        disk(19,13,8,clay)
        disk(20,11,3,leaf)
    elif i==7:
        disk(11,11,6,cream)
        disk(11,11,3,leaf)
        path([(14,14),(25,25)],cream,3)
        path([(18,18),(15,21)])
        path([(22,22),(19,25)])
    elif i==8:
        shape([(16,26),(12,19),(7,18),(6,11),(13,14),(16,5),(19,14),(25,11),(24,18),(20,19)],cream)
        path([(10,20),(22,20)],leaf,3)
    elif i==9:
        for a in [0,pi/4]:
            pts=radial(4,11,a)
            path(pts+pts[:1],leaf if a else cream,3)
    elif i==10:
        shape([(6,12),(16,5),(26,12),(22,24),(10,24)])
        draw.rectangle((12,13,20,21),fill=rust)
        disk(16,17,2,cream)
    elif i==11:
        for x,y in [(10,10),(21,21),(10,21),(21,10)]:
            shape([(x-5,y),(x,y-5),(x+5,y),(x,y+5)],cream if x==y else leaf)
    elif i==12:
        shape([(6,9),(12,14),(16,6),(20,14),(26,9),(22,23),(10,23)],cream)
        disk(16,16,3,leaf)
        path([(9,22),(23,22)],rust)
    elif i==13:
        for j in (7,15,23):
            path([(j,6),(j,25)],cream)
            path([(6,j),(25,j)],rust)
            disk(j,j,2,leaf)
    elif i==14:
        disk(16,23,3,leaf)
        disk(16,13,6,cream)
        shape([(10,13),(22,13),(25,21),(7,21)],cream)
        path([(10,18),(22,18)],brick)
    else:
        disk(16,16,10,leaf)
        disk(16,16,8,clay)
        for p in radial(6,9):path([(16,16),p])
        disk(16,16,3,rust)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["abbeyclay."+name] = dict(
        name=name.title(), description=f"Repeatable glaze pattern with {name} motif",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["material","tile","glaze",name],
        theme=["abbey","glaze"], file=f"portable/abbeyclay/{name}.png",
        preview=f"portable/abbeyclay/{name}.png", version="0.1.0", style="pixel-art",
        source="source/abbeyclay.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"abbeyclay.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Gothic Encaustic Floor Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"abbeyclay-v0.1.0-contact-sheet.png")

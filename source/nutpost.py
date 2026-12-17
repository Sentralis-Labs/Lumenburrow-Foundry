"""Draw sixteen nutpost sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/nutpost")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["acorn","glider","luggage","carriage","tower","runner","shell","letter","scale","cubbies","signals","lift","satchel","stamp","parcel","horn"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    bark,nut,tan,brass,paper,pine,moss,leaf,wax,seal="#512c33","#a15538","#c67c42","#eba74c","#f6d784","#20565c","#34816e","#85b464","#a23644","#de5543"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def hub(x,y):
        oval(x-3,y-3,7,7,nut)
        rect(x-1,y-1,3,3,paper)
    def yoke():
        rect(6,6,20,2,pine)
        for x in (11,21):hub(x,5)
        rect(15,7,3,6,tan)
    def packet(x,y):
        rect(x,y,11,8,tan)
        rect(x+1,y,9,7,paper)
        line([(x,y),(x+5,y+4),(x+10,y)],nut,1)
        rect(x+4,y+3,3,3,wax)
    if name=="acorn":
        yoke()
        oval(6,12,20,16,tan)
        rect(7,14,18,7,bark)
        for x in (8,13,18,23):rect(x,13,2,8,brass)
        oval(5,10,22,5,nut)
        rect(7,20,18,2,wood)
    elif name=="glider":
        yoke()
        line([(10,22),(16,11),(22,22)],nut)
        for s in [-1,1]:
            for i in range(3):
                line([(16+s*5,23),(16+s*(8+2*i),13+3*i)],leaf if i%2 else moss,3)
        oval(9,19,14,9,pine)
        rect(12,18,8,4,seal)
    elif name=="luggage":
        yoke()
        line([(5,20),(16,10),(27,20)],brass)
        rect(10,16,7,7,pine)
        rect(17,14,6,8,wax)
        for j in range(3):rect(5,20+j*3,22,2,tan)
        for x in [6,23]:rect(x,19,2,9,nut)
    elif name=="carriage":
        rect(4,15,24,8,pine)
        for x in [7,16,25]:
            hub(x,13)
            rect(x-1,16,3,5,brass)
        rect(11,22,10,6,bark)
    elif name=="tower":
        for x in (7,22):rect(x,5,3,23,nut)
        rect(5,4,22,3,pine)
        hub(16,8)
        for x in (12,19):rect(x,9,1,14,tan)
        for j in range(3):rect(11,14+3*j,10,2,pine)
    elif name=="runner":
        line([(14,21),(7,18),(6,10),(11,6),(13,9)],nut,6)
        oval(11,14,11,12,tan)
        poly([(16,6),(20,10),(26,12),(18,18)],nut)
        rect(20,11,2,2,ink)
        rect(9,24,11,4,bark)
        packet(18,17)
    elif name=="shell":
        oval(6,10,20,18,tan)
        oval(5,7,22,10,bark)
        line([(16,9),(19,4)],nut,3)
        rect(6,18,20,4,pine)
        rect(12,17,8,7,light)
        rect(14,19,4,3,seal)
    elif name=="letter":
        rect(5,9,22,18,tan)
        rect(6,10,20,14,light)
        line([(5,10),(16,18),(26,10)],nut)
        oval(13,16,7,7,wax)
        rect(15,17,2,2,seal)
    elif name=="scale":
        rect(9,25,14,3,pine)
        rect(15,8,3,18,tan)
        line([(6,13),(25,7)],tan)
        for x,y in [(7,13),(24,7)]:
            line([(x-4,y+8),(x,y),(x+4,y+8)],nut,1)
            oval(x-5,y+8,11,4,brass)
        line([(20,15),(26,10)],leaf,3)
    elif name=="cubbies":
        rect(4,7,24,21,bark)
        for x in (4,11,18,25):rect(x,8,2,19,nut)
        for y in (6,13,20,26):rect(3,y,26,2,tan)
        for x,y in [(6,10),(20,10),(13,17),(6,23)]:rect(x,y,5,3,paper)
    elif name=="signals":
        rect(15,4,3,24,nut)
        rect(10,25,13,3,pine)
        poly([(16,12),(24,5),(29,6),(26,12)],leaf)
        poly([(16,17),(10,12),(3,14),(10,20)],seal)
        rect(14,3,5,4,brass)
    elif name=="lift":
        for x in (5,24):
            rect(x,7,2,21,nut)
            hub(x,7)
            rect(x+(-2 if x>16 else 3),7,1,14,bark)
        rect(4,24,24,4,pine)
        rect(8,19,16,3,moss)
        packet(10,11)
    elif name=="satchel":
        line([(6,19),(12,6),(22,6),(25,20)],nut,3)
        rect(5,14,22,14,bark)
        rect(6,14,20,7,tan)
        rect(13,18,6,6,brass)
        rect(15,19,2,3,pine)
    elif name=="stamp":
        oval(10,6,12,10,wax)
        rect(13,11,6,12,nut)
        rect(6,20,20,6,brass)
        rect(5,25,22,3,bark)
    elif name=="parcel":
        rect(6,12,20,16,tan)
        rect(6,18,20,3,pine)
        rect(14,12,3,16,pine)
        for x in (8,16):
            oval(x,7,8,7,moss)
            oval(x+2,9,4,3,(0,0,0,0))
    else:
        oval(7,10,17,17,nut)
        oval(10,13,11,11,(0,0,0,0))
        line([(4,20),(24,9)],brass,3)
        poly([(17,11),(19,4),(28,13)],brass)
        line([(19,4),(28,13)],wax,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["nutpost."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["postal","transit","woodland",name],
        theme=["fantasy","forest"], file=f"portable/nutpost/{name}.png",
        preview=f"portable/nutpost/{name}.png", version="0.1.0", style="pixel-art",
        source="source/nutpost.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"nutpost.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Nutpost   /   Canopy express     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"nutpost-v0.1.0-contact-sheet.png")

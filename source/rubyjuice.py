"""Draw sixteen rubyjuice sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/rubyjuice")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["press","fruit","seeds","tree","blossom","hook","prop","sling","screen","kettle","mortar","funnel","syrup","crate","juice","nectar"]):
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
    ruby="#b3193c"
    def crank(f):
        y=[3,5,8,12,15,13,9,6][f]
        for x in (7,22): rect(x,10,3,18,wood)
        rect(6,10,20,3,soil)
        rect(14,7,4,14,wood)
        rect(10,17,12,9,ruby)
        rect(9,16,14,3,sun)
        rect(9,22,14,2,sun)
        line([(4,18-y),(27,y)],wood,3)
        if f in (3,4,5): rect(15,25,2,f-1,red)
    if name=="press": crank(0)
    elif name=="fruit":
        oval(5,8,22,21,ruby)
        poly([(13,11),(10,4),(15,7),(17,3),(18,7),(23,4),(19,11)],red)
        oval(9,12,4,6,pink)
    elif name=="seeds":
        oval(4,5,24,23,ruby)
        oval(6,7,20,19,cream)
        for x,y in [(9,11),(14,9),(19,12),(8,16),(15,15),(12,20),(18,19)]: oval(x,y,4,4,red)
    elif name=="tree":
        rect(14,10,4,18,soil)
        for x,y in [(3,9),(16,9),(9,4)]:
            oval(x,y,13,10,moss)
            oval(x+3,y+7,5,5,red)
    elif name=="blossom":
        line([(15,27),(16,11)],sage,3)
        oval(16,18,11,5,moss)
        for x,y in [(6,6),(15,5),(11,10)]: oval(x,y,10,8,red)
        oval(13,9,6,6,sun)
    elif name=="hook":
        rect(10,11,4,17,wood)
        line([(12,12),(12,7),(18,4),(23,9),(21,13)],teal,3)
        rect(9,22,6,6,soil)
    elif name=="prop":
        line([(6,5),(16,14),(26,5)],wood,3)
        rect(14,12,4,15,wood)
        rect(9,25,14,3,soil)
    elif name=="sling":
        line([(7,16),(12,4),(20,4),(25,16)],wood,3)
        for x in (6,12,18): oval(x,11,8,8,red)
        poly([(4,17),(27,17),(23,28),(9,28)],moss)
        rect(4,17,24,3,sun)
    elif name=="screen":
        rect(4,7,24,18,wood)
        for x in range(7,27,4): rect(x,9,2,14,soil)
        for y in (12,19): rect(6,y,19,2,cream)
        oval(9,12,7,7,ruby)
    elif name=="kettle":
        rect(7,17,18,11,soil)
        oval(4,6,24,16,wood)
        oval(5,6,22,7,ruby)
        poly([(12,27),(16,21),(20,27)],sun)
    elif name=="mortar":
        line([(13,19),(25,5)],soil,5)
        oval(5,12,22,7,red)
        poly([(4,16),(28,16),(22,26),(10,26)],teal)
    elif name=="funnel":
        poly([(4,6),(27,6),(17,18),(17,27),(14,27),(14,18)],wood)
        rect(4,6,24,3,sun)
    elif name=="syrup":
        rect(12,5,8,10,ruby)
        rect(8,12,16,16,ruby)
        rect(10,16,12,7,cream)
        rect(11,4,10,4,wood)
        oval(14,17,5,5,red)
    elif name=="crate":
        for x in (6,14,22):
            rect(x,9,4,8,ruby)
            rect(x-1,13,6,9,red)
        rect(4,18,24,10,wood)
        rect(4,22,24,2,soil)
        line([(4,22),(4,6),(27,6),(27,22)],soil)
    elif name=="juice":
        poly([(6,7),(25,7),(22,27),(9,27)],teal)
        poly([(8,11),(23,11),(20,25),(11,25)],red)
        line([(11,12),(12,19)],pink)
    else:
        poly([(16,3),(25,17),(25,23),(20,28),(12,28),(7,23),(7,17)],ruby)
        oval(10,16,4,7,pink)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["rubyjuice."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["pomegranate","juice","harvest",name],
        theme=["pomegranate","juice"], file=f"portable/rubyjuice/{name}.png",
        preview=f"portable/rubyjuice/{name}.png", version="0.1.0", style="pixel-art",
        source="source/rubyjuice.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




squeeze=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    crank(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'press.png').tobytes()
    unique.add(cell.tobytes())
    squeeze.paste(cell,(32*frame,0))
assert len(unique)==8
squeeze.save(out/"squeeze.png")
records["rubyjuice.press"]["animations"]={"crank":dict(file="portable/rubyjuice/squeeze.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"rubyjuice.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Pomegranate Press Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"rubyjuice-v0.1.0-contact-sheet.png")

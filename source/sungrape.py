"""Draw sixteen sungrape sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/sungrape")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["grapes","arbor","cordon","fan","prune","seedling","drying","sorting","basket","tower","scales","parcel","shears","leaf","raisins","jam"]):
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
    vine,lime,raisin,grape,blush,rind="#256049","#94c959","#602c49","#913478","#e288a9","#d39142"
    def ripen(f):
        line([(14,11),(19,4),(23,4)],soil,3)
        oval(5,3,12,8,vine);oval(6,3,9,5,lime)
        for j,(u,v) in enumerate([(7,9),(13,9),(19,9),(10,14),(16,14),(13,20),(13,12)]):
            oval(u,v,7,8,raisin if j<f else vine)
            oval(u,v,6,6,grape if j<f else lime)
            rect(u+1,v+1,2,2,blush if j<f else cream)
    def posts(h):
        for u in (5,24):rect(u,h,3,28-h,soil);rect(u,h+2,3,2,rind)
    if name=="grapes":ripen(0)
    elif name=="arbor":
        posts(8);rect(3,7,26,4,wood)
        for u in range(3,24,5):oval(u,4,7,6,vine);oval(u,4,5,3,lime)
        for u in (8,19):oval(u,9,5,7,grape)
    elif name=="cordon":
        posts(6)
        for v in (11,19):rect(4,v,24,2,rind)
        line([(12,27),(17,11)],soil,3)
        for u in range(4,25,6):oval(u,11,5,7,grape);oval(u-1,8,7,5,lime)
    elif name=="fan":
        for u,v in [(6,12),(11,8),(16,6),(21,8),(26,12)]:
            line([(16,26),(u,v)],wood);oval(u-3,v-3,7,6,vine);oval(u-2,v-3,4,4,lime)
    elif name=="prune":
        line([(8,26),(20,7),(26,4)],soil,3);line([(14,16),(6,11),(5,6)],soil,3)
        line([(17,13),(23,15),(26,11)],wood,3)
    elif name=="seedling":
        rect(17,5,3,21,wood);line([(11,26),(17,13)],vine)
        oval(5,7,12,8,lime);oval(15,12,11,6,vine);rect(8,25,16,3,soil)
    elif name=="drying":
        posts(17);poly([(3,21),(8,6),(28,6),(24,21)],rind)
        for j in range(4):
            for u in range(9,27,4):rect(u-j,8+3*j,3,2,raisin)
    elif name=="sorting":
        posts(18);rect(3,17,26,5,wood)
        for j in range(2):
            for u in range(6,26,5):oval(u,9+4*j,4,4,grape if u<16 else raisin)
        rect(15,7,2,11,rind)
    elif name=="basket":
        oval(6,6,20,16,raisin)
        for u in range(6,24,5):oval(u,8,6,6,grape)
        poly([(3,13),(28,13),(24,26),(7,26)],wood)
        for v in (14,19,24):rect(6,v,20,2,rind)
    elif name=="tower":
        posts(5)
        for v in range(8,26,5):rect(4,v,24,2,rind);rect(9,v-2,14,2,raisin)
        rect(3,4,26,3,vine)
    elif name=="scales":
        rect(14,5,4,22,wood);rect(8,25,16,3,soil);rect(7,7,18,3,rind)
        for u in (8,23):
            line([(u-5,18),(u,9),(u+5,18)],wood,1)
            poly([(u-5,17),(u+5,17),(u+2,21),(u-2,21)],sun)
    elif name=="parcel":
        rect(4,14,24,12,wood);rect(3,13,26,3,rind);rect(9,5,14,8,soil);rect(14,5,3,8,cream)
        rect(11,18,10,6,cream);oval(14,19,4,4,grape)
    elif name=="shears":
        for u in (5,17):oval(u,18,10,10,berry);oval(u+2,20,6,6,ink)
        line([(10,19),(23,4)],teal,3);line([(22,19),(8,4)],sage,3);oval(14,11,5,5,sun)
    elif name=="leaf":
        poly([(15,3),(19,11),(27,7),(24,16),(29,18),(16,24),(3,17),(8,15),(5,7),(12,11)],lime)
        line([(16,28),(16,9)],vine);line([(10,13),(16,19),(23,13)],vine)
    elif name=="raisins":
        for u,v in [(5,17),(12,16),(20,17),(8,10),(16,9),(12,5)]:
            oval(u,v,8,7,raisin);rect(u+2,v+1,4,2,wood)
    else:
        rect(8,9,16,18,cream);rect(7,6,18,4,rind);rect(9,13,14,12,raisin)
        oval(12,14,8,8,grape);rect(14,12,6,3,lime)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["sungrape."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["vineyard","farm","harvest",name],
        theme=["vineyard","farm"], file=f"portable/sungrape/{name}.png",
        preview=f"portable/sungrape/{name}.png", version="0.1.0", style="pixel-art",
        source="source/sungrape.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




ripening=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    ripen(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'grapes.png').tobytes()
    unique.add(cell.tobytes())
    ripening.paste(cell,(32*frame,0))
assert len(unique)==8
ripening.save(out/"ripening.png")
records["sungrape.grapes"]["animations"]={"ripen":dict(file="portable/sungrape/ripening.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"sungrape.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Grape Harvest Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"sungrape-v0.1.0-contact-sheet.png")

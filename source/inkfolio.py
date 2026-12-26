"""Draw sixteen inkfolio sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/inkfolio")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["quill","codex","rolls","decree","palette","brush","jar","press","window","banner","poet","tutor","binder","desk","wax","initial"]):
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
    page,quartz,navy,ruby,seal,gilt,leaf="#fae2b0","#fff6e1","#25213b","#8c244b","#eb5141","#eeae40","#248075"
    def nib(f):
        rect(3,8,23,20,page)
        for i in range(3):rect(6,11+i*3,11+i%2*4,1,wood)
        rect(6,21,3+f*2,2,navy)
        x=8+f*2
        y=21-f%2
        poly([(x,y),(x+1,10),(x+6,3),(x+6,12)],leaf)
        line([(x,y),(x+4,10)],navy)
    if name=="quill":nib(0)
    elif name=="codex":
        rect(6,6,19,22,ruby)
        rect(7,20,18,6,page)
        rect(6,4,20,18,ruby)
        rect(9,4,3,18,gilt)
        poly([(18,7),(23,13),(18,19),(13,13)],gilt)
    elif name=="rolls":
        for x,y in ((4,7),(11,3),(18,9)):
            rect(x,y,8,18,page)
            oval(x,y,8,6,wood)
            oval(x+2,y+2,4,2,page)
            rect(x,y+9,8,3,ruby)
    elif name=="decree":
        rect(7,5,18,20,page)
        for y in (5,22):rect(4,y,24,4,wood)
        for y in (11,14,17):rect(10,y,12,1,navy)
        oval(17,19,8,8,seal)
    elif name=="palette":
        oval(3,6,26,20,wood)
        for x,y,c in [(7,12,ruby),(13,8,gilt),(20,10,leaf),(18,17,navy)]:oval(x,y,6,6,c)
        draw.ellipse((9,18,13,22),fill=(0,0,0,0))
    elif name=="brush":
        line([(5,27),(20,12)],wood,4)
        line([(16,16),(22,10)],gilt,5)
        poly([(19,8),(28,3),(24,13)],ruby)
    elif name=="jar":
        oval(7,12,18,16,leaf)
        rect(9,9,14,5,gilt)
        rect(11,5,10,5,wood)
        oval(11,16,10,9,navy)
    elif name=="press":
        for x in (6,23):rect(x,7,3,20,wood)
        rect(4,7,24,4,soil)
        rect(14,3,4,17,navy)
        rect(9,3,14,2,gilt)
        rect(10,17,12,4,wood)
        rect(10,21,12,4,page)
        rect(3,25,26,3,soil)
    elif name=="window":
        poly([(6,28),(6,11),(16,3),(26,11),(26,28)],navy)
        for x in (8,17):
            for j in range(3):rect(x,11+5*j,7,4,[leaf,gilt,seal][j])
    elif name=="banner":
        poly([(7,6),(25,6),(25,22),(16,28),(7,22)],ruby)
        rect(3,5,26,3,wood)
        line([(11,11),(16,21),(21,11)],gilt,3)
    elif name=="poet":
        oval(9,7,14,14,wood)
        oval(6,4,20,8,ruby)
        for x in (12,18):rect(x,13,2,2,navy)
        rect(7,19,18,9,ruby)
        line([(14,27),(27,12)],page,3)
    elif name=="tutor":
        oval(8,7,15,14,page)
        rect(4,6,23,4,navy)
        rect(9,4,13,3,navy)
        rect(7,18,17,10,leaf)
        poly([(9,15),(15,26),(21,15)],quartz)
        for x in (11,17):rect(x,12,2,2,navy)
        line([(22,25),(28,8)],wood)
    elif name=="binder":
        oval(13,3,8,8,navy)
        oval(9,7,15,13,wood)
        for x in (12,18):rect(x,12,2,2,navy)
        for j in range(3):
            rect(6+j,17+4*j,18,4,[ruby,leaf,navy][j])
            rect(9+j,18+4*j,14,2,page)
    elif name=="desk":
        for x in (6,23):rect(x,15,3,12,soil)
        rect(4,12,24,6,wood)
        rect(8,8,14,6,page)
        line([(17,11),(24,4)],leaf,3)
    elif name=="wax":
        rect(6,18,20,8,ruby)
        oval(8,14,16,8,seal)
        oval(11,3,10,13,wood)
        rect(9,12,14,4,gilt)
    else:
        rect(7,5,18,22,page)
        rect(10,8,3,16,ruby)
        rect(10,8,10,3,ruby)
        rect(10,15,8,3,ruby)
        oval(17,17,6,6,gilt)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["inkfolio."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["royal","scribe","manuscript",name],
        theme=["royal","scribe"], file=f"portable/inkfolio/{name}.png",
        preview=f"portable/inkfolio/{name}.png", version="0.1.0", style="pixel-art",
        source="source/inkfolio.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




write=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    nib(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'quill.png').tobytes()
    unique.add(cell.tobytes())
    write.paste(cell,(32*frame,0))
assert len(unique)==8
write.save(out/"write.png")
records["inkfolio.quill"]["animations"]={"nib":dict(file="portable/inkfolio/write.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"inkfolio.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Royal Scriptorium Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"inkfolio-v0.1.0-contact-sheet.png")

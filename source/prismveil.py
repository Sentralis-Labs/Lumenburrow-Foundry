"""Draw sixteen prismveil sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/prismveil")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["pivot","bend","splitter","iris","chart","eclipse","solar","register","keeper","receiver","gate","switch","lens","dial","latch","key"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    void,stone,edge,bronze,beam,mint,blue,glass,lilac="#17162e","#37385b","#6379a2","#c88746","#ffe795","#9be8d6","#275477","#3faec0","#ebc9e9"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def star(x,y,c):
        rect(x-2,y,5,1,c)
        rect(x,y-2,1,5,c)
        rect(x-1,y-1,3,3,c)
    def base():
        rect(7,25,18,3,stone)
        rect(10,22,12,3,edge)
        rect(13,18,6,5,bronze)
    if name=="pivot":
        base()
        for x in [5,24]:rect(x,11,3,16,bronze)
        rect(4,11,24,4,gold)
        oval(8,3,16,20,blue)
        oval(10,5,12,16,glass)
        line([(11,15),(19,7)],mint,2)
        line([(14,17),(19,12)],mint,1)
    elif name=="bend":
        base()
        line([(3,14),(17,14),(17,3)],glass,4)
        line([(3,14),(17,14),(17,3)],mint,1)
        line([(10,7),(24,21)],bronze,4)
        line([(10,8),(22,20)],beam,2)
        star(16,13,light)
    elif name=="splitter":
        base()
        line([(2,14),(14,14)],gold,3)
        for i,c in enumerate([mint,glass,lilac]):
            line([(16,14),(28,6+7*i)],c)
        poly([(16,4),(24,20),(8,20)],edge)
        poly([(16,8),(16,19),(11,19)],mint)
        poly([(16,8),(21,19),(16,19)],blue)
    elif name=="iris":
        oval(4,4,24,24,edge)
        oval(6,6,20,20,stone)
        poly([(7,16),(16,9),(25,16),(16,23)],bronze)
        oval(12,11,9,11,void)
        star(16,16,mint)
    elif name=="chart":
        rect(5,4,22,24,edge)
        rect(7,6,18,20,void)
        p=[(10,17),(14,10),(21,12),(19,21),(10,17)]
        line(p,glass,1)
        for x,y in p:star(x,y,beam)
    elif name=="eclipse":
        base()
        oval(6,3,20,20,gold)
        oval(10,4,16,16,void)
        star(20,11,lilac)
    elif name=="solar":
        for p in [[(16,3),(16,28)],[(3,16),(28,16)],[(7,7),(25,25)],[(7,25),(25,7)]]:line(p,bronze,3)
        oval(7,7,19,19,gold)
        oval(11,11,11,11,stone)
        star(16,16,beam)
    elif name=="register":
        rect(5,14,22,14,stone)
        rect(3,13,26,3,edge)
        for i,c in enumerate([mint,lilac,gold]):
            x=8+i*8
            rect(x-2,18,4,6,void)
            rect(x-1,19,2,2+i,c)
            poly([(x,4+i*2),(x+3,10),(x,13),(x-3,10)],c)
    elif name=="keeper":
        poly([(11,12),(21,12),(25,27),(6,27)],blue)
        poly([(16,4),(24,14),(8,14)],edge)
        rect(11,10,10,5,void)
        for x in [13,18]:rect(x,11,2,2,beam)
        line([(10,15),(16,20),(21,15)],lilac)
        rect(23,8,2,20,bronze)
        star(24,7,mint)
    elif name=="receiver":
        base()
        oval(7,8,18,14,bronze)
        oval(9,9,14,9,blue)
        line([(3,4),(15,14),(28,4)],mint)
        star(15,14,beam)
    elif name=="gate":
        oval(5,3,22,24,stone)
        rect(5,13,22,15,stone)
        rect(8,12,16,16,void)
        oval(8,7,16,14,void)
        for x in (10,15,20):rect(x,11,2,17,edge)
        rect(7,18,18,3,bronze)
        star(16,7,mint)
    elif name=="switch":
        rect(4,23,24,5,stone)
        rect(7,20,18,4,edge)
        rect(11,18,10,3,void)
        line([(15,19),(23,9)],bronze,4)
        oval(20,5,8,8,blue)
        rect(22,6,4,3,mint)
    elif name=="lens":
        base()
        oval(9,4,14,17,glass)
        oval(12,5,9,14,mint)
        poly([(3,8),(13,11),(28,13),(13,15),(3,19)],gold)
        star(26,13,light)
    elif name=="dial":
        base()
        oval(4,9,24,13,bronze)
        oval(6,8,20,11,void)
        for x,y in [(9,12),(19,11),(17,16)]:star(x,y,lilac)
        line([(15,13),(21,4)],gold)
    elif name=="latch":
        rect(7,12,18,15,blue)
        rect(11,6,10,10,bronze)
        rect(13,8,6,5,void)
        rect(9,14,14,10,edge)
        oval(13,15,7,6,void)
        rect(15,20,3,3,void)
    else:
        oval(7,3,18,17,bronze)
        oval(11,4,15,13,(0,0,0,0))
        rect(14,18,4,10,gold)
        rect(17,23,6,3,bronze)
        star(18,11,glass)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["prismveil."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["puzzle","light","mirror",name],
        theme=["fantasy","dungeon"], file=f"portable/prismveil/{name}.png",
        preview=f"portable/prismveil/{name}.png", version="0.1.0", style="pixel-art",
        source="source/prismveil.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"prismveil.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Prismveil   /   Mirror vault     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"prismveil-v0.1.0-contact-sheet.png")

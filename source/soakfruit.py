"""Draw sixteen soakfruit sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/soakfruit")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["bather","citrus","pail","soap","duck","steam","bamboo","locker","tea","flower","towel","brush","tray","stool","shower","pass"]):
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
    nut,honey,sand,brow,mint,pool,ivory,peel,leaf,petal="#8b452b","#e3914d","#facb80","#38213a","#48ded0","#2278a0","#fffde9","#ff8928","#23954f","#ef6983"
    def fruit(u,v):
        oval(u,v,8,8,peel);rect(u+3,v-1,5,2,leaf);rect(u+2,v+2,2,2,sand)
    def bath(f):
        from math import sin,cos,pi
        a=f*pi/4
        x,y=round(2*cos(a)),round(2*sin(a))
        for u in (7,19):oval(u,9+y,6,6,nut)
        oval(6,10+y,20,15,honey)
        for u in (9,19):rect(u,15+y,4,2,brow)
        rect(11,18+y,10,5,nut);rect(14,18+y,4,2,brow)
        fruit(12+x,5+y)
        for u in range(4,28):
            v=23+round(2*sin(a+u*.41))
            rect(u,v,1,4,pool);rect(u,v,1,1,mint)
    if name=="bather":bath(0)
    elif name=="citrus":
        oval(6,7,20,20,peel);oval(13,4,13,6,leaf);oval(8,11,6,5,sand)
    elif name=="pail":
        line([(8,16),(11,6),(21,6),(24,16)],honey,3)
        poly([(5,13),(27,13),(23,26),(9,26)],nut);oval(5,10,22,7,mint)
        rect(8,21,16,2,sand)
    elif name=="soap":
        oval(5,13,22,13,petal);oval(6,10,20,11,ivory)
        for u,v in ((7,5),(16,8),(22,4)):oval(u,v,6,6,mint)
    elif name=="duck":
        oval(4,13,22,12,peel);oval(12,5,13,13,sand)
        oval(18,8,4,4,brow);rect(21,13,7,3,petal);oval(7,14,10,8,sand)
    elif name=="steam":
        for j in range(3):line([(7+j*7,19),(10+j*7,12),(7+j*7,6)],pool,3)
        oval(5,21,22,6,mint)
    elif name=="bamboo":
        for u,v in ((6,10),(13,4),(20,8)):
            rect(u,v,6,27-v,leaf);rect(u,v,6,3,mint);rect(u,19,6,2,sand)
    elif name=="locker":
        rect(7,4,18,24,nut);rect(9,6,14,20,honey)
        for v in (9,12):rect(12,v,8,2,nut)
        rect(10,18,4,5,brow)
    elif name=="tea":
        oval(5,11,22,16,mint);oval(5,8,22,12,ivory);oval(8,10,16,8,leaf)
        rect(14,12,7,2,sand)
    elif name=="flower":
        for u,v in ((5,11),(11,5),(17,9),(16,17),(7,18)):oval(u,v,10,10,petal)
        oval(11,11,10,10,sand)
    elif name=="towel":
        rect(6,5,20,22,mint);rect(10,7,12,20,ivory);rect(6,22,20,3,pool)
    elif name=="brush":
        rect(12,6,8,21,honey);oval(6,5,20,14,nut)
        for j in range(4):rect(9+j*4,6,2,9,sand)
    elif name=="tray":
        for u,v in ((6,13),(11,6),(18,12)):fruit(u,v)
        rect(4,19,24,6,nut);rect(6,21,20,2,honey)
    elif name=="stool":
        for u in (7,20):rect(u,13,5,13,nut)
        oval(4,6,24,11,honey);rect(9,18,14,3,nut)
    elif name=="shower":
        rect(5,6,5,21,leaf);rect(8,7,15,4,leaf);oval(14,9,13,6,peel)
        for u in (15,20,25):rect(u,18,2,7,pool)
    else:
        oval(5,5,22,22,leaf);oval(8,8,16,16,mint)
        line([(9,17),(14,22),(23,10)],pool,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["soakfruit."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["spa","capybara","citrus",name],
        theme=["spa","capybara"], file=f"portable/soakfruit/{name}.png",
        preview=f"portable/soakfruit/{name}.png", version="0.1.0", style="pixel-art",
        source="source/soakfruit.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




bathing=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    bath(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'bather.png').tobytes()
    unique.add(cell.tobytes())
    bathing.paste(cell,(32*frame,0))
assert len(unique)==8
bathing.save(out/"bathing.png")
records["soakfruit.bather"]["animations"]={"bath":dict(file="portable/soakfruit/bathing.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"soakfruit.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Capybara Spa Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"soakfruit-v0.1.0-contact-sheet.png")

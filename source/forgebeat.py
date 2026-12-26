"""Draw sixteen forgebeat sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/forgebeat")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
work=Image.new('RGBA',(256,512))
for index, name in enumerate(["anvil","bellows","wheel","loom","saw","oven","spindle","press","mortar","lathe","forge","grind","vat","needle","mill","candle"]):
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
    def animate(f):
        from math import sin,cos,pi
        a=f*pi/4
        u,v=round(3*sin(a)),round(3*cos(a))
        iron,silver,fire,oak,wheat,mint="#393550","#9cb4bf","#ff6240","#894530","#ffc463","#57c6aa"
        def orbit(x,y,r,phase=0):
            return (x+round(r*cos(a+phase)),y+round(r*sin(a+phase)))
        def spoke(x,y,r):
            oval(x-r,y-r,2*r+1,2*r+1,oak)
            for j in range(4):
                line([(x,y),orbit(x,y,r,j*pi/2)],wheat)
            oval(x-3,y-3,7,7,iron)
            oval(*orbit(x,y,r-3),3,3,mint)
        if name=="anvil":
            rect(8,24,16,5,oak)
            poly([(3,17),(29,17),(23,21),(18,21),(21,25),(11,25),(13,20),(6,20)],silver)
            rect(10,15,12,3,fire)
            line([(26,11),(13+u,9+v)],wood,3)
            rect(9+u,6+v,8,6,iron)
            rect(9+u,10+v,8,2,silver)
        elif name=="bellows":
            poly([(4,15),(22,8+v),(22,23-v),(4,18)],red)
            for k in range(3):
                x=10+k*4
                line([(x,15-k*2+v//2),(x,18+k*2-v//2)],oak)
            line([(5,15),(27,6+v)],wood,3)
            line([(5,17),(27,25-v)],wood,3)
            rect(2,15,4,4,silver)
            rect(22+u,14,3,5,wheat)
        elif name=="wheel":
            rect(6,23,20,5,wood)
            spoke(15,14,11)
        elif name=="loom":
            for x in (5,24):rect(x,4,3,24,wood)
            for x in range(9,24,3):rect(x,6,2,19,cream)
            for y in (6,23):rect(4,y,24,3,oak)
            rect(8,18,16,6,mint)
            rect(13+2*u,13+v,6,4,red)
        elif name=="saw":
            rect(4,18,23,9,oak)
            oval(4,18,9,9,wheat)
            rect(8+u,11+v//2,18,5,silver)
            for i in range(5):
                rect(9+u+3*i,16+v//2,2,2,iron)
            rect(6+u,8+v//2,4,9,wood)
        elif name=="oven":
            oval(3,4,26,24,wood)
            rect(3,16,26,12,oak)
            oval(8,10,16,16,iron)
            rect(8,18,16,8,iron)
            poly([(9,23),(13+u,12+v),(17,18),(21,14-v),(22,24)],fire)
            oval(14+u,19,6,6,wheat)
        elif name=="spindle":
            line([(16,3),(16+u,19)],oak,3)
            oval(8+u,13+v,16,8,wood)
            rect(13+u,17+v,6,8,cream)
            line([(17+u,23+v),(25,27)],mint)
        elif name=="press":
            for x in (5,24):rect(x,7,3,21,oak)
            rect(3,6,26,4,wood)
            rect(10+u,3,13,3,iron)
            rect(14,5,4,11+v,silver)
            rect(8,14+v,16,4,iron)
            rect(4,25,24,4,wood)
            rect(10,18+v,12,7-v,red)
        elif name=="mortar":
            line([(16,20),(19+2*u,8+v)],silver,6)
            poly([(4,15),(27,15),(21,26),(11,26)],iron)
            rect(6,15,19,4,silver)
            rect(10,25,12,3,oak)
        elif name=="lathe":
            rect(3,21,26,5,oak)
            for x in (4,24):rect(x,9,4,14,iron)
            rect(8,11,16,8,wood)
            rect(13,10,6,10,wheat)
            rect(9+u,14+v,11,2,cream)
        elif name=="forge":
            rect(4,13,24,15,iron)
            for j in range(3):
                poly([(5+6*j,21),(9+6*j+u,7+v+j),(15+6*j,21)],fire if j!=1 else wheat)
            rect(3,22,26,3,silver)
            rect(13+u,6-v,3,3,wheat)
        elif name=="grind":
            for x in (8,21):rect(x,15,4,13,wood)
            oval(6,4,20,20,silver)
            line([(16,14),orbit(16,14,8)],iron,3)
            oval(*orbit(15,13,8),4,4,fire)
        elif name=="vat":
            rect(5,11,22,16,wood)
            for y in (15,23):rect(5,y,22,3,iron)
            oval(5,8,22,8,mint)
            line([(16+u,13),(17+2*u,6+v)],oak,3)
        elif name=="needle":
            rect(5,19,22,8,mint)
            line([(4,12),(9,7),(17+u,8+v)],red)
            line([(17+u,8+v),(11+u,23+v)],silver,3)
            rect(16+u,8+v,2,2,iron)
        elif name=="mill":
            poly([(6,28),(11,7),(21,7),(26,28)],wood)
            for i in range(4):
                line([(16,15),orbit(16,15,11,i*pi/2)],cream if i else red,4)
            oval(13,12,7,7,oak)
        else:
            rect(6,21,20,8,iron)
            oval(6,18,20,6,wheat)
            line([(9+u,5+v),(23+u,5+v)],oak,3)
            for x in (10,16,22):rect(x+u,6+v,3,13,cream)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["forgebeat."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["medieval","craft","workshop",name],
        theme=["medieval","craft"], file=f"portable/forgebeat/{name}.png",
        preview=f"portable/forgebeat/{name}.png", version="0.1.0", style="pixel-art",
        source="source/forgebeat.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




    unique=set()
    for frame in range(8):
        cell=Image.new("RGBA",(32,32))
        draw=ImageDraw.Draw(cell)
        animate(frame)
        bounds=cell.getbbox()
        assert bounds and min(bounds[:2])>=1 and max(bounds[2:])<=31,(name,frame,bounds)
        if frame==0: assert cell.tobytes()==Image.open(out/(name+".png")).tobytes()
        unique.add(cell.tobytes())
        work.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["forgebeat."+name]["animations"]={"work":dict(file="portable/forgebeat/work.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
work.save(out/"work.png")
atlas.save(out/"atlas.png")
(out/"forgebeat.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Medieval Craft Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"forgebeat-v0.1.0-contact-sheet.png")

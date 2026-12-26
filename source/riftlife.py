"""Draw sixteen riftlife sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/riftlife")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["bell","chimney","brine","sulfur","worm","shrimp","mussel","angler","probe","core","sonar","suit","sub","lamp","plume","bubbles"]):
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
    sea,reef,deep,cold,snow,ember,crust,petal="#245486","#1aafbc","#282051","#7bece1","#fff3ca","#ff804a","#a74354","#ef72ae"
    def pulse(f):
        from math import sin,cos,pi
        t=f*pi/4
        for j in range(4):
            for v in range(14,26-j%2*3):
                rect(9+j*4+round(2*sin(t+v*.44+j)),v,2,1,reef)
        x,y=round(2*cos(t)),round(2*sin(t))
        oval(6+x,6+y,20-x*2,13-y,sea)
        oval(9+x,7+y,14-x*2,8-y,reef)
        rect(7+x,15,18-2*x,3,cold);oval(11+x,8+y,5,4,snow)
    def tube(u,v,h,c):
        poly([(u-5,v+h),(u-3,v),(u+3,v),(u+6,v+h)],c)
        oval(u-4,v-2,9,5,ember);oval(u-2,v-1,5,3,deep)
    if name=="bell":pulse(0)
    elif name=="chimney":
        tube(13,7,20,sea);tube(21,15,13,deep)
    elif name=="brine":
        oval(4,9,24,18,deep);oval(4,7,24,14,reef);oval(7,9,18,9,cold)
        oval(11,11,8,5,sea)
    elif name=="sulfur":
        for u,h in ((5,14),(12,21),(18,12)):
            poly([(u,26),(u+2,26-h),(u+8,19),(u+7,26)],ember);rect(u+2,22-h//2,3,5,snow)
    elif name=="worm":
        for u,h in ((8,12),(15,17),(22,10)):
            rect(u-2,26-h,5,h,sea);rect(u-1,26-h,3,h,snow);oval(u-4,19-h,9,10,petal);rect(u-1,20-h,3,7,crust)
    elif name=="shrimp":
        oval(5,7,21,15,ember);oval(5,13,14,9,crust);oval(8,10,6,5,deep)
        poly([(16,19),(25,17),(27,26)],petal)
    elif name=="mussel":
        oval(7,4,18,23,deep);oval(10,7,12,17,sea);rect(12,8,3,10,reef)
    elif name=="angler":
        line([(11,13),(15,5),(24,6),(25,11)],sea)
        oval(21,8,7,7,cold);oval(4,10,17,17,deep);oval(13,12,5,5,snow)
        poly([(16,19),(23,17),(21,22)],ember)
    elif name=="probe":
        rect(10,8,12,16,sea);rect(13,4,6,23,cold);rect(9,10,14,5,ember)
    elif name=="core":
        rect(9,5,14,22,deep)
        for j,c in enumerate((sea,cold,crust,ember)):rect(11,7+j*5,10,4,c)
    elif name=="sonar":
        for j,c in enumerate((deep,reef,sea,cold)):oval(4+j*3,4+j*3,24-6*j,24-6*j,c)
        line([(16,16),(23,7)],snow)
    elif name=="suit":
        oval(5,4,22,21,ember);oval(8,6,16,15,deep);rect(10,10,7,3,cold);rect(7,22,18,5,sea)
    elif name=="sub":
        rect(11,7,9,9,sea);oval(4,12,24,13,ember);oval(17,13,9,10,sea);oval(19,15,5,5,cold)
    elif name=="lamp":
        poly([(13,14),(18,5),(28,19),(15,21)],cold);rect(5,12,12,10,sea);rect(6,21,5,6,deep)
    elif name=="plume":
        tube(16,20,7,deep)
        for j in range(4):oval(6+j%2*5,4+j*3,13-j,9,sea if j%2 else reef)
    else:
        for u,v,r in ((6,5,10),(17,10,8),(9,18,9)):
            oval(u,v,r,r,reef);oval(u+1,v+1,r-2,r-2,sea);rect(u+2,v+2,3,2,snow)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["riftlife."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["abyss","vent","ocean",name],
        theme=["abyss","vent"], file=f"portable/riftlife/{name}.png",
        preview=f"portable/riftlife/{name}.png", version="0.1.0", style="pixel-art",
        source="source/riftlife.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




pulsing=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    pulse(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'bell.png').tobytes()
    unique.add(cell.tobytes())
    pulsing.paste(cell,(32*frame,0))
assert len(unique)==8
pulsing.save(out/"pulsing.png")
records["riftlife.bell"]["animations"]={"pulse":dict(file="portable/riftlife/pulsing.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"riftlife.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Abyssal Vent Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"riftlife-v0.1.0-contact-sheet.png")

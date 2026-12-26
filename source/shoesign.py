"""Draw sixteen shoesign sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/shoesign")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["sign","arch","stall","hatch","hitch","manger","loft","saddle","bridle","rugs","groom","collar","shoes","brush","halter","bale"]):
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
    mahogany,oak,green,linen,steel="#692f34","#d08646","#236351","#fee3b2","#384574"
    def shoe(f):
        d=[0,2,4,3,1,-2,-4,-3][f]
        rect(4,4,24,3,mahogany)
        for x in (10,21):line([(x,6),(x+d,12)],steel)
        rect(7+d,10,18,17,green)
        line([(11+d,14),(11+d,20),(14+d,23),(18+d,23),(21+d,20),(21+d,14)],sun,3)
    def frame():
        for u in (4,24):rect(u,6,4,21,mahogany);rect(u-1,23,6,5,steel)
        rect(3,4,26,5,oak)
    def rack():
        for u in (5,24):rect(u,8,3,19,mahogany)
        rect(4,6,24,4,oak)
    if name=="sign":shoe(0)
    elif name=="arch":
        frame()
        for u in (6,25):line([(u,15),(16,6)],mahogany,3)
        rect(12,6,8,5,green)
    elif name=="stall":
        frame()
        rect(8,17,16,10,oak)
        for x in range(9,24,4):rect(x,9,2,9,steel)
        rect(8,18,16,2,mahogany)
    elif name=="hatch":
        frame()
        for x in (8,20):rect(x,10,4,8,green)
        rect(8,19,16,8,oak)
        line([(10,26),(21,19)],mahogany)
    elif name=="hitch":
        rect(3,12,26,4,oak)
        for x in (5,15,25):
            rect(x,10,3,16,mahogany)
            poly([(x-2,10),(x+1,5),(x+3,10)],green)
        for x in (9,19):oval(x,14,5,5,sun);oval(x+1,15,3,3,mahogany)
    elif name=="manger":
        frame()
        for x in range(8,23,4):line([(x,19),(x+2,12)],sun,3)
        rect(8,17,16,7,oak)
        for x in (9,14,19):rect(x,17,2,7,mahogany)
    elif name=="loft":
        frame()
        rect(3,12,26,5,mahogany)
        for x in (4,12,18,25):rect(x,5,2,8,green)
        rect(3,4,26,2,green)
    elif name=="saddle":
        rect(12,16,8,11,mahogany)
        rect(6,25,20,3,oak)
        rect(6,12,20,8,green)
        poly([(4,5),(12,9),(20,9),(27,5),(27,13),(4,13)],mahogany)
        rect(10,11,2,10,oak);oval(8,18,6,6,sun);oval(9,19,4,4,steel)
    elif name=="bridle":
        rack()
        for x in (8,16):
            oval(x,8,8,15,mahogany);oval(x+2,10,4,11,linen)
            rect(x,15,8,2,sun)
    elif name=="rugs":
        rack()
        for j in range(3):
            rect(8+j*6,8,5,10+3*j,red if j%2 else green)
            rect(8+j*6,15+3*j,5,2,sun)
    elif name=="groom":
        rect(5,12,22,15,mahogany)
        for y in (13,18,23):rect(7,y,18,3,green);rect(14,y,4,2,sun)
        for j in range(3):rect(7+5*j,5+j,4,7-j,oak)
    elif name=="collar":
        rack()
        oval(8,7,16,20,mahogany);oval(11,10,10,14,oak);oval(13,12,6,9,steel)
        for x in (8,21):rect(x,15,3,4,sun)
    elif name=="shoes":
        rect(4,6,24,20,green)
        for y in (8,17):
            for x in (6,13,20):line([(x,y),(x,y+5),(x+4,y+5),(x+4,y)],linen)
    elif name=="brush":
        rect(10,6,12,6,mahogany);rect(5,10,22,7,oak)
        for u in range(6,27,3):rect(u,17,2,9,soil)
    elif name=="halter":
        line([(6,7),(24,9),(19,25),(10,25),(6,7)],mahogany,3)
        line([(8,18),(22,18)],oak)
        oval(18,15,7,7,sun);oval(20,17,3,3,mahogany)
    else:
        oval(4,5,24,23,sun)
        oval(8,8,16,17,mahogany);rect(7,17,18,7,oak)
        for x in (9,16,22):rect(x,14,2,12,soil)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["shoesign."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["stable","horse","coaching",name],
        theme=["stable","horse"], file=f"portable/shoesign/{name}.png",
        preview=f"portable/shoesign/{name}.png", version="0.1.0", style="pixel-art",
        source="source/shoesign.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




swinging=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    shoe(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'sign.png').tobytes()
    unique.add(cell.tobytes())
    swinging.paste(cell,(32*frame,0))
assert len(unique)==8
swinging.save(out/"swinging.png")
records["shoesign.sign"]["animations"]={"shoe":dict(file="portable/shoesign/swinging.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"shoesign.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Coaching Inn Stable Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"shoesign-v0.1.0-contact-sheet.png")

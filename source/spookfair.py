"""Draw sixteen spookfair sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/spookfair")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["lantern","cart","ghost","hat","broom","moon","bat","pie","candy","ticket","drum","crown","apple","candle","scarecrow","wreath"]):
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
    ember,flame,wick,linen="#dc5325","#ff9736","#57293a","#efe5d1"
    def glow(f):
        rect(14,4,4,7,moss)
        oval(4,9,24,18,ember)
        oval(9,8,14,20,flame)
        c=["#fff486","#ffdb61","#ffb330","#ffe678","#fffef0","#ffca52","#fff8ae","#ffd381"][f]
        for x in (8,18):
            poly([(x,17),(x+3,11),(x+6,17)],wick)
            rect(x+2,15,3,2,c)
        rect(9,20,14,4,wick)
        rect(10,21,12,2,c)
        rect(13,20,3,2,flame)
    if name=="lantern": glow(0)
    elif name=="cart":
        line([(21,17),(28,9)],soil)
        for x in (5,14): oval(x,9,10,9,flame)
        rect(4,15,21,7,wood)
        for x in (5,17):
            oval(x,20,8,8,wick)
            oval(x+2,22,4,4,sun)
    elif name=="ghost":
        oval(6,4,20,21,linen)
        rect(6,15,20,9,linen)
        for x in (6,13,20):oval(x,20,6,7,linen)
        for x in (11,19):rect(x,11,3,5,ink)
    elif name=="hat":
        poly([(6,22),(13,7),(22,4),(18,11),(24,23)],plum)
        rect(9,17,13,4,ember)
        rect(14,17,4,4,sun)
        oval(3,21,26,6,wick)
    elif name=="broom":
        line([(9,21),(26,4)],soil,3)
        poly([(3,22),(12,15),(17,20),(10,29)],sun)
        line([(10,17),(15,22)],red)
    elif name=="moon":
        pts=[(23,4),(15,4),(7,10),(5,19),(10,26),(21,28),(27,23),(17,22),(13,16),(16,9)]
        poly(pts,sun)
        rect(23,10,2,8,flame)
        rect(20,13,8,2,flame)
    elif name=="bat":
        for j in (1,-1):
            poly([(16,16),(16+j*9,8),(16+j*13,11),(16+j*12,20),(16+j*7,17),(16+j*4,22)],plum)
        oval(12,11,9,13,ink)
        for x in (14,17):rect(x,14,2,2,sun)
    elif name=="pie":
        oval(4,12,24,14,soil)
        oval(3,9,26,14,sun)
        oval(6,11,20,10,ember)
        for j in range(3):oval(11+j,12-j*3,11-2*j,5,linen)
    elif name=="candy":
        poly([(3,9),(29,23),(29,8),(3,24)],pink)
        oval(8,8,16,16,red)
        line([(11,20),(19,10)],linen,3)
    elif name=="ticket":
        rect(4,9,24,14,ember)
        rect(6,11,20,10,sun)
        for j in range(4):rect(20,9+4*j,1,2,soil)
        poly([(13,11),(17,16),(13,20),(9,16)],red)
    elif name=="drum":
        rect(6,10,20,15,red)
        oval(6,20,20,7,soil)
        line([(6,12),(11,23),(16,12),(21,23),(25,12)],sun)
        oval(6,7,20,7,linen)
        line([(4,3),(12,11)],wood)
    elif name=="crown":
        poly([(4,8),(11,15),(16,5),(21,15),(28,8),(25,24),(7,24)],sun)
        rect(7,22,19,3,ember)
        oval(13,14,6,6,red)
    elif name=="apple":
        rect(15,4,2,9,soil)
        oval(16,5,10,5,moss)
        for x in (5,13):oval(x,10,14,17,red)
        oval(8,13,4,5,pink)
    elif name=="candle":
        oval(5,21,22,7,wood)
        rect(11,12,10,12,linen)
        rect(13,13,2,6,sun)
        poly([(17,3),(12,10),(16,13),(20,10)],flame)
    elif name=="scarecrow":
        rect(15,10,3,19,wood)
        rect(3,16,26,3,wood)
        poly([(9,15),(22,15),(24,25),(8,25)],moss)
        oval(9,6,14,11,flame)
        rect(6,6,21,3,soil)
        rect(11,3,11,4,soil)
        for x in (12,18):rect(x,11,2,2,ink)
    else:
        oval(5,6,22,22,moss)
        oval(10,10,12,12,wick)
        for x,y in [(5,8),(20,7),(11,20)]:oval(x,y,8,8,flame)
        rect(15,3,3,6,red)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["spookfair."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["pumpkin","festival","autumn",name],
        theme=["pumpkin","festival"], file=f"portable/spookfair/{name}.png",
        preview=f"portable/spookfair/{name}.png", version="0.1.0", style="pixel-art",
        source="source/spookfair.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




flicker=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    glow(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'lantern.png').tobytes()
    unique.add(cell.tobytes())
    flicker.paste(cell,(32*frame,0))
assert len(unique)==8
flicker.save(out/"flicker.png")
records["spookfair.lantern"]["animations"]={"glow":dict(file="portable/spookfair/flicker.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"spookfair.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Pumpkin Festival Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"spookfair-v0.1.0-contact-sheet.png")

"""Draw sixteen cordpine sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/cordpine")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["guide","helmet","harness","trolley","bridge","barrel","ladder","net","platform","marker","tires","beam","stop","stool","rings","kit"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    spruce,pine,tan,bark,sand,iron,rope,orange="#194440","#418357","#dc8951","#723545","#ffcc75","#807088","#bf7955","#eb5428"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def post(x,y):
        rect(x,y,5,28-y,bark)
        rect(x,y,3,27-y,tan)
        rect(x-1,y+2,7,3,spruce)
        rect(x,y+2,3,1,sky)
    def plank(x,y,w):
        rect(x,y,w,4,bark)
        rect(x,y,w,2,tan)
        rect(x+1,y,w//2,1,sand)
    def wheel(x,y,r):
        oval(x-r,y-r,2*r+1,2*r+1,spruce)
        oval(x-r+3,y-r+3,r*2-5,r*2-5,iron)
        rect(x-1,y-1,3,3,gold)
    if name=="guide":
        rect(10,18,4,10,spruce)
        rect(18,18,4,10,spruce)
        rect(9,13,14,9,pine)
        line([(11,13),(18,21)],gold)
        rect(11,6,10,8,sand)
        rect(17,9,2,2,ink)
        oval(9,3,13,7,spruce)
        rect(12,7,14,2,pine)
        line([(22,17),(27,12)],tan,3)
    elif name=="helmet":
        oval(5,8,21,18,orange)
        oval(6,8,18,13,gold)
        rect(5,19,23,4,orange)
        rect(11,10,6,2,light)
        line([(10,22),(14,27),(21,27),(23,22)],iron)
    elif name=="harness":
        for x,y in [(5,14),(16,14)]:
            line([(x+4,17),(x+1,5),(x+8,5),(x+6,16)],teal,3)
            line([(x+1,18),(x+2,26),(x+9,24),(x+9,18)],orange,3)
        rect(4,14,24,5,pine)
        rect(13,14,6,5,gold)
    elif name=="trolley":
        line([(3,10),(28,14)],iron)
        for x,y in [(9,10),(22,12)]:wheel(x,y,5)
        line([(8,13),(13,19),(20,19),(24,15)],orange,3)
        line([(16,20),(16,26),(21,26),(21,23)],iron)
    elif name=="bridge":
        for x in [4,23]:post(x,6)
        line([(6,13),(15,16),(25,13)],rope)
        line([(5,18),(15,22),(25,18)],spruce,2)
        for x in range(3,27,5):plank(x,21-(x-13)**2//32,4)
    elif name=="barrel":
        rect(11,9,12,19,bark)
        oval(12,9,17,19,tan)
        oval(3,9,18,19,rope)
        oval(6,12,12,14,ink)
        rect(21,10,2,17,spruce)
    elif name=="ladder":
        for x in (8,21):rect(x,3,2,25,rope)
        for y in range(5,26,6):plank(6,y,19)
    elif name=="net":
        for x in range(5,27,5):rect(x,6,2,22,rope)
        for y in range(6,28,5):rect(5,y,22,2,tan)
        plank(3,4,26)
    elif name=="platform":
        post(13,4)
        line([(6,16),(15,23),(25,16)],bark,3)
        plank(3,13,26)
        for x in (5,23):rect(x,5,3,9,spruce)
        rect(5,6,21,2,rope)
    elif name=="marker":
        post(13,5)
        for y,c,d in [(6,pine,1),(15,orange,-1)]:
            poly([(16-10*d,y),(16+7*d,y),(16+12*d,y+3),(16+7*d,y+6),(16-10*d,y+6)],c)
            rect(10,y+3,11,1,light)
    elif name=="tires":
        for x,y in [(9,20),(22,11)]:
            rect(x,4,2,y-4,rope)
            wheel(x,y,7)
            oval(x-3,y-3,7,7,ink)
    elif name=="beam":
        for x in (5,21):post(x,17)
        plank(3,15,26)
        line([(6,10),(15,13),(25,10)],teal)
        rect(5,3,2,13,rope)
        rect(24,3,2,13,rope)
    elif name=="stop":
        rect(13,4,6,24,bark)
        rect(7,9,18,16,orange)
        for y in [10,16,22]:rect(7,y,18,2,light)
    elif name=="stool":
        for x in (6,23):rect(x,20,3,8,spruce)
        plank(4,19,24)
        plank(8,15,16)
        plank(11,11,10)
    elif name=="rings":
        for x,y in [(8,14),(22,21)]:
            rect(x,3,2,y-3,rope)
            line([(x-5,y-4),(x+5,y-4),(x+5,y+5),(x-5,y+5),(x-5,y-4)],orange,3)
    else:
        rect(4,14,24,14,spruce)
        line([(11,14),(11,9),(21,9),(21,14)],iron)
        rect(4,14,24,3,pine)
        rect(14,18,4,8,light)
        rect(12,20,8,4,light)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["cordpine."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["rope","adventure","course",name],
        theme=["modern","forest"], file=f"portable/cordpine/{name}.png",
        preview=f"portable/cordpine/{name}.png", version="0.1.0", style="pixel-art",
        source="source/cordpine.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"cordpine.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Cordpine   /   Canopy course     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"cordpine-v0.1.0-contact-sheet.png")

"""Draw sixteen marchtent sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/marchtent")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["tower","ram","wagon","screen","pavise","stones","pavilion","stores","standard","chair","sledge","rations","scout","porter","dispatch","quiver"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    oak,bark,honey,wine,scarlet,cream,steel,iron,linen,plum="#bf6340","#763c32","#ee9e4d","#872438","#df3731","#ffdf98","#84839a","#444066","#dcad77","#502344"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def wheel(x,y):
        oval(x-4,y-4,9,9,iron)
        oval(x-3,y-3,7,7,oak)
        rect(x-1,y-1,3,3,cream)
    def cart():
        rect(5,18,22,5,oak)
        for x in (9,23):wheel(x,23)
    def roof(c):
        poly([(3,13),(11,5),(21,5),(29,13)],c)
        rect(3,13,27,2,honey)
    def tent():
        for x in (5,25):rect(x,11,2,17,bark)
    if name=="tower":
        cart()
        rect(8,6,16,14,bark)
        for y in [9,13,17]:rect(8,y,16,2,oak)
        for x in [7,14,21]:rect(x,3,4,4,oak)
        rect(6,6,20,5,wine)
        rect(14,6,4,4,gold)
    elif name=="ram":
        cart()
        for x in [8,22]:rect(x,10,3,11,bark)
        rect(4,14,19,4,honey)
        rect(3,13,5,6,steel)
        poly([(4,11),(10,5),(23,5),(28,11)],oak)
        rect(4,11,25,2,bark)
    elif name=="wagon":
        cart()
        for x,y in [(11,11),(21,11),(16,7)]:
            oval(x-5,y-4,10,10,iron)
            oval(x-4,y-4,7,7,steel)
        rect(6,13,20,5,bark)
        for x in [7,14,21]:rect(x,12,3,7,honey)
    elif name=="screen":
        for x in range(5,27,5):rect(x,4+x%2*3,4,20,oak)
        for y in (10,19):
            rect(4,y,25,3,steel)
            for x in (6,15,25):rect(x,y,2,2,cream)
    elif name=="pavise":
        rect(5,23,22,5,bark)
        for x in [5,17]:
            rect(x,6,10,18,honey)
            rect(x+1,7,8,15,wine)
            rect(x+4,7,2,15,scarlet)
            oval(x+2,11,6,6,steel)
    elif name=="stones":
        for i in range(3):
            for j in range(i+1):
                x=16+i*5-j*10 if i<2 else 7+9*j
                y=10+i*6
                oval(x-4,y-4,9,10,iron)
                oval(x-3,y-4,6,6,steel)
    elif name=="pavilion":
        tent()
        rect(9,20,3,8,bark)
        rect(20,20,3,8,bark)
        rect(7,18,18,4,oak)
        rect(10,17,12,2,cream)
        roof(wine)
    elif name=="stores":
        tent()
        for x in (8,17):
            rect(x,17,8,10,oak)
            rect(x+3,17,2,10,iron)
        roof(honey)
    elif name=="standard":
        rect(14,4,3,24,oak)
        for j in range(3):
            x=16 if j%2==0 else 4
            y=5+j*6
            rect(x,y,12,6,scarlet if j%2 else wine)
            rect(x+5,y+1,3,3,gold)
        rect(11,25,9,3,steel)
    elif name=="chair":
        line([(8,26),(23,16)],oak,3)
        line([(23,26),(8,16)],oak,3)
        rect(8,7,3,12,bark)
        rect(21,7,3,12,bark)
        for y in [6,16]:rect(7,y,18,4,scarlet)
    elif name=="sledge":
        line([(4,18),(8,26),(28,26)],bark,3)
        rect(8,19,19,5,honey)
        for y in [10,13,16]:rect(16,y,10,3,oak if y==13 else bark)
        rect(8,12,7,7,steel)
    elif name=="rations":
        for x,y in [(5,10),(16,12),(9,17)]:
            rect(x,y,11,11,bark)
            rect(x,y+5,11,2,steel)
            oval(x,y-2,11,5,gold)
            rect(x+2,y,4,1,cream)
    elif name in ("scout","porter"):
        rect(10,21,4,7,bark)
        rect(17,21,4,7,bark)
        rect(9,13,13,10,wine)
        rect(11,7,10,7,linen)
        rect(17,10,2,2,plum)
        if name=="scout":
            oval(8,4,13,6,steel)
            rect(8,7,16,3,iron)
            rect(15,4,2,3,gold)
            line([(10,12),(6,20),(4,24)],scarlet,3)
            rect(21,13,5,3,honey)
        else:
            rect(8,6,13,3,honey)
            rect(5,9,6,13,oak)
            rect(16,15,11,10,oak)
            rect(20,15,3,10,cream)
    elif name=="dispatch":
        rect(7,9,18,17,linen)
        for y in (7,23):rect(5,y,22,4,honey)
        for y in (13,16):rect(10,y,10,1,bark)
        oval(17,17,7,7,wine)
    else:
        rect(9,7,14,21,oak)
        for y in (10,21):rect(8,y,16,3,iron)
        oval(9,5,14,5,bark)
        for j in range(3):
            line([(13+j*3,9),(11+j*5,4)],steel,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["marchtent."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["camp","supply","scout",name],
        theme=["medieval","fantasy"], file=f"portable/marchtent/{name}.png",
        preview=f"portable/marchtent/{name}.png", version="0.1.0", style="pixel-art",
        source="source/marchtent.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"marchtent.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Marchtent   /   Field camp     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"marchtent-v0.1.0-contact-sheet.png")

"""Draw sixteen streetshot sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/streetshot")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["ball","hoop","jersey","shoe","clock","whistle","clipboard","bottle","cone","bench","bag","pump","medal","flag","towel","kit"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,blue,foam,rust,orange,lemon,cream,red,steel="#17233d","#315592","#42cec7","#b44632","#f98333","#ffcf51","#fff3da","#e44045","#7088a0"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def bounce(f):
        y=[7,8,10,15,22,16,11,9][f]
        h=4 if f==4 else 5
        draw.ellipse((8,26,23,28),fill=ink)
        draw.ellipse((9,y-h,22,y+h+1),fill=orange,outline=ink)
        line([(10,y+1),(21,y+1)],rust,1)
        line([(15,y-h),(15,y+h+1)],rust,1)
        for x,d in [(11,2),(20,-2)]:
            line([(x,y-3),(x+d,y),(x,y+4)],rust,1)
        rect(13,y-3,3,1,lemon)
    if name=="ball":
        bounce(0)
    elif name=="hoop":
        rect(5,3,22,14,blue)
        rect(6,4,20,11,cream)
        draw.rectangle((11,8,20,15),outline=red,width=2)
        for x in range(10,23,3):
            line([(x,17),(x+2 if x<16 else x-2,26)],cream,1)
        for y in (20,23,26):
            rect(12,y,9,1,steel)
        rect(8,15,16,3,rust)
        rect(8,15,16,1,orange)
    elif name=="jersey":
        draw.polygon([(6,4),(12,4),(16,9),(19,4),(25,4),(24,11),(27,15),(24,17),(24,27),(7,27),(7,17),(4,15),(7,11)],fill=blue,outline=ink)
        rect(8,23,16,2,foam)
        line([(13,12),(19,12),(15,20)],cream,2)
    elif name=="shoe":
        rect(5,11,9,14,red)
        draw.polygon([(12,13),(21,19),(26,20),(28,25),(8,25)],fill=rust)
        rect(4,24,24,4,cream)
        for i in range(3):
            rect(11+3*i,15+2*i,3,2,cream)
        rect(6,13,6,3,blue)
    elif name=="clock":
        rect(13,19,6,9,steel)
        rect(7,26,18,2,ink)
        rect(4,5,24,16,ink)
        line([(8,9),(13,9),(13,13),(8,13),(8,17),(13,17)],orange)
        line([(18,9),(18,14),(23,14)],orange)
        rect(22,9,2,9,orange)
    elif name=="whistle":
        draw.ellipse((5,12,18,25),fill=steel,outline=ink)
        rect(12,12,15,6,cream)
        rect(15,12,5,3,ink)
        rect(9,17,5,5,blue)
        for i in range(3):
            line([(14,9),(8+i*6,4)],lemon,1)
    elif name=="clipboard":
        rect(7,5,18,23,rust)
        rect(9,7,14,19,cream)
        rect(12,3,8,5,steel)
        draw.rectangle((13,10,18,16),outline=blue)
        line([(11,22),(18,19),(20,13)],red)
        rect(10,20,3,3,foam)
    elif name=="bottle":
        rect(13,3,6,8,blue)
        rect(10,8,12,4,ink)
        rect(9,12,14,16,foam)
        rect(11,14,2,11,cream)
        rect(14,17,9,5,blue)
    elif name=="cone":
        draw.polygon([(6,26),(14,5),(17,5),(25,26)],fill=orange)
        for y,w in [(12,8),(19,14)]:
            rect(16-w//2,y,w,3,cream)
        rect(4,25,24,3,rust)
    elif name=="bench":
        for x in (6,22):
            rect(x,10,4,18,steel)
        rect(4,9,24,5,blue)
        rect(3,18,26,5,ink)
        rect(3,18,26,2,foam)
    elif name=="bag":
        draw.rectangle((11,8,20,16),outline=steel,width=2)
        rect(4,15,24,12,blue)
        rect(6,13,20,4,foam)
        for x in (9,20): rect(x,13,3,14,ink)
        rect(13,19,6,5,lemon)
    elif name=="pump":
        rect(8,6,3,16,steel)
        rect(4,4,11,4,ink)
        rect(6,14,7,12,red)
        rect(3,25,13,3,ink)
        line([(13,23),(18,23),(18,13),(25,13),(25,20)],blue)
        rect(24,19,3,4,steel)
    elif name=="medal":
        line([(8,4),(15,17),(23,4)],red,5)
        draw.ellipse((9,14,22,27),fill=lemon,outline=rust,width=2)
        rect(15,17,2,7,rust)
        rect(13,18,2,2,rust)
    elif name=="flag":
        rect(7,4,3,24,steel)
        draw.polygon([(10,5),(28,10),(10,18)],fill=orange)
        rect(11,7,3,8,red)
    elif name=="towel":
        rect(6,9,20,17,blue)
        rect(9,6,14,16,foam)
        rect(9,17,14,2,cream)
        for x in range(10,23,3): rect(x,22,1,2,cream)
    else:
        rect(9,13,14,12,blue)
        rect(8,10,16,6,orange)
        rect(5,24,22,4,steel)
        rect(13,5,6,5,ink)
        rect(14,17,4,6,cream)
        rect(11,19,10,2,cream)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["streetshot."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["sport","urban","basketball",name],
        theme=["urban","sport"], file=f"portable/streetshot/{name}.png",
        preview=f"portable/streetshot/{name}.png", version="0.1.0", style="pixel-art",
        source="source/streetshot.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




dribble=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    bounce(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'ball.png').tobytes()
    unique.add(cell.tobytes())
    dribble.paste(cell,(32*frame,0))
assert len(unique)==8
dribble.save(out/"dribble.png")
records["streetshot.ball"]["animations"]={"bounce":dict(file="portable/streetshot/dribble.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"streetshot.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Street Basketball Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"streetshot-v0.1.0-contact-sheet.png")

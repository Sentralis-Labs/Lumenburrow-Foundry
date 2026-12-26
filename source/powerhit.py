"""Draw sixteen powerhit sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/powerhit")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["target","vest","visor","emitter","shield","flag","beam","battery","timer","radar","gate","score","star","podium","pass","play"]):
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
    cyan,rose,goldlit,midnight,uv="#32eaed","#ff3b87","#ffd63b","#201d43","#7751b5"
    def pulse(f):
        for j in range(5):
            d=3+j*2
            oval(d,d,32-2*d,32-2*d,[cyan,midnight,rose,midnight,goldlit][j])
        from math import sin,cos,pi
        x,y=round(14+10*cos(pi*f/4)),round(14+10*sin(pi*f/4))
        rect(x,y,4,4,cream)
    if name=="target":pulse(0)
    elif name=="vest":
        poly([(6,5),(11,5),(16,10),(21,5),(26,5),(23,14),(26,27),(6,27),(9,14)],midnight)
        for j in range(3):rect(10+j,13+4*j,12-2*j,2,rose)
    elif name=="visor":
        oval(4,5,24,22,uv)
        rect(3,12,26,9,midnight)
        rect(6,14,20,4,cyan)
    elif name=="emitter":
        rect(6,14,6,13,uv)
        rect(4,8,21,10,midnight)
        rect(24,10,5,6,rose)
        rect(7,10,12,2,cyan)
    elif name=="shield":
        poly([(5,6),(16,3),(27,6),(25,21),(16,28),(7,21)],uv)
        poly([(8,9),(16,6),(24,9),(22,19),(16,24),(10,19)],cyan)
        rect(15,9,2,12,midnight)
    elif name=="flag":
        rect(6,4,3,24,midnight)
        poly([(9,5),(27,5),(22,12),(27,18),(9,18)],rose)
        oval(11,8,7,7,goldlit)
    elif name=="beam":
        for j in range(3):line([(4+j*4,20+j*4),(19+j*4,4+j*4)],[cyan,midnight,rose][j])
    elif name=="battery":
        rect(4,9,22,14,midnight)
        rect(26,13,3,6,uv)
        for j in range(3):rect(7+6*j,11,4,10,cyan)
    elif name=="timer":
        rect(13,3,6,5,goldlit)
        oval(5,6,22,23,uv)
        oval(8,9,16,17,midnight)
        line([(16,11),(16,18),(22,18)],rose)
    elif name=="radar":
        oval(4,4,24,24,midnight)
        poly([(16,16),(16,5),(24,8),(26,16)],teal)
        line([(16,16),(26,16)],cyan)
        rect(10,19,3,3,rose)
    elif name=="gate":
        rect(3,5,26,5,uv)
        for x in (3,23):
            rect(x,9,6,18,midnight)
            rect(x+2,10,2,13,cyan)
        rect(9,7,14,2,rose)
    elif name=="score":
        rect(3,7,26,18,midnight)
        for j in range(6):rect(5+4*j,11,2,10,rose if j<3 else cyan if j<5 else uv)
    elif name=="star":
        poly([(16,3),(20,11),(29,13),(22,19),(24,28),(16,23),(7,28),(9,19),(3,13),(12,11)],rose)
        oval(12,12,8,8,goldlit)
    elif name=="podium":
        for j,h in enumerate([10,18,6]):
            rect(4+8*j,27-h,8,h,uv)
            rect(4+8*j,27-h,8,3,[rose,goldlit,cyan][j])
    elif name=="pass":
        poly([(8,4),(24,4),(21,12),(11,12)],rose)
        rect(6,11,20,17,midnight)
        oval(9,14,7,7,cyan)
        rect(9,23,14,2,cream)
    else:
        oval(5,5,22,22,midnight)
        oval(8,8,16,16,cyan)
        poly([(14,10),(14,22),(22,16)],uv)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["powerhit."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["laser","arena","sport",name],
        theme=["laser","arena"], file=f"portable/powerhit/{name}.png",
        preview=f"portable/powerhit/{name}.png", version="0.1.0", style="pixel-art",
        source="source/powerhit.py", license="CC0-1.0", dependencies=[],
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
    if frame==0: assert cell.tobytes()==Image.open(out/'target.png').tobytes()
    unique.add(cell.tobytes())
    pulsing.paste(cell,(32*frame,0))
assert len(unique)==8
pulsing.save(out/"pulsing.png")
records["powerhit.target"]["animations"]={"pulse":dict(file="portable/powerhit/pulsing.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"powerhit.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Laser Tag Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"powerhit-v0.1.0-contact-sheet.png")

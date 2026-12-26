"""Draw sixteen airchord sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/airchord")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["chime","landing","hall","dais","stair","arch","pool","bell","vane","kite","wheel","ribbons","breeze","socket","sun","cloud"]):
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
    brick,sand,bronze,gold,teal,sky,red,cloth="#9e3e47","#ffc672","#99572a","#ffae30","#1e6a70","#59dcc0","#db3654","#ff7583"
    def ring(f):
        u=[11,13,16,19,21,20,16,12][f]
        rect(5,4,22,3,bronze)
        line([(16,6),(u,13)],teal)
        for j in range(3):
            k=u+5*j-5
            v=10+(j+f)%3
            line([(16+5*(j-1),6),(k,v+2)],teal,2)
            rect(k-2,v+2,4,8+j*2,gold if j%2 else sky)
            rect(k-2,v+9+j*2,4,2,bronze)
    def terrace():
        poly([(4,17),(16,13),(28,17),(28,22),(16,27),(4,22)],brick)
        poly([(4,17),(16,12),(28,17),(16,23)],sand)
    def stand():
        rect(14,11,4,15,bronze);rect(8,24,16,4,teal)
    if name=="chime":ring(0)
    elif name=="landing":
        terrace()
        for j in range(3):rect(10,19+j*3,12,2,gold)
        for u in (6,22):rect(u,10,4,7,brick)
    elif name=="hall":
        terrace()
        for u in (7,22):rect(u,10,3,9,brick)
        poly([(3,11),(16,3),(28,11)],teal);rect(5,11,22,2,sky)
    elif name=="dais":
        terrace()
        oval(11,12,10,7,gold)
        for u in (5,23):rect(u,10,4,12,bronze)
    elif name=="stair":
        for j in range(5):
            rect(10-j,5+4*j,12+j*2,5,brick)
            rect(10-j,5+4*j,12+j*2,2,sand)
    elif name=="arch":
        terrace();line([(8,18),(8,10),(16,5),(24,10),(24,18)],teal,3)
        oval(12,3,8,8,gold);oval(14,5,4,4,sky)
    elif name=="pool":
        terrace();oval(6,9,20,13,bronze);oval(8,10,16,9,sky)
        rect(11,12,6,2,teal)
    elif name=="bell":
        oval(9,5,14,17,teal);rect(6,18,20,5,sky)
        rect(14,21,4,6,gold);rect(12,26,8,2,bronze)
    elif name=="vane":
        stand()
        rect(4,11,22,3,bronze)
        for j in range(3):rect(4+j*3,6+j,2,13-j*2,teal)
        poly([(20,6),(29,12),(20,19)],gold)
    elif name=="kite":
        line([(16,17),(12,23),(17,25),(14,28)],bronze)
        poly([(5,12),(16,3),(27,12),(16,21)],cloth)
        poly([(5,12),(16,3),(16,21)],red)
        oval(13,9,6,6,gold)
    elif name=="wheel":
        stand()
        for j in range(4):
            pts=[(16,14),(5,10),(9,5)]
            for k in range(j):pts=[(30-v,u-2) for u,v in pts]
            poly(pts,[teal,sky,red,gold][j])
        oval(13,11,6,6,bronze)
    elif name=="ribbons":
        rect(6,4,3,24,bronze)
        for j in range(3):
            v=5+j*6
            poly([(9,v),(17,v+2),(26,v),(24,v+4),(17,v+6),(9,v+4)],[teal,red,sky][j])
    elif name=="breeze":
        for j in range(3):
            v=9+j*7
            line([(5,v),(23-j*3,v),(25-j*3,v-4),(21-j*3,v-5)],teal if j%2 else sky)
    elif name=="socket":
        oval(4,10,24,16,brick);oval(4,6,24,16,gold)
        oval(8,8,16,11,bronze);oval(11,11,10,6,teal)
    elif name=="sun":
        for j in range(4):
            for s in (-1,1):rect(5+j*6,15+s*(10 if j in (1,2) else 6),3,3,brick)
        oval(9,9,15,15,gold);oval(11,11,11,11,red)
    else:
        for u,v in ((4,13),(10,8),(17,11)):oval(u,v,11,10,sky)
        rect(6,16,19,6,teal)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["airchord."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["wind","temple","sky",name],
        theme=["wind","temple"], file=f"portable/airchord/{name}.png",
        preview=f"portable/airchord/{name}.png", version="0.1.0", style="pixel-art",
        source="source/airchord.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




swaying=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    ring(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'chime.png').tobytes()
    unique.add(cell.tobytes())
    swaying.paste(cell,(32*frame,0))
assert len(unique)==8
swaying.save(out/"swaying.png")
records["airchord.chime"]["animations"]={"ring":dict(file="portable/airchord/swaying.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"airchord.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Wind Temple Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"airchord-v0.1.0-contact-sheet.png")

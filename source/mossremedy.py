"""Draw sixteen mossremedy sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/mossremedy")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["wheel","mortar","herbarium","retort","seeds","scale","planter","press","cabinet","cauldron","candle","funnel","lectern","terrarium","mushrooms","trolley"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    plum,indigo,blue,pool,wave,ice,reed,leaf,peach,coral,brick,bark="#382c56","#4e4b89","#497fb8","#339ca3","#60d6bc","#c4edeb","#b6ca68","#598658","#ffc389","#fa784f","#a75550","#644253"
    def d(x,y,r,c):
        oval(x-r,y-r,2*r+1,2*r+1,c)
    def ln(p,c,w=2):
        draw.line(p,c,width=w)
    def eye(x,y):
        d(x,y,2,plum);rect(x,y-1,1,1,ice)
    def feet(a,b,h=7):
        for u in (a,b):
            rect(u,28-h,3,h,bark);rect(u-1,26,5,2,brick)
    def flask(u,v,c):
        rect(u-1,v-5,3,5,ice);d(u,v,3,pool);d(u,v+1,2,c)
        rect(u-2,v-6,5,2,brick);rect(u-2,v-1,1,2,ice)
    def sprout(u,v):
        ln([(u,v),(u+1,v-7)],leaf)
        oval(u-4,v-7,5,4,leaf);oval(u+1,v-9,5,5,reed)
    if name=="wheel":
        feet(7,22,15);d(16,13,11,bark);d(16,13,9,brick);d(16,13,7,plum)
        for x,y in [(9,8),(15,5),(22,8),(23,17),(10,18)]:
            ln([(16,13),(x,y)],peach)
            rect(x-1,y,3,6,leaf);rect(x,y+2,2,3,reed)
        d(16,13,3,coral);d(16,13,1,peach)
    elif name=="mortar":
        feet(6,22,9);rect(4,17,24,5,bark);rect(4,17,24,2,brick)
        poly([(6,11),(19,11),(16,17),(9,17)],indigo)
        ln([(12,12),(18,5)],blue,4)
        rect(5,10,14,2,ice);rect(10,14,5,2,blue)
        sprout(23,16)
    elif name=="herbarium":
        feet(8,21,6);rect(6,4,20,21,bark)
        rect(8,6,16,16,peach);rect(10,7,12,14,ice)
        sprout(15,18);d(15,10,2,coral);rect(12,19,8,1,bark)
        rect(4,23,24,2,brick)
    elif name=="retort":
        feet(4,24,18);rect(4,23,23,3,brick)
        rect(7,11,6,3,bark);d(10,11,5,pool)
        d(10,12,3,wave);rect(9,5,3,4,ice)
        ln([(9,6),(17,6),(21,13)],ice)
        for i in (8,11,14):
            rect(16,i,8,2,peach)
        flask(20,20,coral);d(10,20,2,coral)
    elif name=="seeds":
        rect(4,6,24,22,bark);rect(3,5,26,3,brick)
        for i in range(3):
            for j in range(3):
                x,y=6+7*i,9+6*j
                rect(x,y,6,5,brick);rect(x+2,y+1,3,2,peach)
        sprout(15,11)
    elif name=="scale":
        rect(14,7,4,19,bark);rect(9,25,14,3,brick)
        for x,y in [(7,9),(24,6)]:
            ln([(x-4,y+10),(x,y),(x+4,y+10)],brick,1)
            oval(x-4,y+8,9,5,coral)
        ln([(5,9),(26,6)],brick,3);d(16,8,3,peach);d(16,8,1,plum)
    elif name=="planter":
        for x,y in [(9,16),(15,12),(22,17)]:
            rect(x,y,2,9,leaf);sprout(x,y);d(x+1,y-5,2,coral)
        poly([(4,18),(27,18),(24,27),(7,27)],brick)
        rect(4,18,24,3,peach);rect(8,23,15,2,bark)
    elif name=="press":
        feet(6,22,15);rect(5,9,22,4,bark);rect(5,22,22,4,bark)
        rect(14,5,4,14,blue);rect(9,4,14,3,brick)
        for i,c in enumerate((brick,reed,leaf,peach)):
            rect(9,15+2*i,14,2,c)
    elif name=="cabinet":
        feet(6,22,8);rect(5,4,22,20,bark)
        for y in (6,15):
            rect(7,y,18,7,plum)
            for x in (9,15,21):
                rect(x,y+2,4,5,(wave,coral,reed)[x//6-1])
                rect(x+1,y+1,2,2,peach)
        rect(3,3,26,3,brick)
    elif name=="cauldron":
        feet(9,20);oval(5,9,22,16,indigo);oval(8,12,10,9,blue)
        rect(4,9,24,3,plum);oval(6,7,20,4,pool)
        oval(8,7,16,2,wave);d(12,5,2,wave);d(19,3,1,ice)
        rect(11,16,3,2,ice)
    elif name=="candle":
        rect(14,15,4,11,coral);rect(10,25,12,3,brick)
        rect(7,16,18,3,peach)
        for x,y in [(9,13),(16,8),(23,11)]:
            rect(x-2,y,5,17-y,ice)
            d(x,y-3,2,coral);rect(x,y-4,1,3,peach)
    elif name=="funnel":
        feet(5,24,19);rect(5,11,22,3,bark)
        poly([(8,6),(24,6),(17,15),(17,18),(15,18),(15,15)],blue)
        rect(8,6,17,2,wave);flask(16,24,reed)
    elif name=="lectern":
        rect(13,13,6,14,brick);rect(7,25,18,3,bark)
        poly([(6,7),(26,7),(29,18),(3,18)],bark)
        for x in (6,16):
            rect(x,6,9,10,peach);rect(x+2,8,5,1,brick);rect(x+2,11,4,1,bark)
        rect(14,13,2,8,coral)
    elif name=="terrarium":
        feet(6,22,5);oval(5,4,22,21,pool);oval(7,5,18,17,ice)
        oval(8,16,16,7,bark);sprout(15,18)
        rect(10,4,12,3,brick);rect(5,22,22,3,indigo)
    elif name=="mushrooms":
        oval(4,20,24,8,bark);rect(5,20,22,4,brick)
        for x,y in [(10,13),(20,9),(16,18)]:
            rect(x-2,y,5,22-y,peach);oval(x-6,y-5,13,7,coral)
            rect(x-2,y-4,3,2,ice);rect(x+3,y-2,2,2,ice)
    elif name=="trolley":
        d(8,24,3,indigo);d(23,24,3,indigo)
        rect(4,19,24,4,bark);rect(5,8,3,12,brick);rect(3,6,8,3,peach)
        flask(14,15,wave);flask(23,15,coral)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["mossremedy."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["furniture","interior","alchemy",name],
        theme=["fantasy","woodland"], file=f"portable/mossremedy/{name}.png",
        preview=f"portable/mossremedy/{name}.png", version="0.1.0", style="pixel-art",
        source="source/mossremedy.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"mossremedy.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Mossremedy   /   Forest apothecary     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"mossremedy-v0.1.0-contact-sheet.png")

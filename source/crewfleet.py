"""Draw sixteen crewfleet sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/crewfleet")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["paver","mixer","loader","roller","sweeper","excavator","scissors","dumptruck","crane","forklift","grader","dozer","tanker","drill","bucketlift","flatbed"]):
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
    def tire(x,r=3):
        d(x,27-r,r,plum);d(x,27-r,r-2,ice)
    def cab(x,y):
        poly([(x,y),(x+6,y),(x+9,y+6),(x+9,22),(x,22)],coral)
        rect(x+1,y+1,5,5,indigo);rect(x+2,y+1,4,2,wave)
        rect(x+7,19,3,2,peach);rect(x-1,y-1,8,2,peach)
    def track(x,w):
        rect(x,21,w,7,plum);rect(x+1,23,w-2,3,indigo)
        for a in range(x+2,x+w-1,4):
            rect(a,23,2,2,ice)
    if name=="paver":
        rect(5,16,15,6,peach);rect(8,9,6,8,blue)
        rect(6,8,10,2,coral);rect(12,10,2,6,ice)
        poly([(17,15),(29,15),(27,22),(19,22)],brick)
        rect(2,22,7,4,indigo);track(8,14);tire(25,2)
    elif name=="mixer":
        rect(4,19,24,5,brick);cab(19,12)
        poly([(4,11),(11,7),(18,11),(17,17),(12,20),(5,16)],ice)
        ln([(7,10),(11,17)],coral,3);ln([(12,9),(16,15)],pool,2)
        ln([(4,9),(4,15),(2,19)],indigo)
        for x in (7,14,24): tire(x)
    elif name=="loader":
        cab(7,10);rect(3,17,15,5,peach)
        ln([(9,19),(19,15),(24,22)],coral,3)
        poly([(22,17),(24,21),(29,22),(29,25),(22,25)],indigo)
        tire(8,4);tire(18,4)
    elif name=="roller":
        cab(7,9);rect(4,17,14,6,peach)
        tire(8,4);d(23,21,6,plum);d(23,21,5,blue)
        rect(13,20,12,3,coral);d(23,21,1,ice)
    elif name=="sweeper":
        cab(15,11);rect(4,12,11,10,pool)
        rect(6,14,6,2,wave);rect(3,20,24,3,indigo)
        tire(8);tire(18);rect(25,21,2,4,coral)
        poly([(24,24),(27,24),(29,27),(22,27)],brick)
    elif name=="excavator":
        track(3,17);cab(7,12);rect(3,17,11,4,peach)
        ln([(14,17),(19,5),(26,9),(26,18)],coral,3)
        ln([(15,16),(21,9)],ice)
        poly([(25,16),(28,19),(27,22),(21,22),(24,19)],indigo)
        d(19,6,1,plum)
    elif name=="scissors":
        rect(6,20,19,4,coral);tire(10);tire(21)
        for y in (10,15):
            ln([(9,y),(22,y+5)],blue);ln([(9,y+5),(22,y)],pool)
        rect(6,8,19,3,peach)
        for x in (6,14,23):
            rect(x,3,2,6,brick)
        rect(6,3,19,2,coral)
    elif name=="dumptruck":
        cab(19,11);rect(4,19,23,4,bark)
        poly([(2,8),(17,12),(19,18),(5,18)],coral)
        ln([(3,8),(18,12)],peach)
        for x in (7,11,15):
            rect(x,12,2,5,brick)
        tire(8,4);tire(22,4)
    elif name=="crane":
        rect(4,19,23,4,coral);rect(6,14,8,6,blue)
        ln([(9,17),(22,4)],peach,4)
        ln([(23,5),(23,15),(20,15)],ice,1)
        d(22,5,2,coral);rect(19,14,5,3,brick)
        for x in (7,14,24): tire(x)
    elif name=="forklift":
        rect(5,17,14,7,peach);rect(8,8,2,12,indigo)
        rect(7,7,11,2,coral);rect(15,9,2,10,blue)
        rect(19,5,3,19,blue);rect(20,20,10,2,blue)
        rect(23,14,6,6,brick);rect(25,14,1,6,peach)
        tire(8);tire(17)
    elif name=="grader":
        cab(6,10);rect(3,17,10,4,brick)
        ln([(12,16),(24,15),(26,23)],peach,3)
        ln([(16,16),(18,24)],indigo,2)
        ln([(13,22),(20,25)],coral,3)
        tire(6);tire(12);tire(26)
    elif name=="dozer":
        track(3,18);cab(8,9)
        rect(13,15,10,6,peach);rect(19,10,2,6,plum)
        ln([(15,22),(26,19)],brick,3)
        poly([(24,15),(27,15),(26,22),(29,26),(23,26)],blue)
        rect(24,24,5,2,ice)
    elif name=="tanker":
        cab(19,12);rect(3,20,25,3,indigo)
        oval(3,10,16,11,pool);rect(6,12,10,2,wave);rect(9,8,4,3,blue)
        rect(9,15,4,4,ice)
        tire(7);tire(14);tire(24)
    elif name=="drill":
        track(4,16);cab(7,13)
        rect(18,3,4,20,coral);rect(22,5,4,5,blue)
        rect(23,10,2,15,ice)
        for j in range(4):
            ln([(21,11+j*3),(26,13+j*3)],indigo)
        poly([(22,23),(26,23),(24,27)],plum)
    elif name=="bucketlift":
        rect(4,19,20,5,pool);tire(8);tire(20)
        ln([(8,19),(18,14),(12,9),(23,6)],brick,3)
        for a,b in [(8,19),(18,14),(12,9)]:
            d(a,b,2,coral)
        rect(21,4,8,6,blue);rect(21,4,8,2,ice)
    elif name=="flatbed":
        cab(19,12);rect(3,19,25,4,coral)
        for j in range(3):
            rect(4,10+j*3,14,2,coral)
        for x in (5,15):
            rect(x,9,2,10,bark)
        tire(7);tire(14);tire(24)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["crewfleet."+name] = dict(
        name={"bucketlift":"Bucket lift","dumptruck":"Dump truck","scissors":"Scissor lift"}.get(name,name.title()), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["construction","trucks","vehicles",name],
        theme=["urban","modern"], file=f"portable/crewfleet/{name}.png",
        preview=f"portable/crewfleet/{name}.png", version="0.1.0", style="pixel-art",
        source="source/crewfleet.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"crewfleet.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Crewfleet   /   Road machinery     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"crewfleet-v0.1.0-contact-sheet.png")

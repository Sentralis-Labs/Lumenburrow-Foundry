"""Draw sixteen fenlit sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/fenlit")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["cypress","knees","moss","snag","mat","swarm","firefly","lantern","skiff","tent","post","sling","notes","net","desk","keeper"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    night,bark,cedar,honey,pool,deep,fern,leaf,glow,beam="#212032","#805045","#a57352","#e3b86a","#245659","#1d4042","#447360","#719453","#dfe66c","#fff8a9"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def jar(x,y):
        oval(x-4,y-5,9,11,pool)
        oval(x-3,y-4,7,8,glow)
        rect(x-1,y-2,3,3,beam)
        rect(x-3,y-6,7,2,cedar)
    def fringe(x,y):
        for dx,h in [(0,5),(2,9),(5,7),(7,3)]:
            rect(x+dx,y,2,h,fern if dx%2 else leaf)
    if name=="cypress":
        poly([(4,28),(12,21),(14,6),(17,6),(20,22),(27,28)],bark)
        for x in (10,16,22): line([(x,27),(15,18)],cedar)
        for x,y,w in [(3,10,13),(13,8,16),(7,3,15)]:
            oval(x,y,w,7,deep)
            oval(x+1,y,w-3,5,fern)
    elif name=="knees":
        oval(3,23,26,5,pool)
        for x,h in [(5,12),(12,20),(20,7),(24,15)]:
            poly([(x-2,25),(x,25-h),(x+2,26-h),(x+4,25)],bark)
            line([(x,24),(x+1,28-h)],cedar)
    elif name=="moss":
        line([(4,28),(7,14),(16,7),(28,6)],bark,4)
        fringe(11,12)
        fringe(20,8)
        fringe(14,8)
    elif name=="snag":
        poly([(8,28),(13,11),(10,4),(15,7),(19,3),(17,19),(24,28)],bark)
        line([(16,18),(24,13),(25,8)],cedar,3)
        line([(14,16),(6,10)],bark,3)
        line([(15,10),(14,18),(10,26)],cedar)
        oval(13,19,4,6,night)
    elif name=="mat":
        for x,y in [(8,23),(16,18),(23,24),(24,13),(11,14),(16,25),(6,18)]:
            oval(x-4,y-2,9,5,fern)
            oval(x-2,y-2,5,3,leaf)
    elif name=="swarm":
        for x,y in [(6,11),(18,6),(15,17),(26,14),(22,25),(7,23)]:
            oval(x-3,y-3,7,7,leaf)
            rect(x-1,y-1,3,3,beam)
    elif name=="firefly":
        oval(5,10,18,18,leaf)
        oval(6,11,16,16,glow)
        oval(8,14,10,10,beam)
        oval(11,8,14,13,night)
        oval(3,6,14,8,fern)
        oval(13,3,8,10,leaf)
        rect(21,11,3,3,honey)
    elif name=="lantern":
        line([(10,12),(16,4),(22,12)],cedar)
        oval(6,10,20,18,pool)
        oval(9,12,14,14,glow)
        rect(9,9,14,4,bark)
        for x,y in [(12,19),(18,15),(17,22)]:rect(x,y,3,3,beam)
    elif name=="skiff":
        jar(8,15)
        poly([(3,19),(20,21),(29,17),(23,27),(8,27)],bark)
        line([(4,20),(20,22),(28,18)],cedar)
        line([(14,15),(24,27)],honey)
        oval(20,23,7,6,cedar)
    elif name=="tent":
        rect(5,13,22,15,deep)
        poly([(3,14),(15,3),(29,14)],honey)
        poly([(10,28),(16,13),(21,28)],night)
        for x in (5,25):rect(x,14,2,14,cedar)
        jar(22,20)
    elif name=="post":
        line([(8,28),(8,7),(24,6)],bark,4)
        line([(9,17),(18,7)],cedar)
        rect(22,6,1,9,honey)
        jar(22,18)
    elif name=="sling":
        line([(6,20),(15,4),(26,20)],cedar,3)
        for x in (8,16,24):jar(x,20)
        rect(3,21,26,6,bark)
        rect(3,22,26,2,honey)
    elif name=="notes":
        poly([(3,8),(12,6),(16,9),(23,6),(28,7),(28,25),(17,28),(4,25)],honey)
        rect(15,10,2,17,cedar)
        for y in (12,16,20):rect(6,y,7,2,bark)
        oval(19,12,7,8,deep)
        oval(19,17,5,6,leaf)
    elif name=="net":
        line([(5,28),(18,14)],cedar,3)
        poly([(12,13),(26,7),(27,22),(20,23)],fern)
        oval(10,4,18,13,honey)
        oval(12,6,14,9,deep)
    elif name=="desk":
        for x in (5,24):rect(x,18,3,10,bark)
        rect(3,14,26,6,cedar)
        jar(8,11)
        rect(15,13,11,4,beam)
        line([(20,14),(26,6)],bark)
    else:
        for x in (8,15):rect(x,22,5,6,bark)
        rect(8,13,12,11,fern)
        oval(8,6,12,10,cedar)
        rect(16,10,2,3,night)
        oval(6,3,15,6,leaf)
        rect(4,7,19,3,honey)
        line([(14,16),(18,20),(23,18)],leaf,3)
        jar(25,16)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["fenlit."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["swamp","firefly","camp",name],
        theme=["nature","fantasy"], file=f"portable/fenlit/{name}.png",
        preview=f"portable/fenlit/{name}.png", version="0.1.0", style="pixel-art",
        source="source/fenlit.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"fenlit.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Fenlit   /   Bayou lights     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"fenlit-v0.1.0-contact-sheet.png")

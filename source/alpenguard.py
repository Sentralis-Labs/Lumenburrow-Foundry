"""Draw sixteen alpenguard glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/alpenguard")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["probe","crampon","splint","bivy","receiver","warmer","visor","shovel","pulley","stretcher","whistle","flare","anchor","airbag","rope","mask"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    navy,iron,steel,frost,snow,ember,signal,sun,spruce,mint="#21243e","#405071","#7ba0bb","#b3dedc","#f6fff4","#ab263b","#f94e35","#ffbf38","#216070","#50e6cc"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def dot(x,y,r,c):
        oval(x-r,y-r,2*r+1,2*r+1,c)
    if name=="probe":
        for i in range(4):
            x=5+i*5
            line([(x,25),(x+6,8)],steel,3)
            line([(x,25),(x+2,20)],signal,3)
            line([(x+5,11),(x+6,8)],sun,3)
        line([(21,8),(23,4),(27,4),(26,8)],ember)
    elif name=="crampon":
        for x,y in [(5,11),(21,8),(13,19),(23,15)]:
            poly([(x-1,y+1),(x+4,y),(x+1,y+10)],frost)
        poly([(4,10),(19,5),(28,11),(14,21),(4,18)],steel)
        poly([(8,12),(19,8),(23,11),(14,17),(8,16)],navy)
        line([(11,16),(12,9),(18,11),(18,16)],signal,3)
        rect(11,10,4,4,sun)
    elif name=="splint":
        for x in (7,19):
            rect(x,4,6,24,iron);rect(x,4,4,21,steel)
        for j in range(3):
            y=7+j*7
            rect(5,y,22,5,ember);rect(6,y,19,3,signal);rect(12,y,5,4,sun)
    elif name=="bivy":
        poly([(4,21),(12,6),(19,3),(27,8),(26,16),(15,28),(6,27)],ember)
        poly([(5,21),(14,6),(23,11),(23,17),(14,26),(7,25)],signal)
        oval(13,5,13,10,navy);oval(17,9,7,5,frost)
        line([(20,14),(12,22),(8,21)],sun)
    elif name=="receiver":
        rect(18,3,4,12,navy);rect(6,8,18,20,iron);rect(6,8,15,18,signal)
        rect(8,10,12,9,navy)
        line([(9,15),(12,15),(14,12),(16,16),(19,16)],mint,1)
        dot(12,22,2,sun);rect(16,21,4,3,ember)
        for x in (24,27):
            rect(x,7-(x-24),2,3+x-24,mint)
    elif name=="warmer":
        rect(6,13,20,14,ember);rect(8,14,16,10,signal)
        for x in (9,15,21):
            line([(x,11),(x+2,8),(x,5),(x+1,3)],signal)
            rect(x,16,3,6,sun)
    elif name=="visor":
        rect(3,9,26,10,iron)
        poly([(5,9),(26,9),(26,20),(21,24),(16,19),(10,24),(5,20)],ember)
        poly([(6,10),(25,10),(24,18),(21,20),(16,16),(10,20),(7,18)],spruce)
        line([(8,16),(12,12),(17,12)],mint)
        line([(19,15),(22,12)],frost)
    elif name=="shovel":
        poly([(3,16),(12,12),(20,19),(13,27),(5,26)],iron)
        poly([(4,16),(11,13),(17,18),(11,24),(5,23)],steel)
        line([(11,20),(23,8)],navy,3)
        line([(10,20),(14,16)],frost)
        line([(18,7),(22,3),(28,9),(24,13),(18,7)],signal,3)
    elif name=="pulley":
        oval(9,3,13,23,ember);oval(12,6,7,8,navy)
        dot(15,19,9,iron);dot(15,19,7,steel);dot(15,19,3,navy)
        line([(4,27),(6,17),(9,12),(15,10),(21,12),(24,16),(27,26)],sun,2)
        rect(14,18,3,3,snow)
    elif name=="stretcher":
        for x in (5,24):
            rect(x,3,3,26,steel)
        rect(7,6,17,20,ember);rect(9,7,13,16,signal)
        for j in (11,19):
            rect(6,j,20,3,navy);rect(13,j,5,3,sun)
        rect(11,7,9,3,frost)
    elif name=="whistle":
        rect(3,9,17,8,ember);rect(4,9,14,4,signal)
        rect(9,9,4,3,navy)
        dot(19,16,8,ember);dot(19,15,7,signal);dot(19,15,4,sun)
        rect(26,14,3,5,iron)
        line([(8,19),(5,23)],mint)
        rect(10,22,2,6,mint)
    elif name=="flare":
        line([(8,27),(17,15)],navy,6);line([(7,25),(15,15)],signal,3)
        line([(12,14),(18,19)],iron,3)
        poly([(15,14),(15,5),(19,9),(25,3),(24,9),(28,8),(24,16),(19,17)],signal)
        poly([(17,13),(22,9),(21,12),(25,11),(21,15)],sun)
    elif name=="anchor":
        line([(5,6),(24,25)],iron,5)
        for j in range(4):
            x=10+4*j
            line([(x-2,x+3),(x+3,x-2)],steel,3)
        dot(8,8,5,signal);dot(8,8,2,navy)
        line([(11,6),(20,5),(21,9)],signal,3)
    elif name=="airbag":
        oval(3,4,26,21,ember);oval(4,4,23,18,signal)
        oval(8,8,16,16,navy);rect(10,13,12,15,iron)
        rect(12,21,8,5,spruce);rect(13,15,6,3,sun)
        line([(6,12),(9,8),(13,7)],snow)
    elif name=="rope":
        for j in range(4):
            oval(4+j*4,4+j%2,11,23,spruce);oval(6+j*4,7+j%2,7,17,mint)
        rect(4,13,22,6,navy);rect(7,14,17,3,signal)
        line([(21,19),(22,24),(27,27)],spruce,3)
    elif name=="mask":
        poly([(5,9),(12,4),(20,4),(27,9),(24,21),(16,27),(8,21)],iron)
        poly([(8,10),(16,6),(24,10),(21,20),(16,23),(11,20)],steel)
        for x in (7,24):
            dot(x,17,4,navy);dot(x,17,3,spruce);rect(x-1,15,2,5,mint)
        dot(16,21,5,ember);dot(16,21,3,signal);rect(14,20,5,2,sun)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["alpenguard."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["rescue","equipment","travel",name],
        theme=["winter","mountain"], file=f"portable/alpenguard/{name}.png",
        preview=f"portable/alpenguard/{name}.png", version="0.1.0", style="pixel-art",
        source="source/alpenguard.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"alpenguard.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Alpenguard   /   Alpine rescue     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"alpenguard-v0.1.0-contact-sheet.png")

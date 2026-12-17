"""Draw sixteen orehaul glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/orehaul")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["wagon","rails","junction","signal","buffer","bucket","hopper","screen","conveyor","hoist","crusher","scuttle","scale","lift","lamp","pick"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    navy,steel,rim,rust,oak,ore,gem="#28243e","#556283","#b7d3d6","#8c4142","#da7642","#80577b","#47cfa9"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w)
    def wheel(x,y,r):
        oval(x-r,y-r,r*2+1,r*2+1,navy)
        oval(x-r+2,y-r+2,r*2-3,r*2-3,steel)
        rect(x-1,y-1,3,3,gold)
    def lump(x,y,c):
        poly([(x-4,y),(x-1,y-5),(x+3,y-4),(x+5,y+2),(x-2,y+3)],navy)
        poly([(x-2,y),(x,y-4),(x+2,y-3),(x+3,y+1),(x,y+2)],c)
        rect(x,y-3,2,2,light)
    if name=="wagon":
        for x in (9,22):
            wheel(x,24,4)
        for x,y in [(9,12),(16,8),(22,11)]:
            lump(x,y,ore)
        poly([(3,11),(28,11),(25,22),(6,22)],navy)
        poly([(5,13),(26,13),(23,20),(8,20)],steel)
        rect(4,11,24,2,rim);rect(14,15,4,4,gold)
    elif name=="rails":
        for y in (5,11,17,23):
            rect(4,y,24,4,rust);rect(5,y,22,1,oak)
        for x in (8,21):
            rect(x,3,4,26,navy);rect(x,3,2,25,rim)
    elif name=="junction":
        for y in range(6,27,6):
            rect(4,y,22,3,rust)
        for x in (6,14):
            line([(x,26),(x,16),(x+12,4)],navy,5)
            rect(x,4,2,23,rim)
            line([(x,16),(x+12,4)],gold)
    elif name=="signal":
        rect(13,5,5,22,steel);rect(8,25,16,4,navy)
        rect(7,3,17,21,navy)
        for y,c in [(5,red),(15,gem)]:
            oval(11,y,9,8,c);rect(13,y+1,3,2,light)
    elif name=="buffer":
        for x in (5,22):
            rect(x,7,5,19,steel);rect(x-2,25,9,3,navy)
        rect(3,6,26,12,navy);rect(4,7,24,9,gold)
        for x in (9,16,23):
            line([(x,7),(x-4,15)],rust,3)
    elif name=="bucket":
        draw.arc((7,3,25,23),180,360,fill=rim,width=3)
        poly([(4,12),(28,12),(23,27),(9,27)],navy)
        poly([(7,14),(25,14),(21,25),(11,25)],steel)
        rect(5,12,22,3,rim);rect(11,16,3,6,sky)
    elif name=="hopper":
        for x in (6,23):
            rect(x,6,4,22,rust)
        poly([(3,5),(28,5),(19,21),(19,26),(13,26),(13,21)],navy)
        poly([(6,8),(25,8),(18,19),(14,19)],steel)
        rect(4,4,24,4,rim);rect(12,23,8,3,oak)
    elif name=="screen":
        rect(4,5,24,22,rust);rect(6,7,20,18,navy)
        for x in range(8,26,4):
            rect(x,7,1,18,rim)
        for y in range(9,25,4):
            rect(6,y,20,1,steel)
        lump(11,13,gold);lump(21,17,gem)
    elif name=="conveyor":
        for x in (7,22):
            rect(x,13,3,14,rust)
        line([(6,19),(25,11)],navy,8)
        for x,y in ((7,19),(16,15),(25,11)):
            wheel(x,y,4)
        lump(12,10,gem)
    elif name=="hoist":
        rect(13,3,6,9,steel)
        wheel(16,11,8)
        line([(11,9),(11,23),(15,27),(21,24),(21,21)],gold,3)
    elif name=="crusher":
        rect(4,5,24,22,navy)
        for x in (6,19):
            rect(x,6,7,19,steel)
            for y in range(7,24,6):
                rect(x-2,y,11,3,rim)
        lump(15,9,ore)
    elif name=="scuttle":
        for x in (8,15,22):
            lump(x,11-abs(15-x)//2,ore)
        poly([(3,12),(28,12),(25,25),(7,25)],rust)
        for x in (7,13,19):
            rect(x,14,4,9,oak)
        rect(3,11,26,3,steel)
        rect(6,23,20,3,navy)
    elif name=="scale":
        rect(6,12,20,15,rust)
        rect(3,6,26,5,steel);rect(3,5,26,2,rim)
        oval(9,12,14,14,navy);oval(11,14,10,10,light)
        line([(15,20),(19,16)],red)
    elif name=="lift":
        rect(14,2,4,9,steel)
        rect(5,7,22,21,navy)
        rect(7,10,18,15,rust)
        for x in (9,15,21):
            rect(x,10,2,15,rim)
        rect(4,25,24,3,gold)
    elif name=="lamp":
        draw.arc((10,3,22,17),180,360,fill=steel,width=3)
        rect(7,9,18,18,navy);rect(10,12,12,11,gold)
        oval(13,14,6,8,light)
        rect(5,25,22,3,steel);rect(6,9,20,3,rim)
    else:
        line([(5,27),(25,7)],rust,5)
        line([(5,26),(24,7)],oak,2)
        poly([(3,6),(10,3),(19,5),(26,12),(28,23),(20,13),(13,8)],steel)
        line([(4,6),(10,4),(18,6),(24,11)],rim)
        rect(17,7,6,6,gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["orehaul."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["mining","inventory","haulage",name],
        theme=["industrial","mountain"], file=f"portable/orehaul/{name}.png",
        preview=f"portable/orehaul/{name}.png", version="0.1.0", style="pixel-art",
        source="source/orehaul.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"orehaul.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Orehaul   /   Mining logistics     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"orehaul-v0.1.0-contact-sheet.png")

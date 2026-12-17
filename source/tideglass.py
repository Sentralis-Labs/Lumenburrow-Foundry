"""Draw sixteen tideglass glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/tideglass")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["sextant","spyglass","logbook","sounder","cleat","buoy","hawser","pulley","hook","float","trap","net","bale","cask","hoist","tally"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    navy, sea,foam,steel,rope,pitch = "#324774","#17938d","#ccf2db","#758fa7","#d99249","#5c3543"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w,joint="curve")
    def rim(x,y,r,c):
        draw.ellipse((x-r,y-r,x+r,y+r),outline=c,width=3)
    if name=="sextant":
        draw.arc((3,-10,51,28),91,166,fill=gold,width=4)
        line([(5,15),(23,5),(26,25)],rope,3)
        line([(8,10),(23,14),(23,6)],gold)
        line([(22,6),(13,22)],steel,3)
        oval(20,3,7,7,sea);rect(11,20,7,4,navy)
    elif name=="spyglass":
        line([(5,24),(22,10)],rope,6)
        line([(13,17),(23,9)],gold,9)
        line([(4,21),(9,27)],navy,4)
        line([(18,6),(26,15)],pitch,3)
        oval(18,4,11,12,navy);oval(21,5,7,8,sky)
    elif name=="logbook":
        rect(5,6,21,22,pitch);rect(6,21,20,5,foam)
        rect(5,4,22,19,navy);rect(7,4,3,19,steel)
        for y in (9,15):
            line([(12,y),(15,y+2),(19,y),(23,y+2)],sky)
        rect(17,22,4,7,red)
    elif name=="sounder":
        line([(6,3),(6,10),(10,12),(15,9),(15,3),(22,3),(22,12)],rope,3)
        oval(18,10,8,8,steel)
        poly([(19,16),(25,16),(28,27),(16,27)],navy)
        rect(16,24,12,3,steel)
        for j in range(3):rect(5,4+j*3,3,1,light)
    elif name=="cleat":
        rect(6,20,20,6,steel);rect(10,10,12,12,navy)
        poly([(3,7),(10,10),(22,10),(28,7),(28,13),(23,16),(9,16),(3,13)],steel)
        line([(7,12),(22,20),(26,18),(25,13),(7,20)],gold,3)
    elif name=="buoy":
        for j in range(2):
            line([(3,23+j*4),(10,21+j*4),(19,24+j*4),(28,22+j*4)],sea if j else sky)
        poly([(6,22),(12,10),(20,10),(26,22)],red)
        rect(11,15,11,4,foam);rect(14,6,4,6,navy)
        oval(12,3,8,6,gold);rect(14,4,3,2,light)
    elif name=="hawser":
        for j in range(3):
            rim(13+j*2,15+j,9,pitch);rim(13+j*2,14+j,9,rope)
        rect(12,4,7,7,sea);rect(14,4,2,6,sky)
        line([(19,23),(25,27),(28,22)],gold,3)
    elif name=="pulley":
        line([(6,28),(6,14),(11,8),(21,8),(25,14),(25,26)],rope,3)
        oval(9,4,14,22,pitch);oval(10,8,12,13,gold)
        oval(13,12,6,6,steel);rect(14,3,4,6,navy)
    elif name=="hook":
        rim(20,6,3,steel)
        line([(20,8),(20,22),(17,26),(10,26),(6,22),(6,15)],steel,4)
        poly([(4,19),(6,11),(12,19)],foam)
        rect(18,10,6,5,red)
    elif name=="float":
        line([(6,28),(24,4)],navy,3)
        oval(7,8,17,17,foam)
        draw.pieslice((7,8,23,24),208,388,fill=red)
        line([(18,13),(25,4)],red,3)
        rect(13,11,4,2,light)
    elif name=="trap":
        poly([(4,12),(18,5),(28,11),(28,20),(14,27),(4,21)],pitch)
        for j in range(4):
            x=5+j*4
            line([(x,21-j*2),(x,12-j*2),(x+9,17-j*2),(x+9,26-j*2)],rope)
        line([(4,15),(14,21),(27,14)],gold)
        oval(13,8,7,6,navy)
    elif name=="net":
        line([(4,28),(16,16)],rope,4)
        oval(10,4,18,18,sea)
        for j in (12,16,20,24):rect(j,9,2,8,sky)
        for j in (8,12,16):rect(13,j,11,2,sky)
        rim(19,13,9,foam)
    elif name=="bale":
        rect(4,10,24,16,wood);rect(4,7,24,16,rope)
        for j in (8,22):rect(j,6,3,21,navy)
        rect(3,14,26,3,navy);rect(13,11,7,9,light);rect(15,13,3,2,red)
    elif name=="cask":
        oval(6,5,20,23,wood);rect(7,8,18,15,rope)
        for x in (10,15,20):rect(x,9,2,14,wood)
        oval(7,4,18,8,gold);oval(10,6,12,4,wood)
        for y in (12,20):rect(6,y,20,3,steel)
    elif name=="hoist":
        line([(6,4),(6,11),(14,19),(22,11),(22,4)],steel,3)
        line([(14,17),(14,24),(18,28),(23,27),(25,22)],gold,3)
        rect(4,3,21,5,navy);rect(8,4,6,3,sky)
        rect(12,16,5,4,red)
    elif name=="tally":
        poly([(6,9),(13,3),(21,3),(26,8),(26,28),(6,28)],rope)
        oval(13,5,6,5,pitch);rect(8,12,16,13,light)
        for x in range(10,23,4):rect(x,15,2,7,navy)
        line([(9,21),(22,15)],red)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["tideglass."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["nautical","harbor","inventory",name],
        theme=["coastal","trade"], file=f"portable/tideglass/{name}.png",
        preview=f"portable/tideglass/{name}.png", version="0.1.0", style="pixel-art",
        source="source/tideglass.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"tideglass.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Tideglass   /   Harbor goods     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"tideglass-v0.1.0-contact-sheet.png")

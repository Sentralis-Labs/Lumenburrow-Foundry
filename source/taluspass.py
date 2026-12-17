"""Draw sixteen taluspass sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/taluspass")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["outcrop","cairn","ledge","anchor","rail","scree","icefall","pennant","coil","ladder","shelter","fir","snowbank","piton","steps","arrow"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,base,rock,face,ice,glint,bark,pine,metal,cloth,rope="#282339","#47425c","#696782","#94849c","#a3ccda","#f3ffff","#754233","#406959","#5d8493","#d3463f","#fba957"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def boulder(x,y,r):
        poly([(x-r,y),(x-r+2,y-r),(x+2,y-r-2),(x+r,y-r+1),(x+r,y)],base)
        poly([(x-r+1,y-2),(x-r+3,y-r),(x+2,y-r-1),(x-1,y-3)],rock)
        line([(x-r+3,y-r),(x+2,y-r-2),(x+r-1,y-r+1)],face)
    def stake(x,h):
        rect(x-2,h,5,28-h,bark);rect(x-2,h,2,26-h,rope)
        rect(x-3,h,7,4,metal)
    if name=="outcrop":
        poly([(3,27),(8,10),(15,5),(19,14),(25,15),(28,27)],base)
        poly([(6,25),(10,10),(15,6),(13,17)],rock)
        poly([(12,27),(20,15),(25,16),(19,24)],face)
        line([(8,11),(15,6),(18,12)],ice)
    elif name=="cairn":
        boulder(15,27,11);boulder(17,16,7);boulder(15,8,4)
        rect(13,12,7,3,cloth)
    elif name=="ledge":
        rect(8,14,17,14,base)
        for x in (10,18):
            rect(x,17,3,8,rock)
        rect(4,11,24,8,ink);rect(5,12,22,4,rock)
        line([(4,12),(9,9),(23,9),(27,12)],glint,3)
    elif name=="anchor":
        boulder(16,27,11)
        oval(9,6,14,15,metal);oval(12,9,8,8,ink)
        line([(4,13),(10,11),(16,16),(25,10)],rope,3)
    elif name=="rail":
        stake(6,8);stake(25,8)
        line([(5,12),(14,16),(24,12)],rope,3)
        line([(6,19),(16,22),(25,19)],rope)
    elif name=="scree":
        for x,y,r in ((12,22,8),(21,24,7),(7,27,4),(16,27,5),(25,27,3)):
            boulder(x,y,r)
    elif name=="icefall":
        for x,y in ((5,10),(10,6),(15,3),(20,7)):
            poly([(x,27),(x+1,y+5),(x+5,y),(x+7,27)],metal)
            line([(x+1,25),(x+3,y+4),(x+5,y)],ice)
            rect(x+4,y,2,5,glint)
    elif name=="pennant":
        stake(12,4);poly([(13,4),(28,9),(13,15)],cloth)
        rect(15,8,5,2,glint);boulder(13,27,6)
    elif name=="coil":
        stake(16,5)
        for r in (10,7,4):
            draw.ellipse((16-r,17-r,16+r,17+r),outline=rope,width=2)
        rect(14,7,4,7,cloth)
    elif name=="ladder":
        for j in range(6):
            rect(9,5+j*4,14,2,bark)
            rect(10,5+j*4,11,1,rope)
        for x in (8,21):
            rect(x,3,3,25,metal)
            rect(x,3,1,25,ice)
    elif name=="shelter":
        rect(7,14,18,14,bark);rect(13,18,7,10,ink)
        poly([(3,18),(16,4),(28,18)],base)
        line([(4,16),(16,4),(27,16)],glint,3)
        rect(14,12,4,4,rope)
    elif name=="fir":
        rect(14,12,4,16,bark)
        for y,w in ((25,11),(18,9),(11,6)):
            poly([(16,y-9),(16-w,y),(16+w,y)],pine)
            poly([(16,y-9),(18-w,y-3),(14+w,y-3)],ice)
    elif name=="snowbank":
        oval(3,15,18,13,ice);oval(10,11,14,16,glint)
        oval(18,19,11,9,ice);rect(8,23,17,5,ice)
    elif name=="piton":
        boulder(16,27,10)
        line([(14,21),(21,7)],metal,5)
        oval(16,3,11,11,cloth);oval(19,6,5,5,base)
        line([(21,7),(26,17),(27,27)],rope)
    elif name=="steps":
        for j in range(4):
            rect(4+3*j,23-j*5,24-3*j,5,base)
            rect(4+3*j,23-j*5,24-3*j,2,face)
    else:
        stake(16,6)
        rect(6,8,17,8,bark);poly([(22,6),(29,12),(22,18)],bark)
        rect(8,11,14,2,glint);boulder(13,27,4)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["taluspass."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["mountain","terrain","trail",name],
        theme=["alpine","winter"], file=f"portable/taluspass/{name}.png",
        preview=f"portable/taluspass/{name}.png", version="0.1.0", style="pixel-art",
        source="source/taluspass.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"taluspass.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Taluspass   /   Mountain trails     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"taluspass-v0.1.0-contact-sheet.png")

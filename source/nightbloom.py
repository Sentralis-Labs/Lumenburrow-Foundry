"""Draw sixteen nightbloom glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/nightbloom")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["firecap","glowpins","morel","fanveil","suncup","bells","stardew","spire","fern","sedge","lotus","briar","poppy","moonpod","milkweed","embernut"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    moss, lime, deep, violet, pink, cap = "#529d61","#c7e669","#155453","#905bbe","#ff94ca","#fa6752"
    def line(pts,c,w=2):
        draw.line(pts,c,width=w,joint="curve")
    def hill():
        oval(5,23,23,6,deep)
        oval(7,22,17,5,moss)
        rect(9,23,5,2,lime)
    def leaf(x,y,a,b,c):
        dx=(a-x)//2;dy=(b-y)//2
        poly([(x,y),(x+dx-dy//2,y+dy+dx//2),(a,b),(x+dx+dy//2,y+dy-dx//2)],c)
        line([(x,y),(x+dx,y+dy)],deep,1)
    def star(x,y,c,r=4):
        for a,b in ((-1,0),(0,1),(1,0),(0,-1)):
            oval(x+a*(r-2)-2,y+b*(r-2)-2,5,5,c)
        rect(x-1,y-1,3,3,gold)
        rect(x-1,y-1,2,1,light)
    hill()
    if name=="firecap":
        poly([(11,26),(15,12),(19,12),(21,26)],light)
        oval(5,11,23,6,wood)
        oval(4,4,24,11,red);oval(6,4,17,8,cap)
        for x,y in ((9,9),(15,5),(19,10),(24,9)):rect(x,y,3,2,light)
        line([(12,18),(17,20),(21,18)],gold)
    elif name=="glowpins":
        for x,y in ((8,14),(21,8),(15,5),(25,17)):
            line([(16,25),(x,y+8),(x,y)],teal)
            oval(x-3,y-2,7,9,sky);rect(x-1,y,2,3,light)
    elif name=="morel":
        for x,y in ((12,4),(22,12)):
            rect(x-2,y+9,5,26-y-9,light)
            oval(x-5,y,11,14,gold)
            for j in range(3):
                rect(x-3+j%2,y+3+j*3,2,2,wood);rect(x+1+j%2,y+3+j*3,2,2,wood)
    elif name=="fanveil":
        for x,y,r in ((15,7,11),(12,14,9),(22,18,7)):
            poly([(15,26),(x-r,y+3),(x+r,y+3)],violet)
            oval(x-r,y-2,2*r+1,8,pink)
            for a in (-1,0,1):
                line([(x+a*(r-3),y+2),(15+(x-15)//2,y+8)],violet,1)
    elif name=="suncup":
        line([(16,25),(16,9)],moss,3)
        leaf(16,23,3,14,lime);leaf(16,24,28,15,moss)
        oval(8,6,17,11,cap)
        for x in (8,14,20):
            poly([(x,11),(x+2,3),(x+5,11)],gold)
        rect(14,8,5,5,light)
    elif name=="bells":
        line([(11,26),(10,10),(14,6),(21,6),(23,9)],lime)
        line([(12,9),(17,10),(17,15)],moss)
        line([(10,9),(8,11)],moss)
        for x,y in ((23,9),(17,14),(8,11)):
            poly([(x-2,y),(x+1,y),(x+4,y+7),(x-5,y+7)],violet)
            rect(x-4,y+6,8,2,pink);rect(x-1,y+8,2,2,wood)
        leaf(13,26,28,20,moss)
    elif name=="stardew":
        for x,y in ((8,15),(22,12),(15,7),(19,20)):
            line([(14,25),(x,y)],teal)
            star(x,y,sky)
    elif name=="spire":
        line([(16,25),(16,4)],moss,3)
        for j in range(4):
            for k in (-1,1):
                oval(14+k*(1+j),3+4*j,5,5,pink if j<2 else violet)
                leaf(16,26,k*(12-j*2)+16,21-j*2,moss if j%2 else lime)
    elif name=="fern":
        for x,y in ((5,13),(17,4),(26,11)):
            line([(15,26),(x,y)],lime)
            for j in range(1,5):
                a=x+(15-x)*j//6;b=y+(26-y)*j//6
                for k in (-1,1):
                    line([(a,b),(a+k*(2+j//2),b-3)],moss if k==1 else lime)
    elif name=="sedge":
        for j in range(7):
            x=4+j*4
            poly([(13,25),(x,16-((j*5)%11)),(18,26)],lime if j%2 else moss)
        for x,y in ((10,11),(20,7)):
            line([(16,25),(x,y)],deep)
            oval(x-2,y-4,5,8,gold)
    elif name=="lotus":
        oval(3,20,26,8,teal);oval(6,18,20,7,lime)
        for j in range(-2,3):
            leaf(16,22,16+j*6,6+abs(j)*4,pink if j%2 else light)
        oval(12,16,9,5,gold)
    elif name=="briar":
        for x,y in ((8,15),(16,11),(23,16)):
            oval(x-5,y-5,11,13,deep);oval(x-5,y-5,9,10,moss)
            for k in range(3):
                oval(x-4+3*k,y+k%2*3,4,5,red)
                rect(x-3+3*k,y+1+k%2*3,2,1,pink)
            poly([(x,y-2),(x-3,y-8),(x+2,y-4)],lime)
    elif name=="poppy":
        for x,y in ((8,14),(16,7),(24,16)):
            line([(15,25),(x,y)],moss)
            oval(x-4,y,9,9,wood)
            rect(x-4,y-1,9,3,gold)
            rect(x-2,y+3,2,4,cap)
            rect(x-1,y-3,3,3,wood)
    elif name=="moonpod":
        line([(11,26),(7,17),(9,9),(15,5),(21,6),(22,10)],lime,3)
        poly([(22,8),(28,14),(23,24),(16,15)],teal)
        poly([(22,9),(25,15),(23,21),(19,15)],sky)
        rect(21,13,2,4,light)
        leaf(10,24,4,13,moss)
    elif name=="milkweed":
        line([(14,26),(12,11)],lime)
        for j in range(3):
            leaf(14,25-j*3,25-j,21-j*3,moss)
        oval(5,5,14,14,sky)
        for x,y in ((11,4),(6,9),(14,10),(8,14),(20,7),(25,4)):
            rect(x,y,3,3,violet if x>17 else light)
        rect(11,11,3,3,gold)
    elif name=="embernut":
        for x,y in ((10,10),(21,14)):
            leaf(x,y+9,x+(-7 if x==10 else 7),y+1,moss)
            oval(x-5,y,11,14,cap)
            rect(x-2,y+5,3,6,gold)
            oval(x-6,y-1,13,6,wood)
            line([(x,y),(x+2,y-4),(x+5,y-5)],wood)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["nightbloom."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["botany","flora","forest",name],
        theme=["fantasy","nature"], file=f"portable/nightbloom/{name}.png",
        preview=f"portable/nightbloom/{name}.png", version="0.1.0", style="pixel-art",
        source="source/nightbloom.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"nightbloom.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Nightbloom   /   Understory     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"nightbloom-v0.1.0-contact-sheet.png")

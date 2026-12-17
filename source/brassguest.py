"""Draw sixteen brassguest sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/brassguest")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["desk","mail","bell","trolley","sign","screen","bed","rack","service","bar","phone","nook","keycard","tag","robe","concierge"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    coal,navy,deep,sea,sage,brass,amber,sun,silk,plum,berry,rose,bark,woodedge,tan="#18212b","#243844","#195052","#2b7370","#74a098","#997044","#c99857","#f4d48a","#f6ebd3","#542739","#8a3c4c","#be6c61","#613f3c","#875044","#b08870"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def motif(x,y):
        for j in [-4,0,4]:line([(x,y),(x+j,y-6+abs(j)//2)],amber,1)
        rect(x-1,y-1,3,2,sun)
    if name=="desk":
        rect(3,14,26,14,sea)
        rect(3,12,26,3,silk)
        rect(11,9,10,19,deep)
        rect(10,8,12,3,silk)
        rect(3,25,26,2,amber)
        for x in (7,16,25):motif(x,22)
    elif name=="mail":
        rect(4,6,24,22,woodedge)
        for i in range(12):
            x,y=5+6*(i%4),8+7*(i//4)
            rect(x,y,5,5,coal)
            if i in [1,3,6,8]:rect(x,y+2,4,3,silk)
            rect(x+1,y+5,3,1,amber)
        rect(7,4,18,3,amber)
    elif name=="bell":
        rect(4,23,24,5,navy)
        rect(15,8,2,6,brass)
        rect(12,6,8,3,sun)
        oval(6,11,20,15,amber)
        rect(5,19,22,5,brass)
        oval(10,13,6,4,silk)
    elif name=="trolley":
        for x in (7,21):oval(x,23,5,5,brass)
        line([(7,22),(7,10),(12,5),(20,5),(25,10),(25,22)],amber,3)
        rect(6,10,20,2,sun)
        rect(4,20,24,4,berry)
        oval(14,3,5,5,brass)
    elif name=="sign":
        rect(6,7,20,17,amber)
        rect(8,9,16,13,deep)
        for y in (10,14,18):
            rect(10,y,8,2,silk)
            poly([(20,y-1),(23,y),(20,y+2)],sun)
        rect(10,24,12,4,brass)
    elif name=="screen":
        for x,y in [(7,12),(16,8),(25,12)]:
            oval(x-4,y-5,9,10,sea)
            rect(x-4,y,9,28-y,deep)
            rect(x,y+4,1,21-y,brass)
            motif(x,y+3)
    elif name=="bed":
        for i in range(7):
            y=4+abs(i-3)
            rect(6+i*3,y,3,17-y,deep if i%2 else sea)
            rect(6+i*3,y,3,2,amber)
        for x in (7,17):rect(x,12,9,5,silk)
        rect(4,17,24,11,sage)
        rect(4,22,24,4,berry)
        rect(4,23,24,1,sun)
    elif name=="rack":
        for s in [-1,1]:
            line([(16+s*9,27),(16-s*8,13)],brass,3)
        rect(4,11,24,5,woodedge)
        for x in (6,12,18,24):rect(x,9,3,8,berry)
    elif name=="service":
        for x in (5,24):
            oval(x,24,4,4,brass)
            rect(x,10,3,14,amber)
        for y in (13,21):rect(4,y,24,4,woodedge)
        rect(15,4,3,4,brass)
        oval(9,6,15,10,sage)
        rect(7,13,18,2,silk)
    elif name=="bar":
        rect(5,12,22,16,bark)
        for x in [7,17]:rect(x,15,8,11,sea)
        rect(13,19,6,2,sun)
        rect(4,11,24,3,silk)
        for x in (8,14,20):
            rect(x,6,4,5,sea)
            rect(x,8,4,2,amber)
            rect(x+1,3,2,4,sage)
    elif name=="phone":
        poly([(5,26),(9,13),(23,13),(27,26)],deep)
        oval(10,15,12,10,amber)
        oval(13,17,6,6,deep)
        line([(6,13),(9,8),(22,8),(26,13)],sage,5)
        for x in [4,22]:rect(x,11,6,4,sea)
    elif name=="nook":
        for x in (5,23):rect(x,15,4,13,woodedge)
        rect(4,9,24,9,sea)
        rect(3,16,26,4,woodedge)
        rect(7,13,9,4,silk)
        rect(21,8,2,9,amber)
        poly([(17,10),(20,4),(24,4),(26,10)],sun)
    elif name=="keycard":
        rect(4,11,24,16,deep)
        rect(4,13,24,3,brass)
        motif(16,25)
    elif name=="tag":
        line([(16,12),(12,6),(17,3),(21,6),(16,12)],amber)
        poly([(7,17),(16,9),(25,17),(16,28)],berry)
        motif(16,22)
    elif name=="robe":
        poly([(4,10),(12,5),(20,5),(27,10),(27,20),(22,18),(23,28),(9,28),(10,18),(4,20)],sage)
        line([(12,6),(18,16),(21,6)],silk,2)
        rect(9,17,14,3,sea)
    else:
        for x in (10,17):rect(x,21,5,7,navy)
        rect(8,12,15,11,berry)
        oval(10,4,12,11,tan)
        rect(10,3,12,5,berry)
        rect(9,6,15,2,amber)
        rect(18,9,2,2,coal)
        for y in (16,20):
            for x in (12,17):rect(x,y,2,2,sun)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["brassguest."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["hotel","artdeco","hospitality",name],
        theme=["modern","urban"], file=f"portable/brassguest/{name}.png",
        preview=f"portable/brassguest/{name}.png", version="0.1.0", style="pixel-art",
        source="source/brassguest.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"brassguest.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Brassguest   /   Boulevard hotel     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"brassguest-v0.1.0-contact-sheet.png")

"""Draw sixteen starvault glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/starvault")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["ignite","frost","surge","tide","ward","veil","barrier","mirror","mend","bloom","cleanse","renew","dash","blink","flight","anchor"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    violet, lilac, coral, mint = "#8053aa","#daa3ff","#ff784a","#6af39a"
    clear = (0,0,0,0)
    def ray(points,c,w=2):
        draw.line(points,fill=c,width=w,joint="curve")
    def star(x,y,r,c):
        poly([(x,y-r),(x+1,y-1),(x+r,y),(x+1,y+1),(x,y+r),(x-1,y+1),(x-r,y),(x-1,y-1)],c)

    if name=="ignite":
        poly([(7,10),(11,15),(15,4),(22,16),(24,12),(26,21),(21,27),(11,27),(5,20)],red)
        poly([(9,19),(12,21),(16,11),(23,21),(19,27),(13,27)],gold)
        poly([(12,25),(16,18),(19,25),(17,27)],light)
        rect(21,5,2,4,coral)
    elif name=="frost":
        for a,b in [((16,3),(16,28)),((5,9),(27,22)),((5,22),(27,9))]:ray([a,b],sky,3)
        for y,d in [(5,1),(26,-1)]:
            ray([(11,y),(16,y+d*5),(21,y)],teal)
        for x,d in [(6,1),(26,-1)]:
            ray([(x+5*d,7),(x+5*d,13),(x,15)],teal)
            ray([(x+5*d,24),(x+5*d,18),(x,16)],teal)
        star(16,16,5,light)
    elif name=="surge":
        poly([(14,3),(26,3),(17,13),(26,12),(8,29),(13,18),(6,19)],gold)
        ray([(19,5),(12,15),(18,15),(12,23)],light)
        star(6,7,3,coral); star(25,24,3,coral)
    elif name=="tide":
        poly([(3,25),(8,19),(13,8),(19,5),(25,8),(28,15),(22,12),(19,16),(23,22),(28,20),(26,26),(15,28)],teal)
        ray([(4,24),(9,18),(14,9),(20,6),(25,9),(26,12),(22,10),(18,13)],sky,3)
        ray([(11,22),(16,19),(21,24),(24,24)],sky)
        rect(8,8,3,3,light); rect(4,14,2,2,sky)
    elif name=="ward":
        poly([(5,8),(16,3),(27,8),(25,19),(21,25),(16,29),(10,24),(6,18)],gold)
        poly([(8,10),(16,6),(24,10),(22,19),(16,25),(10,19)],teal)
        poly([(16,6),(24,10),(22,19),(16,25)],sky)
        star(16,14,6,light)
    elif name=="veil":
        oval(4,7,24,18,violet); oval(7,9,18,14,lilac)
        oval(10,11,12,10,ink); oval(14,13,5,5,sky)
        ray([(5,26),(26,5)],shadow,5); ray([(5,26),(26,5)],light,2)
    elif name=="barrier":
        oval(4,4,24,24,teal); oval(7,7,18,18,clear)
        poly([(16,7),(23,16),(16,25),(9,16)],sky)
        poly([(16,11),(20,16),(16,21),(12,16)],teal)
        star(7,8,5,light); star(25,23,4,gold)
    elif name=="mirror":
        for x in (4,18):
            poly([(x,8),(x+9,4),(x+9,24),(x,28)],violet)
            poly([(x+2,10),(x+7,7),(x+7,22),(x+2,25)],lilac)
        ray([(5,19),(11,13),(21,13),(24,10)],sky)
        star(23,11,5,light)
    elif name=="mend":
        poly([(5,8),(11,6),(16,10),(21,6),(27,8),(28,16),(16,28),(4,16)],red)
        rect(13,11,6,12,light); rect(10,14,12,6,light)
        star(5,5,3,gold)
    elif name=="bloom":
        ray([(16,27),(15,13)],teal,3)
        poly([(15,23),(4,17),(8,25),(15,27),(24,25),(28,17)],mint)
        for x,y in [(12,3),(7,7),(17,7),(9,12),(15,12)]:oval(x,y,8,8,lilac)
        oval(12,8,8,8,gold); rect(14,9,3,3,light)
    elif name=="cleanse":
        poly([(16,3),(26,18),(25,23),(20,28),(12,28),(6,22),(7,17)],teal)
        oval(9,14,14,12,sky)
        star(15,18,6,light); star(25,8,4,gold); star(6,9,3,lilac)
    elif name=="renew":
        ray([(24,14),(20,8),(12,7),(6,13),(6,20),(12,26),(20,25),(25,20)],teal,4)
        poly([(16,13),(27,5),(27,16)],mint)
        ray([(10,19),(14,19),(16,14),(18,21),(20,18),(23,18)],light)
    elif name=="dash":
        for x,c in [(3,violet),(10,lilac),(17,sky)]:
            poly([(x,6),(x+5,6),(x+12,16),(x+5,26),(x,26),(x+7,16)],c)
    elif name=="blink":
        oval(9,3,16,26,violet); oval(12,6,10,20,ink)
        for y in (10,16,22):ray([(3,y),(11,y)],lilac)
        star(20,16,9,sky); star(20,16,5,light)
    elif name=="flight":
        poly([(5,8),(11,12),(25,4),(28,6),(21,14),(26,13),(20,20),(23,20),(13,27),(6,24)],teal)
        for j in range(3):ray([(8,14+j*5),(25-j*2,6+j*7)],sky,3)
        star(9,18,5,light)
    elif name=="anchor":
        oval(11,3,11,11,gold); oval(14,6,5,5,clear)
        rect(15,12,3,15,gold); rect(9,14,15,3,gold)
        ray([(5,20),(10,25),(16,28),(22,25),(27,20)],coral,3)
        for x in (6,26):poly([(x,16),(x+3,22),(x-3,22)],gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["starvault."+name] = dict(
        name=name.title(), description=f"Pixel-art {name} spell",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["magic","ability","spell",name],
        theme=["fantasy","magic"], file=f"portable/starvault/{name}.png",
        preview=f"portable/starvault/{name}.png", version="0.1.0", style="pixel-art",
        source="source/starvault.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"starvault.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Starvault   /   Spellbook     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"starvault-v0.1.0-contact-sheet.png")

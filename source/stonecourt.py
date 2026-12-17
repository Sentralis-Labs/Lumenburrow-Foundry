"""Draw sixteen stonecourt glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/stonecourt")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["flagstone","parquet","quarry","grating","keyline","wave","corner","junction","sun","moon","lotus","compass","weave","mirror","lattice","seal"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    grout, marfil, cream, onyx, moss, bronze, jade = "#473b4b","#d8b883","#fbe4b7","#303348","#396464","#b07146","#68a896"
    rect(0,0,32,32,grout)
    rect(1,1,30,30,marfil)
    rect(1,1,29,29,cream)
    rect(2,2,28,28,marfil)
    def edge(x,r,c):
        draw.rectangle((x,x,31-x,31-x),outline=c,width=r)
    def jewel(x,y,r,c):
        poly([(x-r,y),(x,y-r),(x+r,y),(x,y+r)],c)
    def line(p,c,w=2):
        draw.line(p,c,width=w,joint="curve")
    if name=="flagstone":
        for j in range(3):
            line([(5,6+j*8),(9+j,6+j*8),(11+j,5+j*8)],cream,1)
        line([(29,21),(25,21),(22,24),(19,24)],bronze,1)
    elif name=="parquet":
        for j in range(3):
            for k in range(3):
                x,y=3+j*9,3+k*9
                rect(x,y,8,8,cream if (j+k)%2 else bronze)
                for a in (2,5):
                    if (j+k)%2:rect(x+a,y,1,8,marfil)
                    else:rect(x,y+a,8,1,marfil)
    elif name=="quarry":
        for x,y,w,h in ((2,2,12,16),(15,2,15,8),(15,11,15,7),(2,19,20,11),(23,19,7,11)):
            rect(x,y,w,h,bronze)
            rect(x+1,y+1,w-2,h-2,cream)
            rect(x+2,y+2,w-3,h-3,marfil)
    elif name=="grating":
        edge(3,3,bronze);rect(6,6,20,20,onyx)
        for j in range(4):
            rect(8+j*5,6,2,20,moss)
            rect(6,8+j*5,20,2,bronze)
        for x in (4,26):
            for y in (4,26):rect(x,y,2,2,cream)
    elif name=="keyline":
        rect(2,8,28,16,onyx)
        for j in (3,16):
            line([(j,21),(j+11,21),(j+11,11),(j+4,11),(j+4,17),(j+7,17)],gold)
    elif name=="wave":
        rect(2,7,28,18,moss)
        for j in range(2):
            y=13+6*j
            line([(2,y),(9,y-4),(16,y),(23,y-4),(29,y)],cream if j else jade)
        rect(2,23,28,2,bronze)
    elif name=="corner":
        poly([(2,9),(22,9),(22,29),(9,29),(9,22),(2,22)],onyx)
        line([(2,15),(15,15),(15,29)],gold,3)
        jewel(16,16,6,jade);jewel(16,16,3,moss)
    elif name=="junction":
        rect(2,10,28,12,onyx);rect(10,2,12,28,onyx)
        rect(2,15,28,2,gold);rect(15,2,2,28,gold)
        oval(9,9,14,14,bronze);jewel(16,16,5,cream)
    elif name=="sun":
        rect(2,2,28,28,onyx)
        jewel(16,16,13,bronze);rect(7,7,18,18,bronze)
        oval(8,8,16,16,gold);oval(11,11,10,10,cream)
    elif name=="moon":
        rect(2,2,28,28,moss);oval(6,5,20,21,cream)
        oval(12,4,17,17,moss);jewel(20,12,4,gold)
        for x,y in [(5,5),(6,25),(23,24)]:rect(x,y,2,2,cream)
    elif name=="lotus":
        edge(3,2,moss)
        for k in (-1,1):
            poly([(16,25),(16+10*k,18),(16+9*k,11),(16+3*k,16)],jade)
        poly([(16,24),(11,15),(16,6),(21,15)],moss)
        jewel(16,14,3,cream)
    elif name=="compass":
        oval(3,3,26,26,bronze);oval(5,5,22,22,cream)
        poly([(16,2),(19,14),(29,16),(18,19),(16,29),(13,18),(2,16),(14,13)],onyx)
        jewel(16,16,4,gold)
    elif name=="weave":
        rect(2,2,28,28,moss)
        for x in (6,19):
            rect(x,3,6,26,jade)
            rect(3,x,26,6,cream)
        for x in (6,19):rect(x,x-1,6,8,jade)
    elif name=="mirror":
        edge(3,2,bronze);jewel(16,16,12,onyx)
        jewel(16,16,9,jade);line([(10,16),(16,10)],cream,2)
        line([(15,21),(22,14)],moss,2)
    elif name=="lattice":
        rect(2,2,28,28,onyx)
        for x in (8,16,24):
            for y in (8,16,24):
                jewel(x,y,5,bronze);jewel(x,y,3,cream if x==y else jade)
    elif name=="seal":
        edge(2,2,bronze);oval(5,5,22,22,onyx)
        poly([(8,11),(13,14),(16,8),(19,14),(24,11),(21,19),(11,19)],gold)
        rect(11,20,11,2,cream)
    border = [cell.getpixel((j,k)) for j in range(32) for k in (0,31)]
    border.extend(cell.getpixel((k,j)) for j in range(32) for k in (0,31))
    if len(set(border)) != 1 or border[0] != (71,59,75,255):
        raise ValueError("Grout mismatch on "+name)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["stonecourt."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["floor","tile","palace",name],
        theme=["fantasy","architecture"], file=f"portable/stonecourt/{name}.png",
        preview=f"portable/stonecourt/{name}.png", version="0.1.0", style="pixel-art",
        source="source/stonecourt.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="grout and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"stonecourt.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Stonecourt   /   Palace floors     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"stonecourt-v0.1.0-contact-sheet.png")

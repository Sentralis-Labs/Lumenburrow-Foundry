"""Draw sixteen russetrow tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/russetrow")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["crestleft","ridge","crestright","west","field","east","drainleft","gutter","drainright","dormer","chimney","vent","skylight","moss","hatch","vane"]):
    cell = Image.new("RGBA",(32,32))
    draw = ImageDraw.Draw(cell)
    edge,brick,rust,clay,apricot,cream,metal,glint,plant,bark = "#3b263e","#793949","#a4493e","#c15b43","#f19957","#ffd794","#354260","#79c6c0","#809649","#734435"
    oak = '#bb7854'
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1),fill=c)
    def line(pts,c,w=2):
        draw.line(pts,c,width=w)
    rect(0,0,32,32,brick)
    for j in range(4):
        for k in range(-1,5):
            x=8*k+4*(j%2)+2
            y=j*8
            rect(x,y+1,7,6,clay if (k+j)%2 else rust)
            rect(x+1,y+3,2,4,clay)
            rect(x,y+6,6,1,apricot)
    for y in range(32):
        cell.putpixel((31,y),cell.getpixel((0,y)))
    if i in (0,1,2):
        rect(0,0,32,10,edge);rect(0,2,32,6,clay);rect(0,2,32,2,apricot)
        for x in (5,20):
            rect(x,1,3,8,rust);rect(x,2,2,5,apricot)
    if i in (6,7,8):
        rect(0,23,32,9,edge);rect(0,24,32,5,metal);rect(0,24,32,1,glint)
        for x in (6,23):
            rect(x,24,3,6,oak);rect(x,25,2,1,cream)
    if i in (0,3,6,2,5,8):
        x=0 if i in (0,3,6) else 25
        rect(x,0,7,32,edge);rect(x+1,0,5,32,bark);rect(x+2,0,2,32,apricot)
        for y in (6,22):
            rect(x+2,y,3,3,edge);rect(x+2,y,2,1,cream)
    if name=="dormer":
        rect(5,15,22,13,edge);rect(8,14,16,11,glint)
        rect(15,12,2,15,bark);rect(7,19,18,2,bark)
        draw.polygon([(2,16),(16,3),(29,16)],edge)
        draw.polygon([(8,13),(16,6),(24,13)],clay)
        rect(6,25,20,2,cream)
    if name=="chimney":
        rect(10,8,14,20,edge);rect(10,8,11,17,bark)
        for j in range(3):
            rect(11,11+j*5,9,3,oak);rect(14+j%2*3,11+j*5,1,3,bark)
        rect(7,4,19,7,edge);rect(8,4,17,5,apricot);rect(10,5,13,3,edge)
    if name=="vent":
        rect(7,7,18,19,edge);rect(8,7,16,16,metal)
        for y in (9,13,17,21):
            rect(10,y,12,2,oak)
    if name=="skylight":
        rect(6,4,20,24,edge);rect(8,6,16,20,metal)
        for x in (9,17):
            for y in (7,16):
                rect(x,y,6,8,glint);line([(x,y+5),(x+4,y+1)],cream,1)
    if name=="moss":
        for x,y in ((6,10),(12,14),(18,13),(22,18),(8,5),(15,22)):
            draw.ellipse((x-3,y-2,x+4,y+4),fill=plant);rect(x-1,y,3,1,cream)
    if name=="hatch":
        rect(5,6,23,22,edge)
        for x in (6,11,16,21):
            rect(x,7,4,18,oak)
        for y in (9,20):
            rect(5,y,13,3,metal)
        rect(22,13,3,5,cream)
    if name=="vane":
        rect(9,23,14,4,edge);rect(14,5,4,20,metal)
        rect(15,4,2,19,cream);rect(5,12,22,2,apricot)
        draw.polygon([(3,13),(10,8),(10,18)],cream)
        rect(22,10,5,6,cream);rect(13,3,6,4,apricot)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["russetrow."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["roof","tile","building",name],
        theme=["medieval","town"], file=f"portable/russetrow/{name}.png",
        preview=f"portable/russetrow/{name}.png", version="0.1.0", style="pixel-art",
        source="source/russetrow.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="roof and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"russetrow.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Russetrow   /   Town roofs     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"russetrow-v0.1.0-contact-sheet.png")

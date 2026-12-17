"""Draw sixteen surfwalk sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/surfwalk")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["wave","wall","bay","rinse","bench","shade","rack","fin","suit","wax","kiosk","stand","towel","board","surfer","attendant"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    navy,denim,steel,sky,foam,snow,tan,brown,rust,red,sun,sea,teal,mint="#172d44","#355673","#6988a3","#98bfcb","#bce4de","#fff3d9","#ebbb80","#d58a57","#984848","#f05642","#ffae32","#176379","#139d99","#5cdac4"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def board(x,y,c):
        oval(x-4,y,9,23,c)
        rect(x-3,y+10,7,13,c)
        rect(x,y+2,1,20,snow)
        for j in (8,11):rect(x-3,y+j,7,2,navy)
    if name=="wave":
        rect(3,8,26,20,snow)
        for w,c in [(3,teal),(1,sea)]:
            p=[(3,18),(11,14),(20,21),(28,16)]
            poly([(x,y-w) for x,y in p]+[(x,y+w) for x,y in reversed(p)],c)
        rect(3,26,26,2,steel)
    elif name=="wall":
        rect(3,17,26,11,sky)
        for x in (5,15,25):rect(x,10,2,8,denim)
        rect(3,9,26,3,navy)
        rect(3,17,26,3,snow)
        rect(3,23,26,2,teal)
    elif name=="bay":
        poly([(3,27),(6,13),(25,13),(29,27)],brown)
        for y in (16,20,24):rect(6,y,20,2,tan)
        for x,y in [(4,13),(8,5),(23,5),(27,13)]:rect(x,y,2,11,navy)
        line([(4,14),(8,6),(23,6),(27,14)],sea,2)
    elif name=="rinse":
        rect(7,24,18,4,steel)
        rect(16,5,5,20,teal)
        for y in (7,16):
            rect(9,y,10,2,denim)
            rect(7,y+2,6,2,navy)
            for x in (8,11):rect(x,y+4,1,4,sky)
        rect(17,4,3,2,red)
    elif name=="bench":
        for x in (6,23):rect(x,12,3,16,navy)
        for y in (8,13):rect(4,y,24,4,teal)
        rect(3,19,26,5,brown)
    elif name=="shade":
        rect(15,9,2,19,brown)
        oval(3,6,26,13,red)
        rect(3,13,26,6,red)
        poly([(13,6),(18,6),(24,18),(20,18)],snow)
        poly([(13,6),(15,6),(12,18),(7,18)],snow)
    elif name=="rack":
        for x,c in [(7,red),(16,sun),(25,teal)]:board(x,3,c)
        rect(3,24,26,4,denim)
    elif name=="fin":
        poly([(4,23),(10,19),(14,14),(16,6),(22,10),(26,23)],sea)
        poly([(11,22),(18,13),(17,19),(23,22)],mint)
        rect(3,23,26,5,navy)
    elif name=="suit":
        for s in (-1,1):
            line([(16+s*4,8),(16+s*9,14),(16+s*8,19)],teal,4)
            line([(16+s*2,15),(16+s*4,27)],denim,4)
        rect(11,6,11,12,denim)
        rect(11,9,11,3,mint)
        rect(16,6,1,9,snow)
    elif name=="wax":
        for x,y in [(13,19),(13,15),(13,11),(21,22)]:
            oval(x-8,y-3,16,9,brown)
            oval(x-8,y-4,16,7,tan)
            rect(x-4,y,7,1,snow)
    elif name=="kiosk":
        rect(5,11,22,17,sea)
        rect(7,12,18,8,navy)
        rect(4,20,24,3,tan)
        for j in range(6):rect(4+4*j,7,4,6,red if j%2 else snow)
        oval(8,4,16,5,sun)
        for x in (12,15,18):rect(x,5,1,3,sea)
    elif name=="stand":
        rect(7,20,18,2,brown)
        for x in (8,23):
            for s in (-1,1):line([(x-4*s,27),(x+3*s,13)],brown,3)
            rect(x-5,10,11,4,navy)
            for u in (-5,3):rect(x+u,8,3,3,teal)
    elif name=="towel":
        poly([(3,26),(11,8),(27,8),(21,26)],teal)
        for j in range(3):rect(10-2*j,11+5*j,15,2,mint)
        for x in range(4,22,4):rect(x,26,2,3,denim)
    elif name=="board":
        board(15,5,red)
        line([(16,25),(23,28),(27,24),(26,20)],denim)
    elif name=="surfer":
        for x in (7,13):rect(x,21,4,7,brown)
        rect(7,12,10,11,sea)
        oval(7,4,10,10,brown)
        oval(5,3,13,6,tan)
        rect(14,9,2,2,navy)
        board(23,5,sun)
        line([(10,15),(14,19),(22,17)],brown,3)
    else:
        for x in (9,16):rect(x,20,5,8,navy)
        rect(9,12,12,10,red)
        oval(10,4,12,11,brown)
        rect(11,8,12,3,denim)
        rect(8,4,18,4,teal)
        line([(11,16),(15,20),(24,18)],brown,3)
        rect(20,14,8,6,sky)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["surfwalk."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["promenade","surfing","seaside",name],
        theme=["modern","urban"], file=f"portable/surfwalk/{name}.png",
        preview=f"portable/surfwalk/{name}.png", version="0.1.0", style="pixel-art",
        source="source/surfwalk.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"surfwalk.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Surfwalk   /   Surf district     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"surfwalk-v0.1.0-contact-sheet.png")

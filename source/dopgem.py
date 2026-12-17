"""Draw sixteen dopgem glyphs on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/dopgem")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["pocket","spire","matrix","cluster","rose","shards","cabochon","baguette","brilliant","pear","dop","loupe","gauge","grit","lap","case"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    dark,rock,grey,lilac,plum,indigo,violet,rose,ice,mint,green,bronze,amber,sun="#251932","#483351","#786381","#cfa0c6","#6b266a","#4b2e8a","#9759d5","#e395ec","#ffe8ff","#79ffdb","#14837e","#8e492d","#ee9837","#ffde7b"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def dot(x,y,r,c):oval(x-r,y-r,2*r+1,2*r+1,c)
    def spike(x,y,h,r):
        poly([(x-r,y),(x-r,y-h+5),(x,y-h),(x+r,y-h+5),(x+r,y)],indigo)
        poly([(x-r,y-h+5),(x,y-h),(x+1,y-h+5),(x,y-1),(x-r,y)],violet)
        poly([(x-r,y-h+5),(x,y-h),(x+r,y-h+5)],rose)
        rect(x-1,y-h+3,2,2,ice)
    if name=="pocket":
        dot(16,16,12,rock);dot(16,15,10,lilac);dot(16,15,8,dark)
        for x,h in [(11,9),(16,13),(21,8)]:spike(x,22,h,2)
    elif name=="spire":
        spike(15,26,23,6)
        spike(22,25,13,3)
        poly([(7,26),(10,22),(21,24),(26,28)],rock)
    elif name=="matrix":
        poly([(3,20),(9,7),(18,5),(27,14),(24,26),(10,27)],rock)
        poly([(3,20),(9,7),(19,5),(11,18)],grey)
        line([(5,21),(13,14),(19,17),(25,11)],violet,4)
        line([(6,20),(14,13),(19,16),(25,10)],rose,1)
    elif name=="cluster":
        for x,h in [(9,17),(20,20),(25,12),(14,13),(6,10)]:spike(x,24,h,3)
        rect(5,24,21,3,plum)
    elif name=="rose":
        for x,y in [(8,14),(15,9),(22,11),(23,20),(14,23),(9,21)]:
            dot(x,y,5,plum);dot(x,y-1,4,rose)
        dot(16,16,6,violet);dot(14,14,3,ice)
    elif name=="shards":
        for x,y in [(7,22),(20,15),(17,26)]:
            poly([(x-3,y),(x+4,y-11),(x+8,y-6),(x+3,y+1)],indigo)
            poly([(x-3,y),(x+4,y-11),(x+4,y-6)],rose)
    elif name=="cabochon":
        oval(6,3,20,26,plum)
        oval(7,4,18,21,violet)
        oval(9,5,12,13,rose)
        oval(11,7,5,6,ice)
    elif name=="baguette":
        poly([(6,16),(18,4),(28,14),(16,26)],green)
        poly([(6,16),(18,4),(27,13),(16,23)],mint)
        line([(12,17),(19,10)],green,5)
        line([(11,15),(18,8)],ice)
    elif name=="brilliant":
        poly([(3,13),(9,6),(23,6),(28,13),(16,27)],bronze)
        poly([(3,13),(9,6),(23,6),(28,13)],sun)
        poly([(10,13),(15,7),(21,13),(16,27)],amber)
        line([(5,13),(26,13)],ice)
        rect(9,8,4,3,ice)
    elif name=="pear":
        poly([(7,17),(16,3),(25,17)],green)
        oval(7,12,19,16,green)
        poly([(10,18),(16,5),(20,16),(15,25)],mint)
        rect(12,14,3,5,ice)
    elif name=="dop":
        line([(6,26),(21,11)],bronze,6)
        line([(6,24),(20,10)],sun)
        line([(13,8),(23,18)],amber,5)
        poly([(15,6),(23,3),(28,9),(25,16)],violet)
        poly([(15,6),(23,3),(22,10)],rose)
    elif name=="loupe":
        line([(6,26),(17,15)],bronze,7)
        dot(19,12,9,amber);dot(19,12,7,green)
        dot(18,11,5,mint)
        rect(15,8,4,3,ice)
    elif name=="gauge":
        line([(5,27),(24,8)],grey,4)
        line([(14,7),(25,18)],lilac,4)
        line([(6,14),(17,25)],amber,5)
        line([(5,14),(8,11)],sun)
        line([(13,7),(10,10)],ice)
    elif name=="grit":
        rect(10,5,12,6,bronze)
        oval(6,10,20,18,grey)
        rect(8,18,16,7,violet)
        for x,y in [(11,22),(18,20),(16,23),(21,21)]:rect(x,y,2,2,rose)
        rect(9,10,14,3,lilac)
    elif name=="lap":
        oval(3,9,26,16,dark)
        oval(3,6,26,16,grey)
        oval(7,8,18,11,lilac)
        oval(11,11,10,6,rock)
        rect(15,10,3,5,sun)
    else:
        rect(4,5,24,22,bronze)
        rect(6,7,20,18,dark)
        for j,c in enumerate([mint,amber,rose,ice]):
            x=10+j%2*11
            y=11+j//2*10
            dot(x,y,3,c)
            rect(x-1,y-2,2,2,ice)
        rect(15,6,2,20,amber)
        rect(5,15,22,2,amber)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["dopgem."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="icon", subcategory=name, tags=["quartz","gem","crafting",name],
        theme=["fantasy","cave"], file=f"portable/dopgem/{name}.png",
        preview=f"portable/dopgem/{name}.png", version="0.1.0", style="pixel-art",
        source="source/dopgem.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"dopgem.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Dopgem   /   Lapidary     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"dopgem-v0.1.0-contact-sheet.png")

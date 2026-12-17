"""Draw sixteen duskflare sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/duskflare")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
names=["brazier","wisp","spores","rune"]
for index in range(16):
    name=names[index//4]
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ochre,clay,cocoa,milk,navy,fern,leaf,rose,umber,grey,white="#ffb044","#c56332","#74392d","#ffe6ae","#282438","#227160","#89bc52","#ef8175","#59323a","#8294ae","#dfe9dc"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def dot(x,y,r,c):
        oval(x-r,y-r,r*2+1,r*2+1,c)
    def eye(x,y):
        rect(x,y,3,3,navy);rect(x+1,y,1,1,white)
    f=index%4
    sway=[-2,0,2,0][f]
    rise=[0,-2,-1,1][f]
    steel,slate,violet,lilac,mint,aqua,deep,hot,lemon="#62617e","#414062","#9553ba","#e291ed","#b2ffe7","#38d7cf","#336899","#ff6140","#ffed85"
    if name=="brazier":
        rect(6,25,19,3,slate)
        rect(7,24,17,2,steel)
        for x in (6,24):
            rect(x,5,2,22,slate);rect(x-1,6,4,2,ochre)
            line([(x+1,8),(11 if x<10 else 20,19)],steel,1)
        poly([(10,19),(9,11),(13,14),(15+sway,7+rise),(19,13),(22,11-rise),(20,20)],hot)
        poly([(12,20),(13,15+rise),(15,17),(17+sway,10+rise),(19,20)],gold)
        oval(14+sway//2,15+rise,4,6,lemon)
        poly([(8,18),(23,18),(19,23),(12,23)],umber)
        rect(8,18,16,2,ochre);rect(13,21,6,1,clay)
        dot([11,18,21,12][f],5+f,1,lemon)
    elif name=="wisp":
        rect(8,25,16,3,deep);rect(10,24,12,2,aqua)
        for x in (9,21):rect(x,11,2,13,steel)
        oval(10,14+rise,12,10,fern)
        poly([(11,21),(13,14),(15+sway,10),(17,17),(20,14+rise),(19,22)],aqua)
        oval(13+sway//2,16+rise,6,6,mint)
        rect(14+sway//2,18+rise,1,2,deep);rect(17+sway//2,18+rise,1,2,deep)
        line([(13,7),(13,3),(18,3),(18,7)],ochre)
        poly([(7,11),(13,6),(18,6),(24,11)],deep)
        rect(7,11,18,1,mint)
        for i in range(3):
            rect(4+(i%2)*22,21-(f+2*i)%6*3,2,2,aqua)
    elif name=="spores":
        oval(4,22,24,6,slate)
        for i in range(3):
            x=9+i*7
            y=[17,11,16][i]+[0,1,0,-1][(i+f)%4]
            line([(x,24),(x+1,y)],violet,3)
            oval(x-5,y-3,12,6,lilac);rect(x-3,y+1,8,2,lemon)
            rect(x-2,y-2,2,2,white)
            k=(i+f)%4
            rect(x+[-2,2,0,-3][k],max(2,y-5-k),2,2,lemon if k%2 else lilac)
    else:
        rect(7,24,18,4,slate);rect(10,14,12,10,steel)
        rect(8,15,16,3,violet);rect(8,23,16,2,lilac)
        for x in (11,15,19):rect(x,19,2,3,lemon if f==x//4-2 else lilac)
        y=9+rise
        poly([(16,y-5),(21,y),(16,y+6),(11,y)],violet)
        poly([(16,y-3),(18,y),(16,y+4),(14,y)],mint)
        for i in range(2):
            x=[6,9,23,26][(f+2*i)%4]
            dot(x,10+[-3,3,2,-2][(f+2*i)%4],1,lemon)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    if bounds[3]!=28:
        raise ValueError("Fixture baseline")
    if f!=3:
        continue
    offset=32*(index-3)
    strip=atlas.crop((offset,0,offset+128,32))
    if len({strip.crop((32*j,0,32*j+32,32)).tobytes() for j in range(4)})!=4:
        raise ValueError("Repeated light frame")
    strip.save(out / (name+".png"))
    records["duskflare."+name] = dict(
        name=name.title(), description=f"Four-frame flicker for {name}",
        region=[offset,0,128,32], animation=dict(frame_size=[32,32],frames=4,fps=8,loop=True), anchor=[16,28], dimensions_px=[128,32],
        category="sprite", subcategory=name, tags=["light","fixture","flicker",name],
        theme=["fantasy","dungeon"], file=f"portable/duskflare/{name}.png",
        preview=f"portable/duskflare/{name}.png", version="0.1.0", style="pixel-art",
        source="source/duskflare.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"duskflare.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Duskflare   /   Dungeon lights     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i in range(16):
    key='duskflare.'+names[i//4]+' '+str(1+i%4)
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+57,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"duskflare-v0.1.0-contact-sheet.png")

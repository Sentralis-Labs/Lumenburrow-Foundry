"""Draw sixteen pocketlane sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/pocketlane")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["clerk","pins","house","return","lane","console","rack","shoe","baize","cues","triangle","beads","perch","chalk","shade","eight"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,dusk,plum,peach,maple,blue,baize,grass,red,white,steel="#16243c","#334060","#6f334c","#f3bb89","#e19656","#236085","#168571","#47c28b","#e84657","#e7eeeb","#7e92a9"
    def dot(x,y,r,c):oval(x-r,y-r,r*2+1,r*2+1,c)
    def line(p,c,w=2):draw.line(p,c,width=w)
    def pin(x,y):
        oval(x-2,y-14,5,6,white)
        rect(x-1,y-10,3,6,white)
        rect(x-2,y-9,5,2,red)
        oval(x-3,y-7,7,9,white)
        rect(x-2,y-2,2,2,steel)
    def ball(x,y,c):
        dot(x,y,4,c)
        rect(x-2,y-2,2,1,white)
        rect(x+1,y,1,1,ink)
    if name=="clerk":
        for x in (10,18):rect(x,20,4,8,blue)
        rect(8,13,16,10,baize)
        line([(11,13),(16,19),(21,13)],white)
        rect(11,6,10,8,peach)
        rect(17,9,2,2,ink)
        rect(9,4,12,4,plum)
        ball(23,20,red)
    elif name=="pins":
        for x,y in [(7,22),(25,22),(16,26)]:pin(x,y)
        rect(4,27,25,1,steel)
    elif name=="house":
        dot(16,17,10,red)
        for x,y in [(13,12),(19,12),(16,17)]:dot(x,y,1,ink)
        line([(8,16),(10,21),(13,23)],peach,1)
    elif name=="return":
        rect(4,10,10,17,blue)
        rect(4,8,10,5,teal)
        rect(12,21,16,6,dusk)
        for x,c in [(15,red),(24,grass)]:ball(x,18,c)
        rect(10,21,19,2,steel)
    elif name=="lane":
        poly([(4,27),(11,7),(22,7),(28,27)],plum)
        poly([(7,26),(12,8),(21,8),(25,26)],maple)
        rect(8,22,17,2,red)
        for x in (13,16,19):rect(x,16,1,2,ink)
    elif name=="console":
        rect(11,18,10,9,blue)
        rect(7,26,18,2,dusk)
        rect(4,6,24,14,ink)
        for j in range(3):
            for i in range(5):
                rect(6+i*4,8+j*4,3,2,grass if (i+j)%3 else red)
    elif name=="rack":
        for x in [4,25]:rect(x,8,3,20,dusk)
        for i in range(2):
            for j in range(3):
                dot(9+j*7,11+i*10,3,[teal,red,maple][(j+i)%3])
            rect(6,15+i*10,20,2,blue)
    elif name=="shoe":
        poly([(4,11),(12,11),(20,18),(26,18),(28,26),(4,26)],red)
        rect(4,24,24,3,ink)
        for i in range(3):rect(10+i*3,14+i*2,2,4,white)
    elif name=="baize":
        for x in (5,23):rect(x,18,4,10,maple)
        rect(3,9,26,13,maple)
        rect(5,11,22,9,baize)
        for x in (5,16,26):
            for y in (10,19):dot(x,y,1,ink)
        dot(10,15,1,white)
        dot(20,15,2,red)
    elif name=="cues":
        for j in range(5):
            x=10+3*j
            y=4+(j%2)*4
            rect(x,y,2,21-y,peach)
            rect(x,18,2,7,red if j%2 else grass)
        rect(7,13,18,3,maple)
        rect(6,25,20,3,maple)
    elif name=="triangle":
        line([(4,25),(16,6),(28,25),(4,25)],maple,2)
        for j in range(3):
            for i in range(j+1):
                dot(16-j*3+i*6,12+5*j,2,[red,grass,white][(j+i)%3])
    elif name=="beads":
        for x in [4,26]:rect(x,6,3,22,maple)
        for j in range(3):
            rect(6,9+6*j,20,1,steel)
            for i in range(4):rect(7+i*4+j,7+6*j,3,5,red if j%2 else white)
    elif name=="perch":
        rect(14,15,4,13,dusk)
        rect(9,25,14,3,ink)
        rect(10,21,12,2,maple)
        rect(9,7,14,10,blue)
        rect(8,5,16,6,baize)
        oval(6,13,20,7,grass)
    elif name=="chalk":
        rect(7,13,18,15,blue)
        oval(7,8,18,11,teal)
        oval(11,10,10,6,dusk)
        rect(11,21,10,3,grass)
    elif name=="shade":
        rect(14,4,4,8,dusk)
        poly([(4,20),(10,9),(22,9),(28,20)],baize)
        oval(4,17,24,9,maple)
        oval(7,19,18,5,light)
    else:
        dot(16,17,10,ink)
        dot(16,16,7,white)
        for y in [13,18]:
            dot(16,y,3,dusk)
            dot(16,y,1,white)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["pocketlane."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["bowling","billiards","equipment",name],
        theme=["modern","urban"], file=f"portable/pocketlane/{name}.png",
        preview=f"portable/pocketlane/{name}.png", version="0.1.0", style="pixel-art",
        source="source/pocketlane.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"pocketlane.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Pocketlane   /   League night     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"pocketlane-v0.1.0-contact-sheet.png")

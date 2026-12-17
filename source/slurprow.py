"""Draw sixteen slurprow sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/slurprow")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["chef","runner","guest","order","stock","strainer","toppings","eggs","machine","chopsticks","counter","stool","curtain","advert","pitcher","bowls"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    black,coal,grey,steel,white,skin,brown,red,verm,yolk,noodle,broth,green,leaf="#242034","#42314a","#71839a","#adc6c6","#fffaec","#da9166","#914b30","#992f34","#e25433","#f8a333","#ffe094","#c57938","#1a685b","#92bd48"
    def dot(x,y,r,c):oval(x-r,y-r,2*r+1,2*r+1,c)
    def line(p,c,w=2):draw.line(p,c,width=w)
    def bowl(x,y):
        oval(x-6,y,13,8,steel)
        oval(x-6,y-1,13,6,white)
        oval(x-5,y,11,4,broth)
        rect(x-3,y+1,3,2,noodle)
        rect(x+2,y,2,2,leaf)
    if name in ["chef","runner","guest"]:
        for x in [11,18]:rect(x,23,4,5,grey)
        rect(10,13,13,11,[white,red,green][index])
        dot(16,10,6,skin)
        rect(10,6,13,3,brown)
        rect(12,10,2,2,coal);rect(19,10,2,2,coal)
        if name=="chef":
            rect(9,4,14,4,white)
            dot(12,5,3,white);dot(19,5,3,white)
            for j in range(3):rect(14,17+2*j,2,1,red)
            line([(11,16),(7,20)],skin,3)
            rect(5,10,3,11,grey)
            dot(6,10,3,steel)
        elif name=="runner":
            rect(10,4,12,3,red)
            rect(9,6,15,2,verm)
            rect(5,23,23,2,broth)
            bowl(22,15)
            rect(8,21,4,4,skin)
        else:
            rect(10,4,12,4,brown)
            rect(9,6,13,2,black)
            bowl(13,17)
            line([(24,13),(18,18)],yolk)
            rect(22,15,4,4,skin)
    elif name=="order":
        rect(4,16,24,8,black)
        rect(6,17,20,2,red)
        bowl(12,10)
        for x in (20,23):rect(x,10,1,8,broth)
    elif name=="stock":
        rect(6,12,20,14,grey)
        for x in [3,23]:rect(x,13,6,3,black)
        oval(6,8,20,9,steel)
        oval(8,9,16,6,broth)
        rect(19,4,2,10,coal)
        rect(9,19,3,6,white)
    elif name=="strainer":
        poly([(6,13),(23,13),(21,27),(9,27)],grey)
        for x in [10,14,18]:rect(x,14,2,11,steel)
        oval(6,11,18,6,noodle)
        line([(21,14),(25,4)],brown,3)
    elif name=="toppings":
        rect(3,9,26,14,grey)
        for j,c in enumerate([leaf,verm,noodle]):
            rect(4+j*8,10,7,10,c)
            for k in range(3):rect(5+j*8+k,12+3*k,3,1,white)
    elif name=="eggs":
        oval(4,10,24,16,red)
        oval(4,7,24,15,verm)
        for x,y in [(11,12),(20,12),(15,17)]:
            dot(x,y,4,white)
            dot(x,y,2,yolk)
    elif name=="machine":
        rect(7,4,18,24,red)
        rect(9,6,14,12,black)
        for i in range(9):rect(10+i%3*4,7+i//3*3,3,2,[verm,white,leaf][i//3])
        rect(12,20,8,2,black)
        rect(14,21,4,5,white)
    elif name=="chopsticks":
        for j in range(5):line([(16,21),(8+j*4,5+j%3)],brown)
        rect(10,14,13,14,green)
        rect(12,16,9,4,leaf)
    elif name=="counter":
        rect(5,11,22,17,brown)
        rect(3,10,26,5,broth)
        rect(7,17,18,2,red)
        rect(17,7,8,4,steel)
        rect(9,5,4,6,green)
    elif name=="stool":
        rect(14,14,4,11,grey)
        oval(8,23,16,5,grey)
        oval(6,9,20,9,red)
        oval(6,7,20,7,verm)
    elif name=="curtain":
        rect(3,5,26,3,coal)
        for j in range(3):
            x=4+j*8
            rect(x,8,7,16,red)
            dot(x+3,15,3,white)
            rect(x+2,14,3,3,verm)
    elif name=="advert":
        rect(8,4,16,24,brown)
        rect(9,5,14,19,coal)
        bowl(16,9)
        rect(12,19,8,2,white)
        rect(11,25,10,3,black)
    elif name=="pitcher":
        oval(17,13,10,12,steel)
        oval(19,15,6,7,green)
        rect(7,9,13,18,green)
        rect(6,7,15,4,leaf)
        rect(9,13,3,9,steel)
    else:
        for y in [11,15,19]:
            oval(6,y,20,9,grey)
            oval(6,y-1,20,6,white)
        oval(8,19,16,3,steel)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["slurprow."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["noodle","restaurant","service",name],
        theme=["urban","modern"], file=f"portable/slurprow/{name}.png",
        preview=f"portable/slurprow/{name}.png", version="0.1.0", style="pixel-art",
        source="source/slurprow.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"slurprow.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Slurprow   /   Noodle bar     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"slurprow-v0.1.0-contact-sheet.png")

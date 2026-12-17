"""Draw sixteen weircatch sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/weircatch")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["weir","funnel","mender","hamper","smoker","float","catch","reeds","shelter","bailer","beacon","stake","cord","spear","awning","lilies"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    umber,clay,reed,straw,pine,leaf,navy,mint,foam,salmon="#672f32","#ca6535","#e29643","#ffe18a","#2b573e","#83ad46","#24314c","#49ba99","#d5fcdf","#ff906c"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def post(x,y):rect(x,y,3,28-y,umber);rect(x,y,1,27-y,clay);rect(x,y,3,2,straw)
    def fish(x,y,c):
        poly([(x+4,y),(x+8,y-3),(x+8,y+3)],c)
        oval(x-5,y-3,11,7,c);rect(x-3,y-1,2,2,navy);rect(x-2,y+2,6,1,foam)
    if name=="weir":
        for j in range(7):
            x=5+3*j
            post(x,8+abs(3-j)*2)
        for y in [18,24]:
            rect(4,y,23,2,reed)
            for x in [7,16,23]:rect(x,y-1,1,4,straw)
    elif name=="funnel":
        poly([(3,18),(8,11),(25,15),(27,21),(23,27),(8,27)],clay)
        for y in [14,18,22,26]:line([(8,y),(24,17+(y-14)//2)],straw,1)
        for x in [14,20]:rect(x,14,2,12,umber)
        oval(3,11,12,17,reed);oval(5,14,8,11,navy)
        oval(8,17,4,6,clay)
    elif name=="mender":
        for x in [4,24]:post(x,5)
        rect(3,7,25,2,reed)
        for j in range(4):
            line([(6,10+j*3),(16,14+j*3),(24,10+j*3)],mint,1)
        for i in range(7):rect(6+3*i,9,1,12+min(i,6-i),teal)
        rect(16,15,5,4,straw)
    elif name=="hamper":
        poly([(4,12),(27,12),(24,27),(8,27)],umber)
        for y in [15,19,23]:rect(7,y,18,2,reed)
        for x in [10,16,22]:rect(x,13,2,14,clay)
        oval(4,8,24,8,straw);oval(6,10,20,5,umber)
        fish(13,9,mint)
    elif name=="smoker":
        for x in [6,23]:post(x,9)
        rect(4,10,24,2,clay)
        for x in (11,16,21):
            rect(x,10,1,6,reed)
            oval(x-2,14,4,8,salmon)
            rect(x-1,18,1,2,umber)
        rect(8,25,15,3,navy);rect(12,24,7,2,red)
        rect(15,22,2,3,gold)
    elif name=="float":
        post(14,6)
        oval(10,7,11,12,red);rect(10,11,11,3,navy)
        rect(14,4,3,4,straw)
        for x in [5,18]:rect(x,26,9,2,mint)
        rect(9,23,12,2,teal)
    elif name=="catch":
        rect(4,16,24,12,umber);rect(5,18,22,8,clay)
        fish(12,13,teal);fish(18,16,mint)
        for x in [5,24]:rect(x,17,3,11,reed)
        rect(4,21,24,2,straw)
    elif name=="reeds":
        for x in [5,9,13,17,21,25]:
            line([(15,27),(x,9+x%7)],pine)
            oval(x-2,6+x%7,4,8,leaf)
        rect(11,19,10,3,reed);rect(10,25,11,3,pine)
    elif name=="shelter":
        for x in [6,22]:post(x,11)
        poly([(3,14),(8,7),(15,4),(24,7),(28,14)],reed)
        for x in [5,10,15,20,25]:
            line([(16+(x-15)//2,7),(x,14)],straw)
        rect(4,14,24,2,clay)
        rect(8,22,15,3,teal)
    elif name=="bailer":
        line([(9,21),(26,6)],umber,4)
        line([(9,20),(25,5)],reed,1)
        oval(4,15,17,13,reed);oval(5,15,15,9,clay)
        oval(7,18,11,5,teal);rect(9,19,5,2,mint)
    elif name=="beacon":
        post(14,7)
        rect(14,16,2,9,reed)
        rect(8,12,15,4,teal)
        for x in [9,20]:rect(x,7,2,6,reed)
        rect(8,5,15,3,umber);rect(12,8,7,4,gold)
        rect(14,8,3,4,light)
        rect(11,24,9,4,navy)
    elif name=="stake":
        post(13,4)
        poly([(16,6),(28,10),(16,15)],red)
        rect(17,8,3,4,light)
        oval(8,21,14,7,clay);oval(11,22,8,3,straw)
        rect(13,19,3,5,umber)
    elif name=="cord":
        rect(4,25,23,3,umber)
        for i in range(4):
            oval(4+i,19-i*4,23-2*i,8,reed)
            oval(6+i,20-i*4,19-2*i,4,umber)
        line([(14,10),(24,6),(26,19),(24,27)],straw)
    elif name=="spear":
        for x in (7,15,23):
            post(x,10)
            poly([(x-2,11),(x+1,4),(x+4,11)],mint)
        rect(4,18,24,4,clay);rect(5,19,22,1,gold)
        rect(5,25,22,3,navy)
    elif name=="awning":
        for x in [6,23]:post(x,9)
        poly([(3,17),(13,6),(23,7),(28,17)],teal)
        for x in (7,15,23):
            line([(14+(x-15)//2,9),(x,17)],mint,3)
        rect(4,17,24,2,navy)
        for x in (7,13,19,25):rect(x,18,2,3,straw)
    else:
        oval(5,19,23,9,pine)
        oval(8,20,18,5,leaf)
        for x,y in [(8,16),(23,17),(15,11)]:
            line([(15,23),(x,y)],pine)
            oval(x-4,y-6,9,8,salmon)
            rect(x-2,y-6,5,6,red)
            rect(x-1,y-4,3,3,gold)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["weircatch."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["river","fishing","delta",name],
        theme=["rural","ancient"], file=f"portable/weircatch/{name}.png",
        preview=f"portable/weircatch/{name}.png", version="0.1.0", style="pixel-art",
        source="source/weircatch.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"weircatch.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Weircatch   /   Fishing camp     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"weircatch-v0.1.0-contact-sheet.png")

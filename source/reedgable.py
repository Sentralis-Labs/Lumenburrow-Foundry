"""Draw sixteen reedgable sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/reedgable")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["frame","ridge","roof","vent","gable","entry","hurdle","daub","shutter","hazel","pit","fork","plaster","straw","float","builder"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    shadow,oak,bark,woodcut,cane,reed,honey,straw,olive,forest,rock,clay,chalk,red,metal="#392832","#593638","#704032","#975639","#b77a49","#c89c58","#e4bb70","#f9e1a3","#657450","#394d41","#8d7567","#c8af88","#e7d6ad","#a14a3a","#51515d"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def thatch():
        poly([(3,23),(11,7),(21,7),(29,23)],reed)
        for i in range(3):rect(9-2*i,10+5*i,14+4*i,3,honey)
        for s in [-1,1]:line([(16+s*3,8),(16+s*7,24)],bark)
    def weave(y):
        for x in range(5,27,5):rect(x,y-2,3,30-y,oak)
        for j,v in enumerate(range(y,27,4)):
            rect(4,v,24,2,cane)
            for x in range(5+j%2*5,27,10):rect(x,v,3,2,bark)
    if name=="frame":
        for s in (-1,1):
            line([(16+10*s,26),(16+9*s,14),(16,5)],woodcut,4)
            rect(13+s*10,24,6,4,rock)
        rect(6,13,20,3,cane)
        for x in [9,21]:rect(x,13,2,2,straw)
    elif name=="ridge":
        poly([(3,21),(23,8),(28,10),(28,16),(8,28),(3,27)],bark)
        line([(6,23),(26,11)],cane,3)
        for x,y in [(11,20),(21,14)]:line([(x-3,y-3),(x+3,y+3)],reed,3)
    elif name=="roof":
        thatch()
        rect(3,23,26,4,oak)
        rect(9,6,14,3,cane)
    elif name=="vent":
        thatch()
        rect(10,7,12,9,woodcut)
        rect(12,8,8,6,metal)
        poly([(7,8),(16,3),(25,8)],cane)
        rect(3,23,26,3,bark)
    elif name=="gable":
        poly([(3,25),(16,7),(29,25)],cane)
        for j in range(4):rect(6+j*2,22-j*3,20-j*4,2,straw)
        for x in (11,16,21):rect(x,10+abs(16-x),2,15-abs(16-x),bark)
        line([(4,24),(16,6),(28,24)],oak,3)
    elif name=="entry":
        rect(4,7,24,21,chalk)
        rect(9,9,14,19,bark)
        rect(11,11,10,17,shadow)
        rect(3,5,26,4,oak)
    elif name=="hurdle":
        weave(14)
    elif name=="daub":
        weave(8)
        rect(4,18,24,10,clay)
        for x in (4,13,20):rect(x,13+x%4,6,6,clay)
    elif name=="shutter":
        rect(4,6,24,22,chalk)
        rect(7,10,18,13,forest)
        for x in (7,13,19):rect(x,10,3,13,olive)
        for y in (9,21):rect(6,y,20,3,oak)
    elif name=="hazel":
        for j in range(6):
            line([(11+j*2,27),(6+j*4,4+j%3*3)],woodcut if j%2 else oak,3)
        for y in (13,22):rect(8,y,16,3,honey)
    elif name=="pit":
        oval(3,12,26,16,bark)
        oval(3,10,26,14,woodcut)
        oval(5,12,22,10,clay)
        for x in [8,12,16,21]:line([(x,15+x%4),(x+2,17+x%4)],honey)
    elif name=="fork":
        for x in (7,16,25):
            line([(16,15),(x,21),(x,28)],cane,2)
        rect(15,3,3,14,cane)
        rect(13,13,7,4,rock)
    elif name=="plaster":
        poly([(6,14),(26,14),(23,28),(9,28)],rock)
        oval(4,10,24,9,oak)
        oval(6,9,20,8,chalk)
        line([(17,14),(24,4)],bark,3)
        rect(10,21,13,3,honey)
    elif name=="straw":
        for j in range(8):
            line([(6+j*3,5+j%3),(16,17),(7+j*2,27)],cane if j%2 else honey,3)
        rect(10,15,13,4,bark)
    elif name=="float":
        poly([(3,21),(19,12),(28,18),(12,28)],metal)
        line([(10,20),(10,14),(21,9),(21,16)],woodcut,3)
    else:
        for x in (8,15):rect(x,22,5,6,bark)
        rect(8,13,12,11,olive)
        oval(9,5,12,10,cane)
        rect(17,10,2,2,oak)
        oval(6,3,16,7,red)
        line([(11,17),(14,21),(23,18)],forest,3)
        rect(21,12,6,9,metal)
        rect(20,11,8,3,chalk)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["reedgable."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["cottage","building","thatch",name],
        theme=["medieval","rural"], file=f"portable/reedgable/{name}.png",
        preview=f"portable/reedgable/{name}.png", version="0.1.0", style="pixel-art",
        source="source/reedgable.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"reedgable.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Reedgable   /   Hazel hamlet     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"reedgable-v0.1.0-contact-sheet.png")

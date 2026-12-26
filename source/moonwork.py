"""Draw sixteen moonwork sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/moonwork")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
stride=Image.new('RGBA',(256,512))
for index, name in enumerate(["knight","archer","witch","mage","bard","smith","priest","rogue","miner","cook","courier","guard","pirate","monk","druid","jester"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,soil,wood,cream,sun,pink,red,berry,sage,moss,teal,plum="#452130","#6e3741","#b66845","#ffe8b8","#ffb834","#ff9696","#e84455","#941c4b","#95b545","#438660","#2a5856","#894168"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    def animate(f):
        navy,mail,metal,lilac,leaf,skin,rose="#212138","#68748f","#b5cfcc","#aa7ae2","#7dbc52","#f9bd81","#df5075"
        rise=[0,1,0,-1,0,1,0,-1][f]
        kick=[4,3,0,-3,-4,-2,0,3]
        lift=[0,0,0,0,0,2,3,1]
        tall=[0,1,0,0,2,1,0,1,2,1,1,0,1,0,0,1][index]
        y=rise+tall
        tint=[mail,leaf,plum,lilac,rose,wood,cream,navy,sun,"#fff8d9",teal,red,berry,sun,moss,pink][index]
        for j in range(2):
            phase=(f+4*j)%8
            x=15+kick[phase]
            z=27-lift[phase]
            line([(14+j*2,20+rise),(x-1+(1 if lift[phase] else 0),z-3),(x,z)],navy if j==0 else soil,3)
            rect(x-1,z-1,5,2,ink)
        rect(10,13+y,11,9-tall,tint)
        rect(10,19+rise,11,2,ink)
        rect(18,19+rise,2,2,sun)
        rect(10,7+y,12,8,skin if index%3 else "#b46847")
        rect(10,7+y,5,7,soil)
        rect(19,10+y,2,3,navy)
        rect(19,16+y,6,3,skin)
        if name=="knight":
            rect(9,5+y,14,6,mail)
            rect(12,4+y,4,3,red)
            rect(9,11+y,6,4,metal)
            rect(21,11+y,2,4,metal)
            rect(23,9+y,2,12,metal)
            rect(21,18+y,6,2,sun)
        elif name=="archer":
            poly([(5,10+y),(14,4+y),(23,9+y)],moss)
            line([(13,6+y),(8,4+y)],red)
            line([(23,10+y),(27,16+y),(23,24+y)],wood)
            rect(23,12+y,1,11,cream)
        elif name=="witch":
            poly([(8,8+y),(13,3+y),(17,3+y),(22,8+y)],lilac)
            rect(6,8+y,19,2,plum)
            rect(9,11+y,4,8,plum)
            line([(4,22+y),(26,14+y)],wood)
            rect(3,21+y,5,5,sun)
        elif name=="mage":
            poly([(9,9+y),(16,3+y),(22,9+y)],lilac)
            rect(8,8+y,15,2,plum)
            poly([(16,14+y),(23,14+y),(18,19+y)],cream)
            rect(24,10+y,2,15,wood)
            oval(22,5+y,6,6,sky)
        elif name=="bard":
            oval(8,4+y,14,6,rose)
            rect(14,7+y,10,3,berry)
            oval(17,14+y,8,8,wood)
            line([(20,18+y),(27,11+y)],sun)
        elif name=="smith":
            rect(9,6+y,13,3,ink)
            rect(14,13+y,8,4,soil)
            rect(13,16+y,7,5,ink)
            rect(23,11+y,2,12,wood)
            rect(21,8+y,8,5,metal)
        elif name=="priest":
            poly([(10,9+y),(11,5+y),(16,3+y),(21,5+y),(22,9+y)],cream)
            rect(15,5+y,2,5,sun)
            rect(15,15+y,3,9,red)
            rect(21,15+y,5,7,soil)
        elif name=="rogue":
            oval(8,4+y,13,10,navy)
            rect(17,10+y,5,2,skin)
            rect(13,12+y,10,3,navy)
            poly([(8,14+y),(4,22+y),(14,17+y)],berry)
            poly([(21,21+y),(27,14+y),(24,21+y)],metal)
        elif name=="miner":
            oval(9,4+y,13,7,sun)
            rect(8,8+y,16,2,wood)
            rect(20,6+y,4,4,cream)
            line([(6,23),(12,9+y)],soil)
            line([(5,7+y),(16,11+y)],mail,3)
        elif name=="cook":
            for x in (8,13,18):oval(x,3+y,6,6,tint)
            rect(10,7+y,12,3,tint)
            rect(9,15+y,13,2,red)
            rect(22,16+y,6,3,mail)
            oval(23,13+y,4,3,sun)
        elif name=="courier":
            rect(9,6+y,12,4,teal)
            rect(16,8+y,9,2,sky)
            rect(5,13+y,7,10,wood)
            rect(4,13+y,9,4,sun)
            rect(21,15+y,6,5,cream)
        elif name=="guard":
            rect(9,6+y,13,4,navy)
            rect(9,9+y,14,2,sun)
            rect(12,3+y,5,4,red)
            rect(24,7+y,2,20,wood)
            poly([(22,8+y),(25,3+y),(28,8+y)],metal)
        elif name=="pirate":
            poly([(7,6+y),(13,8+y),(16,3+y),(20,7+y),(25,5+y),(22,10+y),(9,10+y)],navy)
            rect(15,6+y,3,3,cream)
            rect(9,12+y,4,6,red)
            rect(18,10+y,4,3,ink)
            rect(19,10+y,2,1,metal)
            oval(22,15+y,5,6,sun)
        elif name=="monk":
            oval(10,5+y,12,6,wood)
            rect(9,9+y,14,2,red)
            line([(12,15+y),(20,21+y)],red,3)
            rect(24,5+y,2,22,soil)
        elif name=="druid":
            for x in (10,17):
                line([(x,9+y),(x-3,4+y),(x-5,4+y)],wood)
                rect(x-1,3+y,2,5,wood)
            rect(8,8+y,13,3,leaf)
            oval(21,12+y,6,7,leaf)
            rect(23,18+y,2,8,wood)
        else:
            for x in (6,14,22):
                poly([(10,9+y),(x,4+y),(21,9+y)],berry if x!=14 else rose)
                oval(x-1,3+y,3,3,sun)
            rect(9,14+y,13,3,cream)
            rect(21,18+y,4,4,rose)
        arm=14-kick[f]
        line([(13,15+y),(arm,19+rise)],tint,3)
        rect(arm-1,19+rise,3,3,skin)
        if name=="knight":
            oval(arm-4,14+rise,9,10,navy)
            oval(arm-3,15+rise,7,8,red)
            rect(arm,17+rise,2,4,cream)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["moonwork."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["fantasy","guild","walk",name],
        theme=["fantasy","guild"], file=f"portable/moonwork/{name}.png",
        preview=f"portable/moonwork/{name}.png", version="0.1.0", style="pixel-art",
        source="source/moonwork.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




    unique=set()
    for frame in range(8):
        cell=Image.new("RGBA",(32,32))
        draw=ImageDraw.Draw(cell)
        animate(frame)
        bounds=cell.getbbox()
        assert bounds and min(bounds[:2])>=1 and max(bounds[2:])<=31,(name,frame,bounds)
        if frame==0: assert cell.tobytes()==Image.open(out/(name+".png")).tobytes()
        unique.add(cell.tobytes())
        stride.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["moonwork."+name]["animations"]={"stride":dict(file="portable/moonwork/stride.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
stride.save(out/"stride.png")
atlas.save(out/"atlas.png")
(out/"moonwork.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Fantasy Guild Walk Cycles   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"moonwork-v0.1.0-contact-sheet.png")

"""Draw sixteen shiftstep sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/shiftstep")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
walk=Image.new('RGBA',(256,512))
for index, name in enumerate(["medic","firefighter","diver","pilot","nurse","ranger","marshal","doctor","porter","rescue","dispatcher","mechanic","climber","surgeon","driver","guide"]):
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
        dark,grey,ice,blue,aqua,amber,white,orange="#192645","#8690a7","#99eaee","#2864a3","#169a9a","#ffc858","#efeddb","#fa652f"
        skin=["#bf6a43","#ffc990","#904632","#dc8250"][(index+1)%4]
        uniform=[aqua,orange,blue,dark,ice,moss,amber,white,blue,orange,plum,grey,red,aqua,blue,sage][index]
        y=(0,1,0,-1,0,1,0,-1)[f]
        lunge=(5,3,0,-3,-5,-2,1,4)
        for j in (1,0):
            p=(f+4*j)%8
            x=15+lunge[p]
            z=28-(0,0,0,0,0,3,4,2)[p]
            line([(14+j*2,20+y),(x+2,23+y-(28-z)//2),(x,z-1)],blue if j else dark,3)
            rect(x-1,z-1,5,2,dark)
        rect(10,13+y,11,9,uniform)
        rect(10,19+y,11,2,dark)
        rect(10,7+y,12,8,skin)
        rect(10,7+y,5,7,soil)
        rect(19,10+y,2,3,dark)
        rect(18,16+y,7,3,skin)
        if name=="medic":
            rect(8,5+y,15,5,aqua)
            rect(9,8+y,16,2,white)
            rect(20,18+y,9,6,orange)
            rect(23,18+y,2,6,white)
        elif name=="firefighter":
            oval(8,3+y,15,9,amber)
            rect(7,8+y,19,3,orange)
            rect(5,11+y,5,12,grey)
            rect(11,16+y,10,2,amber)
        elif name=="diver":
            oval(8,4+y,14,13,dark)
            rect(14,8+y,10,5,ice)
            rect(5,10+y,5,13,amber)
            line([(7,11+y),(11,17+y),(24,17+y),(21,14+y)],aqua)
        elif name=="pilot":
            oval(8,4+y,15,10,white)
            rect(16,9+y,8,4,blue)
            rect(9,9+y,6,6,grey)
            line([(13,14+y),(18,15+y),(23,15+y)],dark)
        elif name=="nurse":
            oval(5,7+y,8,7,soil)
            rect(10,5+y,12,5,white)
            rect(21,14+y,7,10,blue)
            rect(22,14+y,5,5,ice)
        elif name=="ranger":
            rect(10,4+y,11,5,wood)
            rect(6,8+y,20,2,soil)
            rect(6,12+y,6,11,moss)
            rect(23,9+y,2,17,wood)
        elif name=="marshal":
            rect(10,6+y,15,4,blue)
            rect(11,16+y,10,2,orange)
            rect(24,7+y,2,16,grey)
            oval(21,5+y,8,8,red)
            rect(22,8+y,6,2,white)
        elif name=="doctor":
            rect(9,6+y,13,4,dark)
            rect(17,10+y,6,3,blue)
            line([(13,13+y),(16,18+y),(19,14+y)],aqua)
            rect(22,17+y,5,7,wood)
        elif name=="porter":
            rect(9,5+y,12,5,amber)
            rect(21,13+y,8,11,wood)
            rect(23,13+y,2,11,cream)
        elif name=="rescue":
            rect(8,5+y,14,5,red)
            rect(4,13+y,8,10,amber)
            draw.ellipse((18,13+y,28,23+y),outline=white,width=3)
            rect(22,14+y,3,9,orange)
        elif name=="dispatcher":
            draw.arc((8,3+y,24,17+y),180,360,fill=grey,width=3)
            rect(9,9+y,6,6,dark)
            rect(21,15+y,6,7,dark)
            rect(24,9+y,2,7,grey)
        elif name=="mechanic":
            rect(9,5+y,16,5,orange)
            rect(14,9+y,10,3,ice)
            line([(21,20+y),(26,12+y)],grey,3)
            rect(23,10+y,6,5,grey)
            rect(25,9+y,2,4,dark)
        elif name=="climber":
            oval(8,3+y,15,7,red)
            draw.ellipse((3,10+y,14,24+y),outline=amber,width=3)
            line([(5,21+y),(4,26+y)],amber)
            rect(22,7+y,2,17,grey)
            rect(19,6+y,9,3,grey)
        elif name=="surgeon":
            oval(8,4+y,15,7,aqua)
            rect(15,12+y,8,4,ice)
            rect(19,17+y,10,3,grey)
            rect(23,13+y,3,4,white)
        elif name=="driver":
            rect(9,5+y,12,5,dark)
            rect(16,8+y,9,2,grey)
            rect(10,16+y,11,2,amber)
            rect(23,15+y,4,6,amber)
            rect(24,21+y,2,4,grey)
        else:
            oval(10,4+y,12,6,soil)
            rect(7,7+y,17,3,orange)
            rect(23,8+y,2,16,wood)
            poly([(24,7+y),(29,11+y),(24,14+y)],red)
        arm=14-lunge[f]
        line([(13,15+y),(arm,19+y)],uniform,3)
        rect(arm-1,19+y,3,3,skin)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["shiftstep."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["city","emergency","crew",name],
        theme=["city","emergency"], file=f"portable/shiftstep/{name}.png",
        preview=f"portable/shiftstep/{name}.png", version="0.1.0", style="pixel-art",
        source="source/shiftstep.py", license="CC0-1.0", dependencies=[],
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
        walk.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["shiftstep."+name]["animations"]={"walk":dict(file="portable/shiftstep/walk.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
walk.save(out/"walk.png")
atlas.save(out/"atlas.png")
(out/"shiftstep.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Emergency Crew Walk Cycles   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"shiftstep-v0.1.0-contact-sheet.png")

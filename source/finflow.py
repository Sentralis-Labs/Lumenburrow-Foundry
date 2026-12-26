"""Draw sixteen finflow sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/finflow")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
swim=Image.new('RGBA',(256,512))
for index, name in enumerate(["clown","tang","banner","wrasse","parrot","puffer","ray","shark","squid","eel","whale","turtle","jelly","crab","seahorse","dolphin"]):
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
        from math import sin,pi
        navy,steel,sea,foam,lime,citrus,orchid,blush="#232245","#607aa2","#16a6b6","#b4f5ee","#8ed957","#ff8736","#9152cc","#ff7798"
        beat=[0,2,3,2,0,-2,-3,-2][f]
        sweep=[3,2,0,-2,-3,-2,0,2][f]
        b=[0,1,1,1,0,-1,-1,-1][f]
        y=15+b
        def eye(x,h):
            rect(x,h,3,3,navy)
            rect(x+1,h,1,1,cream)
        if index<6:
            color=[citrus,sea,sun,blush,lime,'#eb8844'][index]
            h=[12,16,17,9,14,18][index]
            mid=16+beat
            poly([(11,y),(3+sweep//2,mid-5),(5+sweep//2,mid),(3+sweep//2,mid+5)],sun if index==1 else color)
            line([(6,mid),(13,y)],color,4)
            oval(9,y-h//2,18,h,color)
            if name=="clown":
                for x in (12,19):
                    rect(x,y-5,4,10,navy)
                    rect(x+1,y-5,2,10,cream)
            elif name=="tang":
                oval(10,y-6,12,10,navy)
                oval(14,y-4,9,7,sea)
                poly([(12,y),(5,y+beat-3),(5,y+beat+3)],sun)
            elif name=="banner":
                poly([(12,y),(10,3),(18,y-6)],navy)
                rect(14,y-7,4,16,navy)
                rect(18,y-7,3,16,cream)
            elif name=="wrasse":
                line([(11,y),(19,y-2),(25,y)],berry,2)
                for x in (13,16,19):rect(x,y+1,2,2,cream)
            elif name=="parrot":
                oval(16,y-6,10,11,sea)
                rect(25,y,4,3,citrus)
                for x in (11,14):rect(x,y-3,2,5,teal)
            else:
                for x in (13,18,23):poly([(x-2,y-6),(x,y-11),(x+2,y-6)],sun)
                oval(13,y+1,11,6,cream)
                rect(25,y+1,4,2,red)
            poly([(17,y),(12+sweep,y+3+beat),(17,y+3)],wood if index==0 else teal)
            eye(22,y-3)
        elif name=="ray":
            line([(3,7+beat),(8,13),(14,y)],navy)
            poly([(8,y),(12,4+beat),(20,y-3),(27,y),(20,y+4),(12,26+sweep),(12,y+4)],steel)
            oval(12,y-5,14,10,sea)
            eye(20,y-3)
            for k in range(3):rect(13,11+4*k+b,2,2,foam)
        elif name=="shark":
            poly([(14,y),(5,6+beat),(7,y),(4,24+beat)],steel)
            poly([(12,y),(13,4+b),(20,y-3)],navy)
            oval(9,y-5,19,12,steel)
            poly([(12,y+3),(28,y+1),(24,y+7),(16,y+7)],foam)
            poly([(16,y),(12+sweep,y+10),(20,y+2)],navy)
            eye(21,y-2)
        elif name=="squid":
            for j in range(4):
                h=11+j*3
                line([(14,h+b),(9,h+beat),(4,h+sweep)],orchid,2)
            poly([(10,y-5),(22,y-7),(29,y),(22,y+7),(10,y+5)],blush)
            eye(15,y-3)
        elif name=="eel":
            pts=[(x,round(16+5*sin(x*.31-f*pi/4))) for x in range(4,26)]
            line(pts,teal,5)
            line([(x,t-2) for x,t in pts],lime)
            oval(19,pts[-1][1]-4,10,9,teal)
            eye(24,pts[-1][1]-2)
        elif name=="whale":
            line([(6,14+beat),(12,y+1)],navy,4)
            poly([(3,10+beat),(8,14+beat),(4,19+beat)],navy)
            oval(8,y-7,21,15,steel)
            oval(14,y+1,14,6,foam)
            eye(23,y-2)
            rect(16,5+b,2,5,sea)
            rect(14+sweep,4+b,5,2,sea)
        elif name=="turtle":
            for j in (-1,1):
                line([(18,y),(15+j*sweep,y+j*9)],lime,4)
                line([(11,y),(6+j*beat,y+j*7)],moss,3)
            oval(6,y-6,17,13,teal)
            oval(9,y-4,11,9,moss)
            rect(12,y-2,5,5,lime)
            oval(21,y-3,8,7,lime)
            eye(24,y-2)
        elif name=="jelly":
            for j in range(4):
                x=9+j*4
                line([(x,14+b),(x+sweep,20),(x+beat,26)],blush,2)
            oval(6-b,5+b,20+2*b,13+b,orchid)
            rect(6-b,13+b,20+2*b,4,blush)
            eye(11,10+b)
            eye(18,10+b)
        elif name=="crab":
            for s in (-1,1):
                for j in range(3):
                    line([(16+s*4,y+j),(16+s*(8+j)+b,22+j+s*beat)],red,2)
                oval(12+s*9,7+s*sweep,7,8,citrus)
                line([(16+s*4,17),(16+s*9,11+s*sweep)],red)
            oval(8,y-3,16,11,red)
            eye(11,y-3)
            eye(18,y-3)
        elif name=="seahorse":
            line([(18,9+b),(12,17+b),(18,24),(13+beat,27),(9+sweep,23)],citrus,4)
            oval(11,5+b,11,10,sun)
            rect(19,11+b,8,3,sun)
            eye(17,8+b)
            poly([(14,15),(6+b,11+beat),(8,21)],red)
        else:
            line([(4,13+beat),(11,17+b)],steel,4)
            poly([(3,8+beat),(8,15+beat),(3,19+beat)],steel)
            oval(8,y-5,17,11,sea)
            rect(22,y,7,3,sea)
            poly([(12,y-4),(13,y-10),(19,y-4)],sea)
            poly([(15,y+2),(12+sweep,y+9),(20,y+3)],steel)
            eye(19,y-2)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["finflow."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["reef","aquatic","swim",name],
        theme=["reef","aquatic"], file=f"portable/finflow/{name}.png",
        preview=f"portable/finflow/{name}.png", version="0.1.0", style="pixel-art",
        source="source/finflow.py", license="CC0-1.0", dependencies=[],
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
        swim.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["finflow."+name]["animations"]={"swim":dict(file="portable/finflow/swim.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
swim.save(out/"swim.png")
atlas.save(out/"atlas.png")
(out/"finflow.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Reef Swimming Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"finflow-v0.1.0-contact-sheet.png")

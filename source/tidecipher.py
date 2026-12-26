"""Draw sixteen tidecipher sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/tidecipher")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
decipher=Image.new('RGBA',(256,512))
for index, name in enumerate(["unlock","flood","drain","reveal","seal","scroll","inspect","bind","translate","dry","index","restore","align","decode","mirror","weigh"]):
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
        from math import sin,cos,pi
        a=f*pi/4
        x,y=round(2*cos(a)),round(2*sin(a))
        rim,deep,gilt,paper,wave,glow="#92583c","#15243c","#ffc364","#ffeac0","#207882","#78ffe6"
        oval(2,2,28,28,rim)
        oval(4,4,24,24,deep)
        if index==0:
            oval(10,6+y,11,13,gilt);oval(12,8+y,7,9,deep)
            rect(18,12,4,5,deep);rect(8,14,16,10,rim);rect(9,15,14,7,gilt);rect(15,17,2,4,deep)
        elif index in (1,2):
            for k in range(7,25):
                h=19+round(2*sin(a+k*.6))
                rect(k,h,1,24-h,wave);rect(k,h,1,1,glow)
            v=10+y
            s=1 if index==1 else -1
            line([(11,v+3*s),(16,v-2*s),(21,v+3*s)],paper,3)
        elif index==3:
            poly([(5,16),(15,9),(26,16),(15,22)],paper)
            oval(11+x,11,10,10,wave);oval(14+x,14,5,5,deep)
        elif index==4:
            poly([(10,16),(9,26),(15,23),(21,26),(20,16)],gilt)
            oval(8,6,16,16,"#b13b40");oval(11,9,10,10,rim)
            line([(12,14),(15,17),(20,11)],paper)
        elif index==5:
            rect(10,9,12,13,paper)
            for v in (7,21):rect(8,v,16,3,gilt)
            for v in range(12,20,3):rect(12,v,7,1,rim)
        elif index==6:
            line([(15,15),(23,23)],gilt,4)
            oval(6+x,6+y,14,14,gilt);oval(8+x,8+y,10,10,wave);rect(10+x,10+y,3,2,paper)
        elif index in (7,10):
            rect(8,7,15,18,rim);rect(11,8,11,15,paper)
            for v in range(10,23,4):
                if index==7:rect(6,v,7,2,gilt)
                else:rect(13,v,7,1,rim);rect(20,v,5,3,wave)
        elif index==8:
            line([(6,19),(11,9),(15,19)],gilt);rect(8,15,6,2,gilt)
            line([(17,12),(23,12),(18,21),(24,21)],glow)
        elif index==9:
            oval(10,10,12,12,gilt)
            for k in range(8):
                u=a+k*pi/4
                rect(15+round(9*cos(u)),15+round(9*sin(u)),2,2,paper)
        elif index==11:
            poly([(15,6),(23,16),(16,25),(8,16)],wave)
            rect(14,10,4,12,paper);rect(10,14,12,4,paper)
        elif index==12:
            for k in (-1,1):line([(16+k*10,12),(16+k*5,16),(16+k*10,20)],gilt)
            rect(15+x,7,2,18,glow)
        elif index==13:
            for k in range(3):
                rect(8+6*k,9,4,14,rim)
                rect(8+6*k,11+(f+3*k)%9,4,3,paper)
        elif index==14:
            rect(14,15,4,11,rim);oval(8,5,16,16,gilt);oval(10,7,12,12,wave)
            line([(12+x,15),(17+x,10)],paper)
        else:
            rect(15,8,2,15,gilt);rect(10,22,12,2,rim)
            line([(7,11+y),(24,11-y)],paper)
            for u,v in [(9,11+y),(22,11-y)]:
                line([(u-3,v+5),(u,v),(u+3,v+5),(u-3,v+5)],gilt,1)
        oval(14+round(13*cos(a)),14+round(13*sin(a)),3,3,glow)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["tidecipher."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["archive","puzzle","tide",name],
        theme=["archive","puzzle"], file=f"portable/tidecipher/{name}.png",
        preview=f"portable/tidecipher/{name}.png", version="0.1.0", style="pixel-art",
        source="source/tidecipher.py", license="CC0-1.0", dependencies=[],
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
        decipher.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["tidecipher."+name]["animations"]={"decipher":dict(file="portable/tidecipher/decipher.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
decipher.save(out/"decipher.png")
atlas.save(out/"atlas.png")
(out/"tidecipher.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Drowned Archive Puzzle Icons   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"tidecipher-v0.1.0-contact-sheet.png")

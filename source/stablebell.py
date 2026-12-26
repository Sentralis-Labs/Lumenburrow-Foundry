"""Draw sixteen stablebell sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/stablebell")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
courtyard=Image.new('RGBA',(256,512))
for index, name in enumerate(["bell","wheel","parcel","horseshoe","flag","lantern","bucket","brush","lock","mallet","saddle","door","hayloft","pump","steam","ledger"]):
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
        x,y=round(3*cos(a)),round(3*sin(a))
        oak,bark,gilt,coal,fire,milk,sky,leaf="#ac5c34","#623038","#ffbb48","#606084","#ef5137","#fff1c6","#67ccc9","#147364"
        def timber():
            rect(5,4,22,24,bark)
            for j in range(4):rect(6+5*j,6,4,20,oak)
        def flare(u,v):
            rect(u-2,v,5,1,gilt);rect(u,v-2,1,5,milk)
        if index==0:
            rect(13,4,6,6,bark)
            oval(9+x,7,14,15,gilt)
            rect(14+2*x,20+y,4,5,coal)
            poly([(8+x,14),(23+x,14),(25+x,21),(6+x,21)],gilt)
            rect(12+x,10,3,5,milk)
        elif index==1:
            oval(3,3,26,26,bark);oval(5,5,22,22,oak);oval(7,7,18,18,coal)
            for j in range(5):
                b=a+j*2*pi/5
                line([(16,16),(16+round(10*cos(b)),16+round(10*sin(b)))],gilt)
            oval(12,12,8,8,bark)
        elif index==2:
            h=10+y
            rect(6+x,h,20,13,oak);rect(14+x,h,4,13,milk)
            rect(6+x,h+4,20,3,fire)
            rect(5,26,22,3,bark)
        elif index==3:
            draw.arc((5,3,26,27),-32,212,fill=coal,width=6)
            for s in (-1,1):
                rect(14+s*9,7,5,4,coal)
                for j in range(3):rect(15+s*(9-j),12+j*4,2,2,gilt)
            flare(16+3*x,16+3*y)
        elif index==4:
            rect(5,4,3,24,bark)
            for k in range(19):
                v=8+round(2*sin(a+k*.37))
                rect(8+k,v,1,12,leaf)
                if k<16:rect(8+k,v+abs(7-k)//2+2,1,3,gilt)
        elif index==5:
            rect(9,8,14,17,coal);rect(11,10,10,13,fire)
            poly([(12,21),(16+x,12+y),(20,21)],milk)
            for h in (6,24):rect(7,h,18,3,gilt)
        elif index==6:
            line([(7+x,16+y),(16,4),(25+x,16+y)],coal)
            poly([(7+x,14+y),(25+x,14+y),(22+x,25+y),(10+x,25+y)],oak)
            for h in (15,21):rect(9+x,h+y,14,2,bark)
        elif index==7:
            rect(4,19,24,7,oak)
            for j in range(6):line([(10+2*j+x*2,14),(10+2*j+x*2,20+y)],gilt)
            rect(8+x*2,10,16,6,leaf)
            rect(11+x*2,7,9,4,bark)
        elif index==8:
            timber()
            oval(11,11,10,10,gilt)
            line([(16,16),(16+3*x,16+3*y)],coal,3)
            rect(14+3*x,14+3*y,4,4,milk)
        elif index==9:
            rect(4,24,24,4,coal)
            line([(6,20),(20+x,14+2*y)],oak,4)
            rect(15+x,10+2*y,11,8,coal)
            flare(19-x,20+y)
        elif index==10:
            oval(5,6,22,12,bark);rect(6,13,20,5,fire)
            rect(14,11,4,8,oak)
            line([(16,16),(12+x,24+y),(20+x,24+y),(16,16)],gilt)
        elif index==11:
            timber()
            w=4+x
            rect(16-w,6,w*2,21,coal);rect(12-w,15+y,3,3,gilt)
        elif index==12:
            timber()
            rect(8,8,16,16,coal)
            rect(9,18,14,6,gilt)
            for j in range(5):
                k=(j*3+f)%8
                line([(10+2*j,18-k),(12+2*j,20-k)],milk)
        elif index==13:
            rect(7,8,6,19,leaf);rect(12,12,11,4,coal)
            line([(10,8),(24,8+2*y)],bark,3)
            rect(20,16+f,3,4,sky);rect(16,26,12,2,sky)
        elif index==14:
            oval(16,15,12,10,bark);oval(18,17,7,5,milk)
            rect(5,12,16,15,fire);rect(5,14,16,3,gilt)
            for j in range(3):
                line([(8+j*5+round(2*sin(a+j+k*.6)),11-k) for k in range(8)],sky)
        else:
            rect(4,6,24,20,bark);rect(5,7,22,17,milk)
            for j in range(3):rect(7,10+4*j,7,1,oak)
            poly([(16,7),(16+3*x,7+y),(16+3*x,22+y),(16,24)],gilt)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["stablebell."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["stable","courtyard","coach",name],
        theme=["stable","courtyard"], file=f"portable/stablebell/{name}.png",
        preview=f"portable/stablebell/{name}.png", version="0.1.0", style="pixel-art",
        source="source/stablebell.py", license="CC0-1.0", dependencies=[],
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
        courtyard.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["stablebell."+name]["animations"]={"courtyard":dict(file="portable/stablebell/courtyard.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
courtyard.save(out/"courtyard.png")
atlas.save(out/"atlas.png")
(out/"stablebell.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Coaching Inn Yard Animations   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"stablebell-v0.1.0-contact-sheet.png")

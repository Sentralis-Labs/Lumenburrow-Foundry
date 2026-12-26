"""Draw sixteen retortfire sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/retortfire")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
reaction=Image.new('RGBA',(256,512))
for index, name in enumerate(["boil","fumes","condense","dissolve","stir","scales","spark","distill","crystal","vortex","burner","frost","pressure","filter","bubble","orbit"]):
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
        iron,gold,mint,sea,hot,violet,ice="#39273f","#ffa74a","#76ffc9","#199793","#f43858","#974cbf","#edfaff"
        def vessel():
            oval(5,11,22,18,iron);oval(7,13,18,14,sea)
            rect(12,6,8,9,sea);rect(10,5,12,3,gold)
            rect(9,17,2,5,mint)
        def flame(z):
            poly([(9,z),(8,z-6),(12+x,z-8),(14+x,z-14-y),(21,z-7),(23,z)],hot)
            poly([(12,z),(16-x,z-8),(20,z)],gold)
        if index==0:
            vessel()
            for j in range(4):
                k=(f+2*j)%8
                oval(11+j*3,23-k*2,3,3,mint if j%2 else ice)
        elif index==1:
            oval(4,16,24,12,iron);rect(3,15,26,3,gold)
            for j in range(3):
                line([(9+j*6+round(3*sin(a+j+k/3)),16-k) for k in range(13)],mint if j==1 else violet,3)
        elif index==2:
            line([(5,23),(5,6),(20,6),(20,10)],iron,4)
            rect(16,9,9,3,gold);oval(18,11+f,5,6,mint)
            oval(12,22,17,6,sea);rect(16,23,5,1,ice)
        elif index==3:
            vessel()
            for j in range(6):
                t=(j+f)%8
                rect(11+j*2,10+2*t,4-t//3,4-t//3,ice if j%2 else violet)
        elif index==4:
            oval(4,11,24,18,iron);oval(5,10,22,11,violet)
            line([(16-x,14-y),(16,15),(21,16)],mint)
            line([(15+2*x,6+y),(16+2*x,15+y)],gold,3)
        elif index==5:
            rect(14,8,4,20,iron);rect(9,25,14,3,gold)
            line([(6,10+y),(26,10-y)],gold,3)
            for s in (-1,1):
                b=16+s*10;h=10-s*y
                line([(b-3,h+7),(b,h),(b+3,h+7)],iron,1)
                oval(b-4,h+6,8,4,gold)
            rect(15+x,4,2,4,hot)
        elif index==6:
            for s in (-1,1):rect(12+9*s,7,7,19,iron);rect(13+9*s,8,5,5,gold)
            line([(7,10),(13,8+y),(16+x,17),(19,10-y),(24,10)],mint,3)
        elif index==7:
            oval(3,14,14,14,sea);rect(8,6,4,11,mint)
            line([(10,6),(24,12),(24,15)],gold,3)
            oval(22,15+f,4,4,mint);rect(19,23,10,5,violet)
        elif index==8:
            for j in range(3):
                h=10+round(5*sin(a+j))
                k=9+7*j
                poly([(k-4,26),(k-4,h+5),(k,h),(k+4,h+5),(k+4,26)],violet)
                line([(k,h),(k,24)],ice)
            rect(4,25,24,3,iron)
        elif index==9:
            oval(3,3,26,26,iron)
            for j in range(3):
                line([(16+round(.6*t*cos(a+j*2+t*.18)),16+round(.6*t*sin(a+j*2+t*.18))) for t in range(20)],[violet,mint,gold][j])
        elif index==10:
            flame(21)
            rect(8,20,16,5,iron);rect(5,25,22,3,gold)
        elif index==11:
            vessel()
            for j in range(6):
                b=a+j*pi/3
                line([(16,19),(16+round(8*cos(b)),19+round(8*sin(b)))],ice)
            oval(15+x,18+y,3,3,mint)
        elif index==12:
            oval(4,4,24,24,gold);oval(6,6,20,20,iron)
            for j in range(7):
                b=pi*(1+j/6)
                rect(15+round(8*cos(b)),15+round(8*sin(b)),2,2,hot if j>4 else ice)
            line([(16,16),(16+x*2,10-y)],hot,3)
        elif index==13:
            poly([(4,6),(27,6),(18,16),(18,19),(14,19),(14,16)],iron)
            rect(8,7,16,4,mint);oval(14,17+f,4,4,sea)
            rect(8,26,16,2,gold)
        elif index==14:
            for j in range(3):
                k=(j*3+f)%8;r=5+k//2
                u=5+j*7;v=20-2*k
                oval(u,v,r,r,sea);oval(u+1,v+1,r-2,r-2,mint);rect(u+2,v+1,2,2,ice)
        else:
            oval(11,11,10,10,violet)
            for j,c in enumerate((gold,mint,hot)):
                b=a+2*j*pi/3
                oval(13+round(10*cos(b)),13+round(10*sin(b)),6,6,c)
    animate(0)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["retortfire."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["alchemy","laboratory","reaction",name],
        theme=["alchemy","laboratory"], file=f"portable/retortfire/{name}.png",
        preview=f"portable/retortfire/{name}.png", version="0.1.0", style="pixel-art",
        source="source/retortfire.py", license="CC0-1.0", dependencies=[],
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
        reaction.paste(cell,(32*frame,32*index))
    assert len(unique)==8,(name,len(unique))
    records["retortfire."+name]["animations"]={"reaction":dict(file="portable/retortfire/reaction.png",region=[0,32*index,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
reaction.save(out/"reaction.png")
atlas.save(out/"atlas.png")
(out/"retortfire.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Alchemist Reaction Effects   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"retortfire-v0.1.0-contact-sheet.png")

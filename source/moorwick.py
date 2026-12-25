"""Draw sixteen moorwick sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/moorwick")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["cutter","carrier","spade","sod","clamp","creel","barrow","shelter","hurdle","ditch","boots","heather","flask","fire","rope","lamp"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink, peat, moss, reed, clay = "#251e31","#774743","#60834c","#d4d866","#c6774a"
    def line(points,c,width=2):
        draw.line(points,c,width=width)
    def sod(x,y):
        rect(x,y,10,6,ink)
        rect(x+1,y+1,8,4,peat)
        rect(x+1,y+1,7,1,clay)
        rect(x+6,y+3,2,1,ink)
    if name in ("cutter","carrier"):
        carry = name=="carrier"
        for x in (10,17):
            rect(x,20,5,8,ink)
            rect(x+1,20,3,5,peat)
            rect(x,26,6,2,clay)
        if carry:
            rect(3,10,10,12,wood)
            for y in range(11,22,3):
                rect(3,y,9,1,gold)
            sod(3,6)
        rect(10,12,12,10,ink)
        rect(11,13,10,7,moss if carry else teal)
        rect(12,13,9,2,reed)
        rect(13,5,9,8,peat)
        rect(16,7,7,5,light)
        rect(20,8,1,2,ink)
        rect(12,4,10,4,red if carry else gold)
        rect(10,7,15,1,clay)
        if not carry:
            rect(25,10,2,15,clay)
            rect(23,23,6,5,sky)
        line([(14,16),(17,19),(20 if carry else 26,16)],gold,3)
        rect(19 if carry else 25,15,3,3,light)
    elif name=="spade":
        line([(7,24),(24,7)],ink,5)
        line([(7,24),(24,7)],clay,3)
        line([(19,4),(26,4),(27,11),(19,4)],gold)
        poly([(3,20),(10,15),(17,22),(10,28),(3,28)],sky)
        poly([(4,27),(16,21),(18,23),(10,28)],teal)
        line([(3,20),(3,28),(11,28)],light)
    elif name=="sod":
        poly([(4,14),(20,7),(28,12),(28,20),(11,26),(4,22)],ink)
        poly([(5,15),(12,18),(12,25),(5,21)],peat)
        poly([(13,18),(27,13),(27,19),(13,24)],wood)
        poly([(4,13),(20,6),(28,11),(12,17)],moss)
        line([(4,13),(12,17),(27,11)],reed)
        rect(23,19,2,5,sky)
        rect(18,21,2,2,teal)
    elif name=="clamp":
        for y in (21,15,9):
            for x in (5,16):
                sod(x,y)
        poly([(3,10),(8,5),(24,5),(28,10)],moss)
        rect(6,7,19,2,reed)
        rect(13,20,5,7,ink)
    elif name=="creel":
        for x in (6,20):
            rect(x,4,6,10,clay)
            rect(x+2,6,2,5,ink)
        rect(4,11,24,16,peat)
        for y in range(12,26,3):
            rect(5,y,22,2,gold)
        for x in (7,14,22):
            rect(x,11,2,15,wood)
        rect(3,10,26,2,light)
    elif name=="barrow":
        oval(3,17,11,11,ink)
        oval(5,19,7,7,gold)
        oval(7,21,3,3,peat)
        rect(19,18,3,9,clay)
        sod(6,8)
        sod(13,6)
        poly([(3,11),(24,11),(20,19),(8,19)],wood)
        line([(4,12),(21,12),(28,10)],gold)
        line([(9,19),(28,15)],clay)
    elif name=="shelter":
        rect(5,13,22,14,peat)
        for y in (15,19,23):
            rect(5,y,22,2,clay)
        rect(11,14,10,13,ink)
        for x in (10,20):
            rect(x,14,2,13,gold)
        poly([(3,13),(8,6),(23,6),(28,13)],moss)
        line([(4,12),(8,6),(23,6)],reed)
        rect(3,13,26,2,wood)
    elif name=="hurdle":
        for x in (5,24):
            rect(x,10,3,17,clay)
        sod(5,11)
        sod(17,11)
        rect(3,17,26,3,gold)
        line([(6,25),(24,20)],wood)
    elif name=="ditch":
        poly([(3,5),(28,5),(28,27),(3,27)],moss)
        poly([(13,5),(19,5),(26,27),(6,27)],peat)
        poly([(13,8),(19,8),(24,27),(8,27)],teal)
        for i in range(3):
            rect(13-i,12+i*6,5+i,1,sky)
            rect(5,8+i*6,3,2,reed)
    elif name=="boots":
        for x,y in [(4,7),(16,11)]:
            rect(x,y,9,15,peat)
            rect(x,y,9,3,gold)
            rect(x,y+11,13,5,wood)
            rect(x,y+15,13,2,ink)
            rect(x+2,y+4,2,6,clay)
    elif name=="heather":
        for x,y in [(6,12),(15,5),(24,9)]:
            line([(16,27),(x,y)],moss,3)
            for i in range(4):
                rect(x-2+i%2*2,y+i*2,4,3,"#e584bc" if i%2 else "#ab548b")
            rect(x-2,y,2,2,light)
        line([(6,21),(16,27),(25,19)],reed)
    elif name=="flask":
        rect(12,4,8,7,clay)
        oval(6,9,20,19,ink)
        oval(7,10,18,16,teal)
        rect(10,8,12,3,gold)
        line([(12,13),(10,16),(10,20)],sky)
        line([(8,22),(22,13)],gold)
    elif name=="fire":
        sod(5,22)
        sod(16,21)
        poly([(7,20),(6,10),(11,13),(16,3),(20,15),(24,10),(23,21)],red)
        poly([(10,20),(15,11),(19,17),(21,15),(20,21)],gold)
        rect(14,17,3,4,light)
    elif name=="rope":
        for x,y in [(4,8),(7,6),(9,9)]:
            draw.ellipse((x-1,y-1,x+17,y+17),outline=peat,width=4)
            draw.ellipse((x,y,x+16,y+16),outline=gold,width=2)
        line([(15,18),(23,25),(28,24)],clay,3)
        rect(15,5,3,9,teal)
    elif name=="lamp":
        draw.ellipse((10,3,21,15),outline=teal,width=2)
        rect(7,10,18,17,teal)
        rect(10,13,12,11,gold)
        poly([(12,22),(16,15),(19,22)],light)
        rect(6,25,20,3,sky)
        rect(6,10,20,2,sky)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["moorwick."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["peat","harvest","bog",name],
        theme=["rural","historical"], file=f"portable/moorwick/{name}.png",
        preview=f"portable/moorwick/{name}.png", version="0.1.0", style="pixel-art",
        source="source/moorwick.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())


# Three action rows share a ground anchor, with an eight-frame loop per row.
crew = Image.new("RGBA",(256,96))
for row,(actor,action,fps) in enumerate([("cutter","cut",8),("carrier","lift",8),("carrier","carry",10)]):
    rec=records["moorwick."+actor]
    rec.setdefault("animations",{})[action]=dict(
        file="portable/moorwick/crew.png", region=[0,row*32,256,32],
        frames=8, fps=fps, loop=True, anchor=[16,28])
    seen=set()
    for t in range(8):
        cell=Image.new("RGBA",(32,32))
        draw=ImageDraw.Draw(cell)
        dip=([0,1,3,4,5,4,2,0],[1,4,6,5,3,1,0,0],[0,1,2,1,0,1,2,1])[row][t]
        dx=([0,1,2,2,1,1,0,-1],[1,2,2,1,0,0,-1,0],[0]*8)[row][t]
        x,y=10+dx,12+dip
        # Back leg, then foreground leg. One foot always touches the baseline.
        for i in (0,1):
            leg=Image.new('RGBA',(32,32))
            draw=ImageDraw.Draw(leg)
            phase=(t+4*i)%8
            foot=([8,10,12,15,18,15,12,9][phase] if row==2 else 9+7*i)
            lift=([0,0,0,0,0,1,2,1][phase] if row==2 else 0)
            knee=(x+3+i*4+foot)//2+lift+2
            line([(x+3+i*4,20+dip),(knee,23-lift),(foot+2,26-lift)],ink,5)
            line([(x+3+i*4,20+dip),(knee,23-lift),(foot+2,26-lift)],peat if i else wood,3)
            draw.rectangle((0,26-lift,31,31),fill=(0,0,0,0))
            rect(foot,26-lift,6,2,clay if i else wood)
            cell.alpha_composite(leg)
        draw=ImageDraw.Draw(cell)
        if row:
            rect(x-7,y-2,10,12,wood)
            for j in (0,3,6,9):
                rect(x-7,y-1+j,9,1,gold)
            if row==2:
                sod(x-7,y-6)
        rect(x,y,12,10,ink)
        rect(x+1,y+1,10,7,moss if row else teal)
        rect(x+2,y+1,9,2,reed)
        rect(x+3,y-7,9,8,peat)
        rect(x+6,y-5,7,5,light)
        rect(x+10,y-4,1,2,ink)
        rect(x+2,y-8,10,4,red if row else gold)
        rect(x,y-5,15,1,clay)
        if row==0:
            bx=[24,25,26,26,25,24,23,23][t]
            by=[17,19,22,24,25,23,21,18][t]
            hx=[26,26,25,23,22,21,22,24][t]
            line([(hx,by-14),(bx,by)],clay,2)
            rect(hx-2,by-15,5,2,gold)
            rect(bx-2,by-1,6,5,sky)
            rect(bx-2,by+3,6,1,teal)
            grip=((hx+bx)//2,by-7)
        elif row==1:
            sx=[19,20,20,19,18,17,16,17][t]
            sy=[17,21,22,20,17,15,14,15][t]
            sod(sx,sy)
            grip=(sx+1,sy+3)
        else:
            grip=([20,18,15,12,10,12,15,18][t],y+[4,5,6,6,5,4,4,3][t])
        line([(x+3,y+4),(x+6,y+7),grip],gold,3)
        rect(grip[0]-1,grip[1]-1,3,3,light)
        left,top,right,bottom=cell.getbbox()
        assert left>=1 and top>=1 and right<=31 and bottom<=30
        assert cell.crop((7,27,24,28)).getbbox()
        # Only the cutting edge can pass one pixel below grade.
        assert not cell.crop((0,28,23,32)).getbbox()
        if row or t!=4:
            assert not cell.crop((0,28,32,32)).getbbox()
        else:
            assert bottom==29 and cell.getpixel((25,28))[3]==255
        seen.add(cell.tobytes())
        crew.paste(cell,(32*t,row*32))
    assert len(seen)==8,action
crew.save(out/"crew.png")

atlas.save(out/"atlas.png")
(out/"moorwick.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Moorwick   /   Turf harvest     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"moorwick-v0.1.0-contact-sheet.png")

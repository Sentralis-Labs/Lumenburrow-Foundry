"""Draw sixteen grottofen tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/grottofen")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["pool","nw","ne","north","se","spurs","east","inletsw","sw","west","rift","inletse","south","inletne","inletnw","stone"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    deep,blue,azure,glow,shadow,rim,stone,shard = "#131732","#233569","#176595","#32d5cf","#29213d","#9681a1","#554464","#b9ffe8"
    corners=[(0,0),(31,0),(31,31),(0,31)]
    points=[]
    for y in range(32):
        for x in range(32):
            dist=[]
            for a,b in corners:
                u,v=abs(a-x),abs(b-y)
                dist.append(max(u,v)*2+min(u,v))
            rock=min([dist[k] for k in range(4) if i & (1<<k)] or [140])
            water=min([dist[k] for k in range(4) if not i & (1<<k)] or [140])
            d=water-rock
            if min(x,y,31-x,31-y)>=3:
                d+=((x//4*7+y//3*11+i)%13)-6
            if d<-29:
                c=blue if (y<30 and y%9==4 and 3<x<28 and (x+i*3+y)%19<7) else deep
            elif d<-13:
                c=blue
            elif d<-5:
                c=azure
            elif d<0:
                c=glow
            elif d<9:
                c=shadow
            elif d<14:
                c=rim
            else:
                c=stone
                if 1<x<30 and 2<y<29:
                    k=(y//8)%2
                    if y%8==0 or (x+5*k)%12==0:
                        c=shadow
                    elif y%8==1 and (x+5*k)%12<6:
                        c=rim
                    if d>28 and 4<x<27 and 6<y<27:
                        points.append((x,y))
            draw.point((x,y),fill=c)
    if points:
        x,y=points[len(points)*3//5]
        for dx,h in [(-2,3),(0,5),(2,2)]:
            draw.polygon([(x+dx-1,y),(x+dx,y-h),(x+dx+1,y)],fill=glow)
            draw.point((x+dx,y-h),fill=shard)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["grottofen."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["stone","tile","terrain",name],
        theme=["nature","cave"], file=f"portable/grottofen/{name}.png",
        preview=f"portable/grottofen/{name}.png", version="0.1.0", style="pixel-art",
        source="source/grottofen.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="cave and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"grottofen.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Grottofen   /   Cave pools     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"grottofen-v0.1.0-contact-sheet.png")

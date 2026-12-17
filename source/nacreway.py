"""Draw sixteen nacreway tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/nacreway")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["sand","nw","ne","north","se","spurs","east","inletsw","sw","west","rift","inletse","south","inletne","inletnw","marble"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    sand,ripple,pearl,inkreef,weed,dark,blue,marble,shine = "#ccb888","#ae9c79","#f4d8a0","#2a455c","#497960","#57948b","#79b7b4","#afe1d5","#defbea"
    corners=[(0,0),(31,0),(31,31),(0,31)]
    for y in range(32):
        for x in range(32):
            near=min(x,y,31-x,31-y)
            d=[max(abs(a-x),abs(b-y))*3+min(abs(a-x),abs(b-y)) for a,b in corners]
            rock=min([d[k] for k in range(4) if i&(1<<k)] or [180])
            beach=min([d[k] for k in range(4) if not i&(1<<k)] or [180])
            h=beach-rock
            if near>=2:
                h+=((x//3*11+y//4*7+i)%15)-7
            c=sand
            if h>=9:
                u=(x+15)%16
                v=(y+15)%16
                if u==1 or v==1:
                    c=inkreef
                elif u in (0,2) or v in (0,2):
                    c=dark
                elif u==3 or v==3:
                    c=shine
                elif near>=2 and 6<=u<=12 and 6<=v<=12 and abs(u-9)+abs(v-9)==3:
                    c=blue
                else:
                    c=marble
                if h<19 and near>1 and (x//4+y//4)%3==0:
                    c=weed
            elif h>4:
                c=weed
            elif h>=-2:
                c=dark
            elif h>=-9:
                c=inkreef
            elif h>=-14:
                c=ripple
            elif near>1:
                t=(y+2*(x//6))%12
                if t==4 and (x+i)%13<7:
                    c=ripple
                elif t==3 and (x+i)%13<7:
                    c=pearl
                elif (x*11+y*3+i)%41==0:
                    c=ripple
            draw.point((x,y),fill=c)
    if i==0:
        for x,y in [(11,18)]:
            draw.ellipse((x-4,y-2,x+4,y+3),fill=ripple)
            draw.polygon([(x,y+2),(x-3,y-3),(x,y-5),(x+3,y-3)],fill="#c07666")
            draw.line((x,y-3,x,y),fill=pearl)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["nacreway."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["marble","tile","terrain",name],
        theme=["ruins","underwater"], file=f"portable/nacreway/{name}.png",
        preview=f"portable/nacreway/{name}.png", version="0.1.0", style="pixel-art",
        source="source/nacreway.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="underwater and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"nacreway.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Nacreway   /   Sunken court     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"nacreway-v0.1.0-contact-sheet.png")

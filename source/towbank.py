"""Draw sixteen towbank tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/towbank")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["verge","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1),fill=c)
    grass,deep,stem,lightleaf,mortar,slate,grey,silver,ochre,amber,sun="#819950","#49654b","#708c47","#9fb15b","#42455b","#697082","#85929c","#bfcbc8","#895633","#d7963d","#ffd36e"
    # Distance to a union of paved strips. A square center becomes a rosette at junctions.
    for y in range(32):
        for x in range(32):
            u,v=abs(2*x-31),abs(2*y-31)
            r=max(u,v) if i else 99
            if i&1 and y<16 or i&4 and y>=16:
                r=min(r,u)
            if i&2 and x>=16 or i&8 and x<16:
                r=min(r,v)
            c=grass
            inside=0<x<31 and 0<y<31
            if r<=13:
                # Stagger 7 px stone courses along the vertical axis.
                a,b=(x+3*(y//5%2))%7,y%5
                c=slate if (x//7+y//5+i)%3==0 else grey
                if b==0 or a==0:
                    c=mortar
                elif b==1 or a==1:
                    c=silver
                if not inside:
                    c=grey if (x if v==31 else y)%5 else mortar
                if i in (7,11,13,14,15) and u+v<=12:
                    c=mortar if u+v>8 else amber if u+v>4 else sun
            elif r<=15:
                c=mortar
            elif r<=21:
                a=y if u==r else x
                c=ochre if inside and a%6==3 else sun if r==17 else amber
            elif r<=23:
                c=deep
            elif inside:
                n=(x*17+y*7+i*13)%53
                if n in (0,1,7,8,13):
                    c=stem if n<7 else lightleaf
            draw.point((x,y),fill=c)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["towbank."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["verge","tile","terrain",name],
        theme=["village","canal"], file=f"portable/towbank/{name}.png",
        preview=f"portable/towbank/{name}.png", version="0.1.0", style="pixel-art",
        source="source/towbank.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"towbank.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Towbank   /   Canal towpaths     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"towbank-v0.1.0-contact-sheet.png")

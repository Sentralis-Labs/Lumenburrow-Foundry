"""Draw sixteen brinetrace tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/brinetrace")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["salt","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    salt,honey,shadow,stone,rim,ochre,rut,scar="#f0dfbb","#f0cf97","#da9f5e","#fff1d4","#bf7943","#ba6638","#844434","#a75639"
    for y in range(32):
        for x in range(32):
            border=x in (0,31) or y in (0,31)
            u,v=2*x-31,2*y-31
            a,b=abs(u),abs(v)
            c=salt
            if not border:
                m=(y+2*i)//6
                p=(x+4*(m%2)+i)%9
                q=(y+2*i)%6
                if p==0 or (q==0 and p in (1,2,7,8)):c=honey
                elif (q==1 and 2<p<7) or p==1:c=stone
            if i:
                rays=[]
                for bit,d,e in [(1,-v,u),(2,u,v),(4,v,u),(8,-u,v)]:
                    if i&bit:
                        rays.append((d,e))
                dist=min(abs(e) if d>0 else (d*d+e*e)**.5 for d,e in rays)
                if dist<=19:
                    c=shadow if dist>17 else rim if dist>15 else ochre
                    if i in (3,6,9,12):
                        dx,dy=(u-17 if i&2 else u+17),(v-17 if i&4 else v+17)
                        r=(dx*dx+dy*dy)**.5 if max(a,b)<=17 else -1
                        stripe=(abs(r-7)<1.75 or abs(r-27)<1.75) if r>=0 else dist in (9,11)
                    else:
                        stripe=any(d>0 and abs(e) in (9,11) for d,e in rays)
                        if i in [5,10]:stripe=dist in (9,11)
                    if stripe:c=rut
                    elif not border and dist<=15 and (x*7+y*9+i*5)%31==0:c=scar
                    if i==15 and a+b<=12:c=salt if a+b>=8 else scar
            draw.point((x,y),fill=c)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["brinetrace."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["salt","tile","terrain",name],
        theme=["desert","fantasy"], file=f"portable/brinetrace/{name}.png",
        preview=f"portable/brinetrace/{name}.png", version="0.1.0", style="pixel-art",
        source="source/brinetrace.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"brinetrace.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Brinetrace   /   Salt pan tracks     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"brinetrace-v0.1.0-contact-sheet.png")

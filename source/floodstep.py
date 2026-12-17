"""Draw sixteen floodstep tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/floodstep")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["bund","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    dry,clay,earth,cut,grass,sun,deep,pool,glint,shoot,leaf="#81502f","#b47841","#cf9057","#603b32","#88ad42","#d0dd6a","#296569","#409896","#8ad9bd","#27654a","#b9dd63"
    for y in range(32):
        for x in range(32):
            u,v=abs(2*x-31),abs(2*y-31)
            d=max(u,v,u+v-12) if i else 40
            if i&1 and y<16 or i&4 and y>=16:d=min(d,u)
            if i&2 and x>=16 or i&8 and x<16:d=min(d,v)
            inside=0<x<31 and 0<y<31
            c=earth
            if d<=17:
                c=pool if d<15 else deep
                if inside and d<15 and (x+7*y)%23<4 and y%4==1:c=glint
            elif d<=19:c=cut
            elif d<=23:c=dry if inside and (x+3*y)%8<2 else clay
            elif d<=25:c=grass
            elif d<=27:c=sun
            elif inside and (x*11+y*3)%29<3:c=clay
            draw.point((x,y),fill=c)
    def seed(x,y):
        draw.line((x-2,y+1,x+2,y+1),fill=deep)
        draw.line((x,y,x-2,y-2),fill=shoot)
        draw.line((x,y,x+2,y-3),fill=leaf)
        draw.point((x,y-2),fill=sun)
    if i:
        for x in [12,19]:
            for y in [14,20]:
                seed(x,y)
        for k,(x,y) in enumerate([(16,6),(26,17),(16,27),(5,17)]):
            if i & (1<<k):seed(x,y)
    else:
        for j in range(4):
            x=7+5*j
            draw.line((x,23,x+2,9),fill=dry,width=3)
            draw.polygon([(x-1,15),(x-2,7),(x+4,10),(x+1,14)],fill=grass)
            draw.line((x+1,11,x,6),fill=sun)
        draw.line((5,18,25,16),fill=cut,width=2)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["floodstep."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["bund","tile","terrain",name],
        theme=["rural","mountain"], file=f"portable/floodstep/{name}.png",
        preview=f"portable/floodstep/{name}.png", version="0.1.0", style="pixel-art",
        source="source/floodstep.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"floodstep.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Floodstep   /   Rice terraces     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"floodstep-v0.1.0-contact-sheet.png")

"""Draw sixteen peatwalk tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/peatwalk")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["peat","north","east","ne","south","vertical","se","westless","west","nw","horizontal","southless","sw","eastless","northless","crossing"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    ground,mud,reed,shade,end,bark,grain,sun,peg="#40554a","#35443e","#8d944f","#33232b","#e9b776","#935135","#b97543","#da9353","#493032"
    for y in range(32):
        for x in range(32):
            border=x in (0,31) or y in (0,31)
            c=ground if border or (x*5+y*7+x*y)%19 else mud
            if not border and (x+y*y+i)%41==0:c=reed
            if i:
                a,b=x,y
                ew=7<=y<=24 and (x<7 and i&8 or x>24 and i&2)
                ns=7<=x<=24 and (y<7 and i&1 or y>24 and i&4)
                center=7<=x<=24 and 7<=y<=24
                if ew or ns or center:
                    if ew or (center and i in (2,8,10)):a,b=y,x
                    c=shade
                    if 8<=a<=23:
                        k=(b-7)%6
                        c=[shade,sun,grain,grain,bark,bark][k]
                        if k==3 and a in (10,21):c=peg
                        if k==2 and 13<=a<=16 and (b//6)%2:c=sun
                        if a in (8,23) and k not in (0,5):c=end
                    if border:c=shade if a in (7,24) else grain
            draw.point((x,y),fill=c)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["peatwalk."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["peat","tile","terrain",name],
        theme=["woodland","bog"], file=f"portable/peatwalk/{name}.png",
        preview=f"portable/peatwalk/{name}.png", version="0.1.0", style="pixel-art",
        source="source/peatwalk.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"peatwalk.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Peatwalk   /   Corduroy paths     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"peatwalk-v0.1.0-contact-sheet.png")

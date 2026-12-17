"""Draw sixteen loomfloor tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/loomfloor")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["upperleft","north","upperright","west","medallion","east","lowerleft","south","lowerright","weave","planks","joinery","threshold","grating","cellar","shavings"]):
    cell = Image.new("RGBA",(32,32))
    draw = ImageDraw.Draw(cell)
    oak,bark,grain,honey,slate,tin,wine,rose,navy = "#a36046","#653848","#ba7748","#f5bb66","#50405a","#a79b91","#8a3146","#c14b46","#283347"
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1),fill=c)
    rect(0,0,32,32,bark)
    for j in range(4):
        y=j*8
        rect(0,y+1,32,6,oak)
        rect(0,y+1,32,1,grain)
        rect(3+j*3,y+4,9,1,grain)
        rect(25-j*4,y+2,1,5,bark)
        rect(23-j*4,y+4,1,1,honey)
    if i<=9:
        a,b=(i%3,i//3) if i<9 else (1,1)
        for x in range(32):
            for y in range(32):
                dx=[x,99,31-x][a]
                dy=[y,99,31-y][b]
                t=min(dx,dy)
                if t<4:
                    continue
                c=[navy,wine,honey,navy,navy,rose,navy,honey,wine][t-4] if t<=12 else wine
                if t in (7,8,9,10) and (max(dx,dy) if max(dx,dy)!=99 else y if dx<dy else x)%8 in (3,4):
                    c=honey
                if t>12 and (x%8,y%8) in [(3,3),(4,4)]:
                    c=rose
                draw.point((x,y),fill=c)
        if i==4 or (a!=1 and b!=1):
            x,y=(16,16) if i==4 else (19-a*3,19-b*3)
            for r,c in ([(13,navy),(11,honey),(8,rose),(6,navy),(3,honey)] if i==4 else [(5,navy),(3,honey)]):
                draw.polygon([(x-r,y),(x,y-r),(x+r,y),(x,y+r)],fill=c)
    if i==11:
        rect(10,1,12,30,bark)
        for y in range(2,31,8):
            rect(11,y,10,5,grain);rect(12,y,2,2,slate);rect(18,y,2,2,slate)
    if i==12:
        rect(1,4,30,24,navy)
        for x in (2,12,22):
            rect(x,5,9,21,tin);rect(x,5,9,2,light);rect(x,23,9,3,slate)
    if i==13:
        rect(4,4,24,24,slate);rect(6,6,20,20,navy)
        for x in range(8,26,4):
            rect(x,5,2,22,tin)
        rect(5,15,22,2,slate)
    if i==14:
        rect(2,3,28,26,navy)
        for x in range(4,29,5):
            rect(x,5,4,22,grain)
        for y in (7,21):
            rect(3,y,12,3,slate)
        draw.ellipse((18,11,25,18),outline=honey,width=2)
    if i==15:
        for j in range(24):
            x,y=4+j*7%21,4+j*j%23
            rect(x,y,3,2,honey);rect(x+2,y-1,2,1,light)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["loomfloor."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["floor","tile","building",name],
        theme=["medieval","town"], file=f"portable/loomfloor/{name}.png",
        preview=f"portable/loomfloor/{name}.png", version="0.1.0", style="pixel-art",
        source="source/loomfloor.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="floor and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"loomfloor.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Loomfloor   /   Workshop floors     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"loomfloor-v0.1.0-contact-sheet.png")

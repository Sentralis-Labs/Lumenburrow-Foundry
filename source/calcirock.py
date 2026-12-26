"""Draw sixteen calcirock tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/calcirock")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["calcite","bubbles","banding","salts","pool","crystals","faults","ash","shell","ooze","ripple","cracks","coral","springs","gravel","geode"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    from math import sin,cos,pi
    rust,clay,gold,cream,deep,mint,wet,foam="#774345","#b55e37","#ea9a49","#ffe19c","#20516b","#63d6bf","#199795","#fff3c5"
    cell.paste(clay,(0,0,32,32))
    def disk(x,y,r,c):draw.ellipse((x-r,y-r,x+r,y+r),fill=c)
    def path(pts,c,w=2):draw.line(pts,fill=c,width=w)
    def shape(pts,c):draw.polygon(pts,fill=c)
    def ring(x,y,r,c):
        draw.ellipse((x-r,y-r,x+r,y+r),outline=c,width=2)
    if i==0:
        for x,y,r in [(12,9,7),(20,18,10),(8,23,5)]:
            for k,c in enumerate((rust,gold,cream,foam)):disk(x,y,r-k,c)
    elif i==1:
        disk(16,16,14,wet)
        for x,y,r in [(9,10,4),(18,9,2),(23,16,4),(13,21,6)]:
            disk(x,y,r,deep)
            ring(x,y,r,mint)
            disk(x-1,y-1,1,foam)
    elif i==2:
        for j in range(8):
            path([(x,5+j*3+round(1.7*sin(.41*x+j*.31))) for x in range(3,29)],(gold,rust,cream,clay)[j%4],3)
    elif i==3:
        for j in range(24):
            x,y=4+j*13%23,4+j*j%19
            shape([(x-2,y),(x,y-2),(x+2,y),(x,y+3)],cream if j%2 else foam)
    elif i==4:
        for k,c in enumerate([cream,mint,wet,deep]):
            draw.ellipse((2+2*k,5+2*k,29-2*k,27-2*k),fill=c)
        path([(9,11),(14,10),(18,10)],foam)
    elif i==5:
        for x,y,w in [(8,11,4),(21,7,6),(15,3,4)]:
            shape([(x-w,26),(x-w,y+5),(x,y),(x+w,y+5),(x+w,26)],gold)
            shape([(x-w,y+5),(x,y),(x,23)],cream)
            path([(x,y),(x+w,y+5)],foam,1)
    elif i==6:
        for j in range(4):
            x=3+j*6
            path([(x,4),(x+4,12),(x,18),(x+6,26)],rust,4)
            path([(x,4),(x+4,12),(x,18),(x+6,26)],gold,1)
    elif i==7:
        disk(15,16,13,rust)
        for j in range(44):
            x,y=5+(j*17)%21,4+(j*11)%23
            disk(x,y,j%3,clay if j%2 else gold)
    elif i==8:
        path([(16+round(j*.18*cos(j*.24)),16+round(j*.18*sin(j*.24))) for j in range(64)],cream,3)
    elif i==9:
        for j in range(3):
            x=7+8*j
            y=[17,24,12][j]
            path([(x,6),(x,y)],wet,6)
            disk(x,y,4,wet)
            path([(x-1,8),(x-1,y)],mint,1)
        path([(4,5),(27,5)],deep,4)
    elif i==10:
        for r in (13,9,5):
            draw.ellipse((16-r,16-r//2,16+r,16+r//2),outline=cream,width=2)
        disk(16,16,2,wet)
    elif i==11:
        for k in range(7):
            a=k*pi*2/7
            path([(15,16),(15+round(7*cos(a+.44)),16+round(7*sin(a+.44))),(15+round(13*cos(a)),16+round(13*sin(a)))],rust)
        disk(15,16,3,gold)
    elif i==12:
        path([(9,27),(15,13),(13,4)],cream,4)
        for x,y in [(5,12),(20,6),(25,17)]:
            path([(12,23),(x,y+6),(x,y)],cream,3)
            disk(x,y,2,gold)
    elif i==13:
        for x,y,r in [(12,11,9),(21,21,8),(8,24,5)]:
            for k,c in enumerate([gold,deep,wet,mint]):disk(x,y,r-k,c)
    elif i==14:
        for j in range(10):
            x=6+j*7%19
            y=5+j*13%21
            disk(x,y,3+(j%2),rust)
            disk(x,y-1,2+(j%2),gold)
            path([(x-1,y-2),(x+1,y-2)],cream,1)
    else:
        disk(16,16,13,rust)
        disk(16,16,11,deep)
        for j in range(11):
            a=j*2*pi/11
            x,y=16+round(9*cos(a)),16+round(9*sin(a))
            shape([(x-2,y),(x,y-2),(x+2,y),(16+round(5*cos(a)),16+round(5*sin(a)))],mint if j%2 else foam)
    draw.rectangle((0,0,31,31),outline=clay,width=2)
    for j in (5,18,26):
        draw.point((j,1),gold)
        draw.point((1,30-j),rust)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["calcirock."+name] = dict(
        name=name.title(), description=f"Repeatable travertine pattern with {name} motif",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["material","tile","travertine",name],
        theme=["spring","travertine"], file=f"portable/calcirock/{name}.png",
        preview=f"portable/calcirock/{name}.png", version="0.1.0", style="pixel-art",
        source="source/calcirock.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"calcirock.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Geothermal Mineral Surface Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"calcirock-v0.1.0-contact-sheet.png")

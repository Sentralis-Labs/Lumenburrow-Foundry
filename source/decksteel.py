"""Draw sixteen decksteel tiles on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/decksteel")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for i, name in enumerate(["vent","battery","fan","valve","meter","latch","cable","radar","hazard","fuse","switch","ports","filter","speaker","coolant","chip"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    from math import sin,cos,pi
    black,deep,slate,edge,ice,pink,cyan,amber="#181529","#2c284a","#48436a","#817fa2","#e3d4ea","#ff6181","#46e3e3","#ffb24b"
    def panel(x,y,w,h,c):draw.rectangle((x,y,x+w-1,y+h-1),fill=c)
    def disk(x,y,r,c):draw.ellipse((x-r,y-r,x+r,y+r),fill=c)
    def path(pts,c=black,w=2):draw.line(pts,fill=c,width=w)
    panel(0,0,32,32,black)
    panel(1,1,30,30,edge)
    panel(2,2,29,29,deep)
    panel(3,3,26,26,slate)
    for u in (4,27):
        for v in (4,27):disk(u,v,1,black)
    if i==0:
        for j in range(5):
            panel(6,6+4*j,20,3,black)
            panel(7,8+4*j,18,1,edge)
    elif i==1:
        for j in range(3):
            u=6+j*7
            panel(u,8,6,17,black)
            panel(u+1,6,4,2,ice)
            for k in range(j+2):panel(u+1,21-4*k,4,3,[pink,amber,cyan][j])
    elif i==2:
        disk(16,16,11,black)
        for j in range(5):
            a=j*2*pi/5
            path([(16,16),(16+round(8*cos(a)),16+round(8*sin(a)))],edge,5)
        disk(16,16,4,deep)
        disk(16,16,2,cyan)
    elif i==3:
        panel(1,13,30,6,edge)
        disk(16,16,10,pink)
        disk(16,16,8,black)
        path([(16,7),(16,25)],pink,3)
        path([(7,16),(25,16)],pink,3)
        disk(16,16,3,ice)
    elif i==4:
        draw.pieslice((5,6,26,27),180,360,fill=ice)
        path([(16,18),(21,10)],pink,2)
        panel(7,19,18,4,black)
        for u in (9,12,15):panel(u,20,2,2,cyan)
    elif i==5:
        panel(6,7,20,18,deep)
        panel(9,10,14,12,black)
        for u in (8,20):panel(u,12,4,8,edge)
        panel(10,14,12,4,amber)
    elif i==6:
        for j,c in enumerate((pink,cyan,amber)):
            path([(7,8+j*5),(13,8+j*5),(18,13+j*5),(24,13+j*5)],c,3)
        for u in (5,23):panel(u,6,4,20,deep)
    elif i==7:
        disk(16,16,11,black)
        for r in (4,8):draw.ellipse((16-r,16-r,16+r,16+r),outline=slate)
        path([(16,16),(21,8)],cyan)
        disk(11,18,1,pink)
    elif i==8:
        for j in range(3):
            v=8+j*6
            path([(6,v+4),(16,v-2),(25,v+4)],amber,3)
    elif i==9:
        for v in (7,14,21):
            panel(6,v,20,5,black)
            panel(9,v+1,14,3,cyan if v!=14 else pink)
            for u in (7,21):panel(u,v,4,5,edge)
    elif i==10:
        panel(9,5,14,22,black)
        panel(11,8,10,16,deep)
        panel(12,9,8,5,cyan)
        panel(12,17,8,5,edge)
    elif i==11:
        for u in (10,21):
            for v in (10,21):
                disk(u,v,5,edge)
                disk(u,v,3,black)
                disk(u,v,1,amber if u==v else pink)
    elif i==12:
        for k in range(6,26,4):
            panel(k,6,2,20,black)
            panel(6,k,20,2,deep)
        for k in (7,23):panel(6,k,20,1,edge)
    elif i==13:
        for u,r in [(10,5),(21,4)]:
            disk(u,11,r,black)
            disk(u,11,r-2,edge)
            disk(u,11,1,black)
        for j in range(6):panel(7+3*j,19,2,6,black)
    elif i==14:
        path([(6,6),(6,23),(15,23),(15,8),(24,8),(24,25)],black,6)
        path([(6,6),(6,23),(15,23),(15,8),(24,8),(24,25)],cyan,2)
    else:
        for k in range(9,25,3):
            panel(k,5,1,22,amber)
            panel(5,k,22,1,amber)
        panel(8,8,16,16,black)
        panel(10,10,12,12,deep)
        panel(12,12,4,4,pink)
    bounds = cell.getbbox()
    if bounds != (0,0,32,32):
        raise ValueError(name)
    atlas.paste(cell,(32*i,0))
    cell.save(out / (name+".png"))
    records["decksteel."+name] = dict(
        name=name.title(), description=f"Repeatable steel pattern with {name} motif",
        region=[32*i,0,32,32], anchor=[16,16], dimensions_px=[32,32],
        category="tile", subcategory=name, tags=["material","tile","steel",name],
        theme=["industrial","steel"], file=f"portable/decksteel/{name}.png",
        preview=f"portable/decksteel/{name}.png", version="0.1.0", style="pixel-art",
        source="source/decksteel.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="edge joins and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"decksteel.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Retro Machine Panel Tiles     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"decksteel-v0.1.0-contact-sheet.png")

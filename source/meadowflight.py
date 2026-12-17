"""Meadowflight. Four handmade, looping sprites at a common 32 px pivot."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path("build/meadowflight")
root.mkdir(parents=True,exist_ok=True)
ink, gold, honey, red, blue, ice, white = "#20253d","#ffd251","#df7738","#e35147","#16859a","#89edec","#fff4cc"
atlas = Image.new("RGBA",(128,128))
records = {}
for row,(animal,fps) in enumerate([("butterfly",8),("bee",12),("dragonfly",14),("swallow",9)]):
    strip = Image.new("RGBA",(128,32))
    for i in range(4):
        frame = Image.new("RGBA",(32,32))
        d = ImageDraw.Draw(frame)
        def oval(x,y,w,h,c):
            d.ellipse((x,y,x+w-1,y+h-1),fill=c)
        def rect(x,y,w,h,c):
            d.rectangle((x,y,x+w-1,y+h-1),fill=c)
        def poly(points,c):
            d.polygon(points,c)
        if animal == "butterfly":
            w = [12,8,4,9][i]
            for side in (-1,1):
                def p(x,y):
                    return (15+(side==1)+x*side,y)
                for color,inset in [(ink,0),(honey,2)]:
                    poly([p(0,15),p(w-inset,5+inset),p(w-inset,14),p(w//2,18),p(1,19)],color)
                for c,inset in [(ink,0),(red,1)]:
                    poly([p(1,17),p(w-2-inset,17),p(w-2-inset,23-inset),p(w//2,26-inset),p(1,21)],c)
                if w>5:
                    d.line([p(w-3,10),p(3,15)],gold,2)
                    d.point(p(w-4,21),white)
                d.line([p(0,13),p(3,8)],ink,1)
            rect(14,12,4,6,ink); rect(15,18,2,5,ink)
        elif animal == "bee":
            y=[4,8,13,7][i]
            oval(9,y,9,16-y+2,ink); oval(10,y+1,7,16-y,ice)
            oval(14,y+1,8,16-y,ink); oval(15,y+2,6,14-y,white)
            rect(3,18,6,2,ink)
            oval(6,13,18,12,ink); oval(7,14,16,9,gold)
            for x in (11,16): rect(x,14,3,9,ink)
            oval(19,12,9,11,ink); rect(24,15,2,3,white)
            d.line([(21,14),(24,10),(26,10)],ink,1)
            for x in (13,18): d.line([(x,23),(x-2,26)],ink,1)
        elif animal == "dragonfly":
            for side in (-1,1):
                for k in (0,1):
                    y = ([5,9,14,8],[23,18,19,26])[k][i]
                    x = 15+side*12
                    poly([(15,13+3*k),(x,y-2),(x,y+2),(15,17+2*k)],ink)
                    d.line([(15,15+2*k),(x-side,y)],ice if k==0 else blue,2)
            rect(14,13,4,16,ink)
            for y in range(14,28,3): rect(15,y,2,2,blue)
            oval(11,7,10,9,ink); oval(12,9,3,3,gold); oval(17,9,3,3,gold)
        else:
            y=[3,9,24,16][i]
            poly([(4,12),(13,16),(11,21),(3,26),(7,19)],ink)
            oval(8,14,18,9,ink); oval(12,18,12,4,white)
            oval(19,11,9,10,ink); rect(24,14,2,2,white)
            poly([(26,16),(29,17),(26,18)],gold)
            rect(22,18,4,2,red)
            poly([(12,18),(5,y),(15,(y+16)//2),(21,18),(15,20)],ink)
            d.line([(10,(y+16)//2),(16,17)],blue,2)
        bounds = frame.getbbox()
        if not bounds or min(bounds[:2])<2 or max(bounds[2:])>30:
            raise ValueError(animal)
        strip.paste(frame,(32*i,0))
    assert len({strip.crop((i*32,0,i*32+32,32)).tobytes() for i in range(4)}) == 4
    path = root/(animal+".png")
    strip.save(path)
    atlas.paste(strip,(0,32*row))
    records["meadowflight."+animal] = dict(name=animal.title(), description="Looping meadow "+animal,
        region=[0,32*row,128,32], anchor=[16,16], dimensions_px=[128,32], frame_px=[32,32],
        animation=dict(frames=4,fps=fps,loop=True),category="sprite",subcategory=animal,
        tags=["flight","wildlife",animal],theme=["nature","meadow"],style="pixel-art",
        file=f"portable/meadowflight/{animal}.png", preview=f"portable/meadowflight/{animal}.png",
        source="source/meadowflight.py",version="0.1.0",license="CC0-1.0",dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel animation",targets=["godot-2d"],
        tested=[],validation="frame bounds",sha256=hashlib.sha256(path.read_bytes()).hexdigest())
atlas.save(root/"atlas.png")
(root/"meadowflight.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,864),"#193437")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",24)
pen.text((34,23),"Meadowflight    /    32 px loops     •     v0.1.0     •     CC0 1.0",fill=white,font=font)
for j,r in enumerate(records.values()):
    y=84+190*j
    pen.rectangle((22,y,936,y+180),fill="#f7eaba" if j%2 else "#c0dcba")
    pen.text((44,y+56),r["name"],fill=ink,font=font)
    pen.text((44,y+96),str(r["animation"]["fps"])+" fps",fill=blue,font=font)
    part = atlas.crop((0,j*32,128,j*32+32)).resize((704,176),Image.Resampling.NEAREST)
    sheet.paste(part,(205,y+2),part)
sheet.save(root/"meadowflight-v0.1.0-contact-sheet.png")

"""Draw sixteen bushtrail sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/bushtrail")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["kangaroo","koala","wombat","echidna","bird","possum","gum","mallee","blossom","stump","log","grass","seed","feather","track","leaf"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    ink,soil,wood,cream,sun,pink,red,berry,sage,moss,teal,plum="#452130","#6e3741","#b66845","#ffe8b8","#ffb834","#ff9696","#e84455","#941c4b","#95b545","#438660","#2a5856","#894168"
    def line(p,c,w=2):
        draw.line(p,c,width=w)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    sky,fur,pelt,cream,ash,lead,leaf,lime,woodland="#61b4ad","#bf7345","#693e32","#ffddab","#93969a","#47455b","#308a67","#95bf63","#235949"
    def bound(f):
        y=[0,-2,-4,-6,-7,-6,-4,-2][f]
        t=[0,1,2,3,2,1,0,-1][f]
        line([(3,24+y-t),(11,22+y),(18,14+y)],fur,3)
        oval(9,16+y,10,10,fur);line([(14,23+y),(16-t,27+y),(22-t,27+y)],pelt)
        line([(15,22+y),(20,13+y)],fur,5)
        line([(18,17+y),(24,20+y+t)],pelt)
        oval(17,11+y,9,6,fur);rect(24,14+y,4,3,cream);rect(22,12+y,2,2,ink)
        line([(19,13+y),(16,9+y)],pelt);rect(20,9+y,2,4,fur)
    if name=="kangaroo":bound(0)
    elif name=="koala":
        oval(9,14,14,14,ash);oval(12,17,8,10,cream)
        for u in (3,21):oval(u,6,8,9,lead);oval(u+1,8,6,5,cream)
        oval(7,4,18,16,ash)
        for u in (10,20):rect(u,10,2,3,ink)
        oval(14,11,4,6,ink)
    elif name=="wombat":
        for u in (7,20):rect(u,18,5,7,pelt)
        oval(3,8,20,15,pelt);oval(15,8,12,14,fur)
        for u in (15,22):oval(u,6,5,6,fur)
        rect(20,13,2,2,ink);oval(23,15,6,4,ink)
    elif name=="echidna":
        oval(4,12,20,12,pelt)
        for j in range(5):
            for k in range(2):
                u=5+3*j;v=17-5*k
                line([(u,v),(u-2,v-5)],cream)
        line([(21,17),(28,23)],ink);rect(19,14,3,3,ink)
    elif name=="bird":
        line([(5,26),(15,16)],pelt,4);oval(8,10,14,14,cream)
        oval(7,13,9,10,pelt);rect(9,17,5,3,sky)
        oval(12,5,11,10,cream);rect(14,8,8,3,pelt);rect(19,8,2,2,ink)
        poly([(21,9),(29,11),(21,13)],ink)
    elif name=="possum":
        line([(11,18),(5,14),(5,8),(10,5)],lead,4);rect(9,4,6,4,cream)
        oval(8,12,16,13,ash)
        for u in (15,23):oval(u,8,5,7,pink)
        oval(14,11,14,12,lead)
        for u in (16,23):oval(u,14,4,4,ink);rect(u,14,1,1,cream)
        rect(20,19,3,2,pink)
    elif name=="gum":
        poly([(12,27),(14,9),(16,7),(19,27)],cream)
        line([(15,20),(6,11)],wood,3);line([(16,17),(24,12)],cream,3)
        for u,v,c in [(3,7,woodland),(16,8,leaf),(9,3,lime)]:oval(u,v,13,8,c)
    elif name=="mallee":
        for u,v in [(7,13),(14,7),(23,10),(18,15)]:
            line([(14,26),(u,v)],pelt,3);oval(u-5,v-4,11,9,leaf if u%2 else woodland)
    elif name=="blossom":
        rect(14,11,4,16,fur)
        for u in (4,15):
            oval(u,6,13,12,leaf)
            for v in (u+3,u+7):oval(v,13,4,5,pink)
    elif name=="stump":
        poly([(8,10),(23,10),(25,20),(29,24),(3,24),(8,20)],pelt)
        oval(7,6,17,8,cream);oval(10,8,10,4,fur)
    elif name=="log":
        line([(15,18),(10,6)],wood,4);rect(4,12,19,12,pelt)
        oval(18,12,10,12,cream);oval(20,14,6,8,fur);oval(8,10,10,6,leaf)
    elif name=="grass":
        rect(14,18,4,10,pelt);rect(15,3,2,16,fur)
        for u in range(4,29,4):line([(16,21),(u,11+abs(16-u)//2)],leaf if u%8 else lime,3)
    elif name=="seed":
        line([(4,5),(24,16)],pelt);line([(15,11),(12,20)],pelt)
        for u,v in [(6,16),(18,12)]:oval(u,v,10,11,fur);oval(u,v+6,10,6,pelt)
    elif name=="feather":
        poly([(5,23),(10,10),(26,4),(23,19),(12,25)],sky);line([(4,27),(23,8)],lead,3)
    elif name=="track":
        oval(7,15,17,11,pelt)
        for u in (4,10,16,22):oval(u,5+abs(14-u)//3,5,7,fur)
    else:
        poly([(4,25),(12,8),(27,4),(21,19)],leaf);line([(3,26),(22,10)],lime)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["bushtrail."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["woodland","eucalyptus","wildlife",name],
        theme=["woodland","eucalyptus"], file=f"portable/bushtrail/{name}.png",
        preview=f"portable/bushtrail/{name}.png", version="0.1.0", style="pixel-art",
        source="source/bushtrail.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())




hopping=Image.new("RGBA",(256,32))
unique=set()
for frame in range(8):
    cell=Image.new("RGBA",(32,32))
    draw=ImageDraw.Draw(cell)
    bound(frame)
    bounds=cell.getbbox()
    assert min(bounds[:2])>=1 and max(bounds[2:])<=31,(frame,bounds)
    if frame==0: assert cell.tobytes()==Image.open(out/'kangaroo.png').tobytes()
    unique.add(cell.tobytes())
    hopping.paste(cell,(32*frame,0))
assert len(unique)==8
hopping.save(out/"hopping.png")
records["bushtrail.kangaroo"]["animations"]={"bound":dict(file="portable/bushtrail/hopping.png",region=[0,0,256,32],frames=8,fps=8,loop=True,anchor=[16,28])}
atlas.save(out/"atlas.png")
(out/"bushtrail.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),"#38263e")
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Eucalyptus Woodland Sprites   •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"bushtrail-v0.1.0-contact-sheet.png")

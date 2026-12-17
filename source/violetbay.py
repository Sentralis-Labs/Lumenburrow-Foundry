"""Draw sixteen violetbay sprites on a fixed pixel grid."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("build/violetbay")
out.mkdir(parents=True, exist_ok=True)
ink, wood, gold, light, red, teal, sky, shadow = colors = [
    "#392437", "#aa533d", "#f9ad40", "#fff0ba",
    "#d54242", "#198587", "#75e9df", "#423456"]
atlas = Image.new("RGBA", (512, 32))
records = {}
for index, name in enumerate(["wisteria","standard","trail","spray","petals","fan","pair","roof","gate","bench","deck","screen","cuttings","twine","pruner","gardener"]):
    cell = Image.new("RGBA", (32,32))
    draw = ImageDraw.Draw(cell)
    def rect(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1), fill=c)
    def poly(points,c):
        draw.polygon(points,c)
    def oval(x,y,w,h,c):
        draw.ellipse((x,y,x+w-1,y+h-1),fill=c)
    bark,umber,clay,sand,honey,deep,moss,lime,indigo,purple,lilac,pale="#492c36","#764335","#b66244","#dc9657","#ffd08a","#27514a","#53804b","#98b85e","#573574","#8750ad","#c385da","#ffcbe7"
    def line(p,c,w=2):draw.line(p,c,width=w)
    def bloom(x,y,n):
        for i in range(n):
            r=n-i
            oval(x-r,y+i*3,2*r+1,5,[indigo,purple,lilac,pale][i%4])
    def crown(x,y):
        oval(x-6,y-4,13,9,deep)
        oval(x-5,y-5,10,7,moss)
        rect(x-3,y-4,5,2,lime)
    def pot(x,y):
        poly([(x-6,y),(x+6,y),(x+4,y+8),(x-4,y+8)],clay)
        rect(x-7,y,15,3,sand)
    if name=="wisteria":
        line([(12,27),(18,20),(12,13),(16,7)],bark,4)
        line([(19,27),(13,20),(19,13)],clay,3)
        for x,y in [(8,11),(23,11),(16,7)]:
            crown(x,y)
            bloom(x,y+1,3)
    elif name=="standard":
        rect(15,8,3,15,bark)
        pot(16,19)
        for x in [11,20]:
            crown(x,8)
            bloom(x,9,3)
    elif name=="trail":
        line([(4,5),(28,5)],bark,3)
        for x,y in [(8,7),(16,12),(24,7)]:
            line([(x,6),(x,y+2)],moss)
            bloom(x,y,4)
    elif name=="spray":
        poly([(5,4),(16,7),(11,13),(4,9)],deep)
        poly([(15,8),(23,3),(28,4),(25,9),(17,12)],lime)
        bloom(16,9,5)
        bloom(13,10,4)
        bloom(19,11,4)
        oval(14,23,4,5,pale)
    elif name=="petals":
        for j in range(15):
            x,y=4+7*j%22,12+11*j%13
            oval(x,y,4,4,[purple,lilac,pale][j%3])
    elif name=="fan":
        for x in [4,10,16,22,28]:line([(16,22),(x,5)],clay)
        for y in [8,14]:rect(y-3,y,36-2*y,2,sand)
        pot(16,19)
        for x in [9,20]:oval(x,10,5,5,moss)
    elif name=="pair":
        for x in [5,24]:
            rect(x,6,3,22,umber)
            rect(x-1,23,5,5,bark)
            line([(x+1,14),(16,5)],clay)
        rect(3,4,26,4,sand)
    elif name=="roof":
        for y in range(7,25,4):rect(3,y,26,2,umber)
        for x in range(6,28,4):rect(x,5,2,22,sand)
    elif name=="gate":
        for x in [5,24]:
            rect(x,8,3,20,umber)
            rect(x-2,14,6,13,clay)
            rect(x-2,19,6,2,bark)
        line([(5,10),(16,4),(26,10)],sand,3)
        bloom(16,5,3)
    elif name=="bench":
        rect(4,18,24,5,umber)
        for x in [4,21]:
            rect(x,15,7,13,clay)
            oval(x-1,9,9,8,moss)
            oval(x+1,7,5,6,lime)
        rect(11,17,10,2,sand)
    elif name=="deck":
        poly([(3,26),(9,8),(23,8),(29,26)],umber)
        for i in range(5):rect(9-i,9+i*4,15+i*2,3,sand)
        for x in [10,21]:rect(x,9,2,17,clay)
    elif name=="screen":
        for x in [7,22]:rect(x,7,3,21,bark)
        for y in [9,16,23]:rect(5,y,22,2,clay)
        line([(8,26),(19,9)],deep,3)
        for x in [9,16,23]:
            crown(x,8)
            bloom(x,10,3)
    elif name=="cuttings":
        for x in [5,15,24]:
            line([(16,24),(x,7)],deep)
            oval(x-3,5,6,9,moss)
            rect(x,7,2,5,lime)
        rect(10,16,13,12,indigo)
        rect(9,16,15,3,purple)
        rect(12,21,3,4,lilac)
    elif name=="twine":
        oval(4,8,21,20,umber)
        for y in range(12,25,4):rect(5,y,18,2,sand)
        line([(6,23),(20,8)],honey,3)
        line([(19,25),(24,27),(28,22)],clay)
    elif name=="pruner":
        for x,u in [(8,22),(24,10)]:
            line([(x,26),(16,16)],clay,4)
            line([(16,16),(u,9),(17,5)],deep,3)
        oval(13,13,7,7,sand)
        rect(15,15,3,3,bark)
    else:
        for x in (9,17):rect(x,20,5,8,bark)
        rect(10,13,11,10,indigo)
        oval(10,6,12,10,sand)
        rect(18,11,2,2,ink)
        oval(9,3,14,7,lilac)
        rect(5,8,21,3,purple)
        line([(10,15),(15,20),(25,17)],moss,3)
        line([(24,10),(24,25)],deep)
        bloom(25,8,3)
    bounds = cell.getbbox()
    if not bounds or min(bounds[:2]) < 2 or max(bounds[2:]) > 30:
        raise ValueError(name)
    atlas.paste(cell,(32*index,0))
    cell.save(out / (name+".png"))
    records["violetbay."+name] = dict(
        name=name.title(), description=f"Pixel-art {name}",
        region=[32*index,0,32,32], anchor=[16,28], dimensions_px=[32,32],
        category="sprite", subcategory=name, tags=["flower","garden","wisteria",name],
        theme=["fantasy","medieval"], file=f"portable/violetbay/{name}.png",
        preview=f"portable/violetbay/{name}.png", version="0.1.0", style="pixel-art",
        source="source/violetbay.py", license="CC0-1.0", dependencies=[],
        provenance="Original AI-assisted Sentralis Labs pixel recipes",
        targets=["godot-2d"], tested=[], validation="alpha and cell bounds",
        sha256=hashlib.sha256((out/(name+".png")).read_bytes()).hexdigest())

atlas.save(out/"atlas.png")
(out/"violetbay.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
sheet=Image.new("RGB",(960,1030),ink)
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23)
pen.text((35,22),"Violetbay   /   Violet pergola     •     32 px     •     v0.1.0     •     CC0 1.0",fill=light,font=font)
for y in (310,790): pen.rectangle((0,y,959,y+239),fill=light)
for i,key in enumerate(records):
    x,y=(i%4)*240,74+(i//4)*240
    icon=atlas.crop((i*32,0,i*32+32,32))
    sheet.paste(icon,(x+20,y+60),icon)
    big=icon.resize((160,160),Image.Resampling.NEAREST)
    sheet.paste(big,(x+56,y),big)
    pen.text((x+70,y+170),key.split(".")[1].title(),fill=light if (i//4)%2==0 else ink,font=font)
sheet.save(out/"violetbay-v0.1.0-contact-sheet.png")

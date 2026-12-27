"""Miniature Fishing Yards and Markets. Original Foundry scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["miniature","coast","harbor"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("312532 6b4540 966339 c5814d edb552 fddca1 235568 358c86 fbb745 4c5057 97ccc1 b43e3c".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)


def tile():
    pot(0,0,0,[(0,.551),(.032,.6),(.058,.6)],D,6)
    pot(0,0,.058,[(0,.6),(.028,.6)],P,6)
    pot(0,0,.086,[(0,.6),(.023,.6)],D,6)
    pot(0,0,.107,[(0,.592),(.062,.577)],F,6)


def pier(x,y,w,d):
    box(x,y,.183,w,d,.051,H)
    for i in range(5):
        box(x,y+(i-2)*d/5,.211,w*.988,d*.19,.017,T)


def shed(x,y,w,d,h):
    box(x,y,.214+h/2,w,d,h,W)
    box(x,y-d/2,.283,w*.231,.023,.122,S)
    for i in range(4):
        box(x,y,.211+h+i*.034,w+.039,d*(1.183-.312*i),.04,C if i%2 else H)

title = "Miniature Fishing Yards and Markets"

def loom():
    tile()
    pier(0,0,.784,.443)
    for s in sides:
        box(.326*s,0,.448,.045,.051,.476,O)
    box(0,0,.656,.789,.052,.04,H)
    for j in range(7):
        x=(j-3)*.083
        box(x,-.018,.487,.017,.016,.331,B)
    for i in range(5):
        box(0,-.024,.338+i*.064,.683,.016,.014,W)
    for s in sides:
        pot(s*.254,-.016,.285,[(0,.029),(.073,.038)],P,6)


def house():
    tile()
    pier(0,0,.736,.519)
    shed(-.093,.039,.413,.317,.239)
    for i in range(3):
        pot(.242,.161-i*.149,.211,[(0,.072),(.127,.071)],S,8)
        pot(.242,.161-i*.149,.325,[(0,.077),(.026,.077)],P,8)
    box(-.089,.049,.576,.048,.049,.214,O)
    box(-.036,.049,.649,.131,.018,.079,C)


def floats():
    tile()
    pier(0,0,.723,.584)
    for y in (-.161,.143):
        for s in sides:
            box(.281*s,y,.41,.044,.044,.417,O)
        for z in (.369,.542):
            rod((-.32,y,z),(.32,y,z),.018,H)
            for i in range(-2,3):
                pot(i*.109,y,z-.039,[(0,.032),(.042,.056),(.091,.031)],W if i%2 else C,7)


def stalls():
    tile()
    pier(0,0,.747,.552)
    for x in (-.169,.169):
        box(x,0,.283,.306,.342,.137,H)
        for s in sides:
            box(x+.136*s,.126,.441,.034,.034,.453,O)
        for i in range(5):
            box(x+(i-2)*.064,0,.643,.064,.471,.057,W if i%2 else C)
            box(x+(i-2)*.064,-.213,.603,.062,.04,.086,W if i%2 else C)
        for i in range(-1,2):
            rod((x+i*.073,-.131,.365),(x+i*.073,.054,.365),.031,B,6)


def auction():
    tile()
    pier(0,0,.726,.587)
    for j in range(3):
        box(0,.106,.233+j*.077,.711-j*.113,.329-j*.036,.081,I)
    box(.092,.123,.535,.207,.148,.236,H)
    box(.092,.126,.652,.246,.212,.051,C)
    for i in range(5):
        pot((i-2)*.129,-.199,.209,[(0,.058),(.116,.047)],O,8)
        pot((i-2)*.129,-.199,.313,[(0,.061),(.03,.064)],P,8)


def drying():
    tile()
    pier(0,0,.751,.519)
    for j in range(2):
        y=.143-j*.264
        z=.721-j*.221
        for s in sides:
            box(.311*s,y,(z+.196)/2,.048,.051,z-.186,T)
        box(0,y,z,.709,.043,.041,O)
        for i in range(7):
            pot((i-3)*.084,y,z-.186,[(0,.009),(.099,.043),(.193,.018)],B if i%2 else W,6)


def pen():
    tile()
    pier(0,.223,.614,.17)
    for x in (-.168,.168):
        pot(x,-.104,.159,[(0,.156),(.141,.164)],D,10)
        pot(x,-.104,.288,[(0,.138),(.022,.139)],F,10)
        for s in sides:
            rod((x+.077*s,-.226,.277),(x+.077*s,-.237,.346),.027,P,6)
    shed(0,.219,.238,.113,.171)


def quay():
    tile()
    pier(-.174,0,.299,.742)
    pier(.081,.033,.486,.357)
    for i in range(4):
        x=-.266+.155*i
        box(x,.038,.264,.123,.204,.111,O)
        for j in range(3):
            box(x,(j-1)*.053+.038,.328,.091,.044,.047,[B,C,W][i%3])
    for y in sides:
        pot(-.221,.286*y,.208,[(0,.052),(.224,.049)],D,8)
        pot(-.221,.286*y,.422,[(0,.058),(.048,.058)],P,8)


items = {
    loom: ("Net mending loom","repair",(1.032,.612,.946),(-2.175,1.137,0,0)),
    house: ("Net store and floats","storage",(1.032,.593,.946),(-.725,1.137,0,0)),
    floats: ("Double buoy rack","tackle",(1.032,.536,.946),(.725,1.137,0,0)),
    stalls: ("Striped fish stalls","market",(1.032,.601,.946),(2.175,1.137,0,0)),
    auction: ("Auction rostrum","trade",(1.032,.532,.946),(-2.175,-1.137,0,0)),
    drying: ("Catch drying tiers","rack",(1.032,.626,.946),(-.725,-1.137,0,0)),
    pen: ("Twin holding pens","fish",(1.032,.483,.946),(.725,-1.137,0,0)),
    quay: ("Catch sorting quay","landing",(1.032,.397,.946),(2.175,-1.137,0,0)),
}
route = [(-2.93,0),(2.93,0)]

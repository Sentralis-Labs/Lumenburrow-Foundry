"""Miniature Coastal Beacons. Original Classic scenery."""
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

title = "Miniature Coastal Beacons"

def light(x,y,z,r):
    pot(x,y,z,[(0,.91*r),(.38*r,1.17*r)],D,8)
    pot(x,y,z+.31*r,[(0,.86*r),(1.69*r,.88*r)],P,8)
    pot(x,y,z+1.92*r,[(0,1.19*r),(.921*r,.156*r)],C,8)


def stripe():
    tile()
    pot(0,0,.164,[(0,.419),(.142,.342)],I,7)
    for i in range(4):
        z=.298+i*.119
        r=.206-i*.022
        pot(0,0,z,[(0,r),(.127,r-.021)],C if i%2 else W,10)
    light(0,0,.778,.146)
    box(0,-.182,.377,.083,.053,.138,O)


def village():
    tile()
    pier(0,0,.726,.614)
    for s in sides:
        shed(.164*s,-.122,.246,.174,.154)
    box(0,.146,.464,.186,.181,.502,I)
    light(0,.144,.683,.111)
    for z in (.419,.542):
        box(0,.046,z,.072,.034,.061,P)


def pierlights():
    tile()
    for s in sides:
        pier(s*.228,0,.184,.641)
        for i in range(-1,2):
            pot(.229*s,i*.24,.21,[(0,.056),(.168,.049)],O,8)
            light(.229*s,i*.24,.366,.069)
    box(0,.212,.221,.383,.122,.062,H)


def mirror():
    tile()
    pot(0,.052,.161,[(0,.398),(.252,.269)],I,7)
    for x in sides:
        box(.158*x,.052,.511,.048,.073,.244,H)
    rod((-.23,.053,.613),(.23,.053,.613),.036,O,8)
    rod((0,.119,.612),(0,-.031,.612),.183,C,12)
    rod((0,-.021,.612),(0,-.056,.612),.158,P,12)
    rod((0,-.049,.612),(0,-.077,.612),.109,W,12)
    for i in range(4):
        box(0,-.301+i*.056,.197+i*.048,.203,.111,.093,T)


def signal():
    tile()
    pier(0,0,.724,.434)
    shed(-.187,0,.222,.24,.176)
    box(.152,0,.533,.061,.075,.642,O)
    for s in sides:
        rod((.16,0,.705),(.152+.213*s,0,.705+.09*s),.033,W)
        box(.152+.213*s,0,.705+.09*s,.064,.054,.093,C)
    light(.152,0,.842,.064)


def fire():
    tile()
    for i in range(4):
        pot(0,0,.163+i*.069,[(0,.411-i*.059),(.083,.398-i*.059)],I if i%2 else O,6)
    pot(0,0,.436,[(0,.087),(.121,.232)],T,8)
    for i in range(5):
        x,y=.117*cos(i*2*pi/5),.117*sin(i*2*pi/5)
        pot(x,y,.539,[(0,.089),(.082,.091),(.176,.007)],C,6)
    pot(0,0,.528,[(0,.097),(.318,.012)],P,6)


def buoy():
    tile()
    for i in range(3):
        x,y=.216*cos(i*2*pi/3),.216*sin(i*2*pi/3)
        pot(x,y,.149,[(0,.117),(.106,.142),(.17,.106)],C,8)
        pot(x,y,.296,[(0,.085),(.171,.062)],W,8)
        light(x,y,.459,.063)
        t=(i+1)*2*pi/3
        bend([(x,y,.331),(.086*cos(t-pi/3),.086*sin(t-pi/3),.181),(.216*cos(t),.216*sin(t),.331)],.015,D)


def chapel():
    tile()
    pier(0,0,.718,.546)
    shed(.093,0,.417,.318,.284)
    box(-.219,0,.474,.179,.218,.524,W)
    for i in range(3):
        box(.008+i*.094,-.16,.369,.042,.018,.122,S)
    box(-.219,-.113,.548,.069,.025,.164,O)
    light(-.219,0,.727,.093)


items = {
    stripe: ("Painted reef lighthouse","signal",(1.032,.934,.946),(-2.175,1.137,0,0)),
    village: ("Keeper village","settlement",(1.032,.761,.946),(-.725,1.137,0,0)),
    pierlights: ("Paired entrance lights","harbor",(1.032,.49,.946),(.725,1.137,0,0)),
    mirror: ("Cliff signal mirror","reflector",(1.032,.681,.946),(2.175,1.137,0,0)),
    signal: ("Beacon flag arms","semaphore",(1.032,.662,.946),(-2.175,-1.137,0,0)),
    fire: ("Terraced fire beacon","brazier",(1.032,.614,.946),(-.725,-1.137,0,0)),
    buoy: ("Chain buoy triangle","mooring",(1.032,.502,.946),(.725,-1.137,0,0)),
    chapel: ("Chapel lantern tower","village",(1.032,.768,.946),(2.175,-1.137,0,0)),
}
route = [(-2.93,0),(2.93,0)]

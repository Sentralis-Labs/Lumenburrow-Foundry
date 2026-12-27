"""Retro Lunar Freight Signals. Original Foundry scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["retro","orbit","cargo"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("161532 2d2451 564083 6b74ba f5a64b f8e8c8 093d56 0fa6b5 fcd23d 515771 78e7f3 e54469".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)

title = "Retro Lunar Freight Signals"

def foot(x,r=.292):
    box(x,0,.062,2*r,2*r,.124,D)
    box(x,0,.143,1.69*r,1.69*r,.053,P)
    box(x,0,.214,1.47*r,1.47*r,.093,I)


def lens(x,y,z,r,c):
    rod((x,y+.011,z),(x,y-.051,z),r,O,8)
    rod((x,y-.041,z),(x,y-.094,z),r*.774,c,8)


def gantry():
    for i in sides:
        x=i*1.217
        foot(x,.179)
        box(x,0,1.253,.221,.244,2.113,T)
        for j in range(5):
            box(x,-.129,.572+j*.288,.166,.047,.192,B)
    box(0,0,2.37,2.776,.324,.408,H)
    box(0,-.161,2.37,1.828,.07,.333,D)
    for x in (-1.144,1.144):
        lens(x,-.168,2.37,.185,C)
    for i in range(-3,4):
        box(i*.223,-.199,2.292+abs(i)*.048,.146,.043,.068,G)


def tower():
    foot(0)
    pot(0,0,.202,[(0,.176),(1.065,.104)],H,8)
    for j,c in enumerate((F,G,C)):
        z=1.214+j*.304
        pot(0,0,z,[(0,.239),(.242,.24)],c,8)
        pot(0,0,z+.236,[(0,.266),(.071,.258)],D,8)
    pot(0,0,2.112,[(0,.181),(.109,.125)],T,8)


def scanner():
    foot(0,.447)
    pot(0,0,.24,[(0,.268),(.43,.245)],T,8)
    box(0,0,.689,1.199,.47,.19,D)
    for i in sides:
        x=i*.529
        box(x,0,1.028,.179,.402,.715,H)
        lens(x,-.2,1.213,.071,G)
    rod((-.52,0,1.165),(.52,0,1.165),.311,F,8)
    box(0,-.28,1.172,.841,.169,.174,D)
    box(0,-.363,1.176,.793,.044,.053,B)
    rod((0,0,1.421),(0,0,1.91),.022,W)
    rod((-.244,0,1.902),(.244,0,1.902),.036,C)


def turn():
    foot(0)
    box(0,0,.811,.163,.196,1.23,I)
    box(0,0,1.643,1.66,.244,.858,D)
    for i in sides:
        box(0,-.125,1.643+i*.359,1.51,.043,.042,F)
    for i in (-1,0,1):
        for j in range(-2,3):
            box(i*.484+.106-abs(j)*.089,-.146,1.642+j*.111,.172,.058,.088,P if i else G)


def console():
    box(0,0,.102,1.384,.623,.204,H)
    box(0,.097,.544,1.172,.382,.749,O)
    box(0,0,.953,1.544,.705,.165,T)
    box(0,.212,1.358,1.442,.26,.718,H)
    box(0,.064,1.358,1.318,.103,.602,D)
    for i in range(4):
        box(-.465+.302*i,.008,1.319,.054,.031,.417,S)
        box(-.465+.302*i,-.014,1.202+.068*i,.18,.058,.071,B if i else C)
        box(-.47+.197*i,-.213,1.073,.136,.073,.089,F if i else P)
    rod((.436,-.19,1.03),(.474,-.253,1.231),.046,I)
    box(.47,-.249,1.216,.191,.13,.094,C)


def cross():
    foot(0)
    box(0,0,.834,.201,.194,1.232,S)
    for i in sides:
        rod((-.498,.029*i,1.524-.498*i),(.498,.029*i,1.524+.498*i),.159,C)
        rod((-.451,-.112,1.524-.451*i),(.451,-.112,1.524+.451*i),.067,W)
    lens(0,-.171,1.524,.179,G)


def flare():
    pot(0,0,0,[(0,.447),(.143,.404)],D,8)
    pot(0,0,.131,[(0,.329),(.333,.163)],P,8)
    pot(0,0,.458,[(0,.194),(.303,.174),(.364,.111)],B,8)
    for i in range(4):
        a=i*pi/2
        rod((.284*cos(a),.284*sin(a),.175),(.216*cos(a),.216*sin(a),.745),.038,I)
    pot(0,0,.716,[(0,.271),(.047,.27)],O,8)


def dial():
    foot(0,.406)
    box(0,0,.533,.511,.258,.623,T)
    rod((0,.207,1.199),(0,-.201,1.199),.583,S,12)
    rod((0,-.194,1.199),(0,-.23,1.199),.501,D,12)
    for j in range(-4,5):
        a=j*pi/6
        box(.387*sin(a),-.242,1.199+.387*cos(a),.073,.041,.071,C if j>=2 else B)
    rod((0,-.267,1.199),(-.22,-.267,1.437),.051,P)
    lens(0,-.244,1.199,.093,W)


items = {
    gantry: ("Berth alignment gate","gantry berth",(2.78,2.58,.36),(-4.5,1.967,0,0)),
    tower: ("Stacked traffic beacon","tower",(.58,2.22,.58),(-1.5,1.967,0,0)),
    scanner: ("Rotary docking scanner","scanner",(1.21,1.92,.9),(1.5,1.967,0,0)),
    turn: ("Lane change chevrons","lane",(1.65,2.07,.58),(4.5,1.967,0,0)),
    console: ("Freight routing console","switch",(1.54,1.72,.71),(-4.5,-1.967,0,0)),
    cross: ("Crossed stop board","stop",(1.24,2.15,.58),(-1.5,-1.967,0,0)),
    flare: ("Magnetic pad flare","flare",(.89,.83,.89),(1.5,-1.967,0,0)),
    dial: ("Approach speed dial","speed",(1.13,1.77,.81),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]

from source.collision import box as proxy

proxies = {"gantry":[proxy(x,1.075,0,.314,2.15,.36) for x in (-1.217,1.217)]+[proxy(0,2.361,0,2.78,.422,.372)]}

"""Prompt Corner and Stage Management. Original Classic scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["theatre","stage","backstage"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("201e28 493433 865747 b38560 e0b46a f3e4c7 481a33 81273e f5b437 41404a 958c88 b53e47".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)

title = "Prompt Corner and Stage Management"

def hood():
    box(0,0,.254,1.163,.833,.508,D)
    box(0,-.169,.515,1.171,.692,.071,H)
    for s in sides:
        x=.562*s
        loft([[(x+u,y,z) for u,y in [(-.06,-d),(.06,-d),(.06,.41),(-.06,.41)]]
              for d,z in [(.4,.488),(.144,1.014)]],F)
        box(.21*s,-.172,.557,.389,.421,.028,W)
        box(.28*s,-.19,.578,.018,.421,.021,C)
    box(0,.367,.751,1.188,.095,.51,S)
    box(0,.132,1.04,1.291,.626,.117,D)
    box(0,-.178,1.001,1.162,.05,.071,G)


def pins():
    box(0,0,.084,1.202,.684,.168,I)
    box(0,.081,.623,.227,.153,1.159,H)
    box(0,0,1.477,1.426,.18,1.192,T)
    for i in range(5):
        box((i-2)*.258,-.098,1.471,.183,.033,1.009,F if i%2 else S)
        for j in range(4):
            x,z=(i-2)*.258,1.126+j*.231
            stud(x,-.111,z,.033)
            if (i+j)%3:
                box(x,-.142,z-.049,.109,.033,.142,W)


def rail():
    for s in sides:
        box(s*.984,0,.061,.198,.791,.122,H)
        box(s*.984,.119,.628,.118,.137,1.124,I)
    box(0,.112,1.203,2.163,.166,.193,D)
    for i in range(7):
        x=(i-3)*.287
        box(x,.023,1.233,.168,.042,.067,G)
        bend([(x,.096,1.171),(x,-.062,.976),(x,-.196,.975),(x,-.215,1.034)],.028,B)
        if i%2:
            box(x,-.12,.794,.209,.078,.398,F)
            box(x,-.161,.876,.104,.026,.072,W)


def sequence():
    for s in sides:
        x=.354*s
        box(x,0,.107,.219,.517,.214,D)
        box(x,0,1.251,.101,.172,2.287,H)
    box(0,0,1.598,.747,.128,1.676,S)
    for i in range(8):
        z=.892+i*.198
        box(0,-.082,z,.561,.063,.167,W if i%3 else T)
        box(-.212,-.12,z,.086,.027,.104,I)
    rod((.446,-.109,1.743),(.307,-.109,1.698),.052,G)
    box(.39,-.067,1.749,.189,.172,.123,G)


def timer():
    pot(0,0,0,[(0,.369),(.112,.386)],D,8)
    box(0,.083,.635,.106,.131,1.097,I)
    box(0,0,1.325,.907,.234,.561,F)
    for s in sides:
        x=s*.216
        rod((x,-.116,1.327),(x,-.169,1.327),.182,W,12)
        rod((x,-.179,1.327),(x+s*.11,-.179,1.405),.019,D)
        stud(x,-.161,1.327,.031)
        pot(x,0,1.593,[(0,.067),(.064,.074)],G if s<0 else C,8)
    box(0,0,1.008,.632,.347,.084,D)


def blocking():
    for s in sides:
        for y in sides:
            rod((s*.607,.381*y,.043),(s*.607,0,1.122),.071,H)
        box(s*.611,0,.045,.184,.856,.09,D)
    box(0,0,1.151,1.526,1.101,.123,O)
    box(0,.076,1.223,1.319,.681,.047,I)
    for i in range(4):
        box((i-1.5)*.306,.073,1.247,.014,.678,.013,T)
    for i in range(3):
        box(0,(i-1)*.237+.073,1.251,1.302,.011,.012,T)
    for i,x in enumerate((-.519,-.27,.02,.297,.479)):
        pot(x,.178*(i%3)-.123,1.244,[(0,.064),(.103,.037)],G if i%2 else C,8)
    box(0,-.349,1.295,1.31,.109,.201,F)


def wing():
    box(0,0,.077,1.199,.69,.154,D)
    box(-.478,0,1.322,.118,.129,2.512,I)
    box(0,0,2.574,1.248,.151,.117,H)
    for i in range(8):
        x=(i-3.5)*.123
        y=-.079 if i%2 else -.035
        box(x,y,1.416,.126,.091,2.295,F if i%2 else S)
        box(x,y,.42,.127,.096,.052,G)
    box(0,-.107,2.381,1.019,.117,.258,S)


def pages():
    pot(0,0,0,[(0,.359),(.12,.387)],I,8)
    rod((0,0,.096),(0,0,1.259),.068,D,8)
    pot(0,0,.821,[(0,.104),(.119,.101)],G,8)
    box(0,0,1.435,.864,.107,.704,H)
    for i in range(4):
        box((i-1.5)*.074,-.073-.019*i,1.432,.437,.028,.582,W if i%2 else P)
    box(0,-.116,1.134,.879,.207,.092,D)
    for x in sides:
        box(.261*x,-.114,1.724,.066,.169,.139,C)


items = {
    hood: ("Prompter hood","book",(1.205,.996,.829),(-4.5,1.967,0,0)),
    pins: ("Cast check in pins","board",(1.242,1.998,.581),(-1.5,1.967,0,0)),
    rail: ("Numberless prop rail","preset",(2.043,1.291,.609),(1.5,1.967,0,0)),
    sequence: ("Running order tower","cards",(.821,2.387,.492),(4.5,1.967,0,0)),
    timer: ("Twin performance timers","clock",(.767,1.461,.527),(-4.5,-1.967,0,0)),
    blocking: ("Stage blocking model","plan",(1.383,1.239,.942),(-1.5,-1.967,0,0)),
    wing: ("Prompt corner mask","curtain",(1.066,2.532,.511),(1.5,-1.967,0,0)),
    pages: ("Page clip stand","script",(.715,1.622,.461),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]

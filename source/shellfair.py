"""Shellfair. Farmgate egg market."""
title="Shellfair   /   Farmgate"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("4f3036 75412d ab653e cb8750 f3bd58 ffe69a 416636 91ac49 c3cb56 286883 4ca7ae 90ded0".split())
category="structure"


def egg(x,y,z,r,c):
    pot(x,y,z,[(0,r*.52),(.65*r,r),(1.51*r,.88*r),(2.19*r,.49*r),(2.36*r,.22*r)],c,7)


def basket():
    pot(0,0,0,[(0,.23),(.226,.338),(.246,.294),(.161,.241)],18,12)
    for i in range(3):
        r=.256+i*.038
        pot(0,0,.039+.078*i,[(0,r),(.025,r+.012)],20,12)
    pot(0,0,.151,[(0,.244),(.065,.299)],23,10)
    for i in range(7):
        t=i*pi/3
        r=.172 if i else 0
        egg(r*cos(t),r*sin(t),.209,.081,8 if i%2 else 21)
    for i in range(10):
        def hoop(j):
            return (.298*cos(j*pi/10),0,.217+.369*sin(j*pi/10))
        rod(hoop(i),hoop(i+1),.028,17,6)


def candle():
    pot(0,0,0,[(0,.151),(.043,.166),(.069,.11),(.34,.103),(.417,.064)],16,9)
    for z in [.083,.297,.39]:
        pot(0,0,z,[(0,.121 if z<.38 else .078),(.024,.126 if z<.38 else .074)],20,9)
    for i in range(9):
        a=i*pi*2/9
        rod((.103*cos(a),.103*sin(a),.135),(.103*cos(a),.103*sin(a),.266),.021,21,5)
    for a,b in [((.088,0,.319),(.241,0,.287)),((.241,0,.287),(.231,0,.14)),((.231,0,.14),(.097,0,.109))]:
        rod(a,b,.027,18,6)
    egg(0,0,.404,.072,20)


def grader():
    for s in [-1,1]:
        box(0,s*.178,.173,1.032,.079,.346,17)
        for x in [-.423,.423]:
            box(x,s*.221,.18,.086,.044,.316,19)
    for i,x in enumerate([-.451,-.248,-.017,.249,.46]):
        box(x,0,.335,.068,.398,.042,20)
    for i in range(4):
        x=[-.346,-.13,.119,.357][i]
        for j in range(i+1):
            box(x+.044*(j-i*.5),-.223,.233,.021,.018,.067,21)
    egg(.119,0,.245,.107,8)


def trays():
    for i in range(3):
        x=(i%2)*.069
        z=i*.123
        box(x,0,z+.032,.845,.562,.064,19)
        for j in range(5):
            box(x+(j-2)*.201,0,z+.091,.035,.556,.078,20)
        for j in range(4):
            box(x,(j-1.5)*.176,z+.086,.824,.032,.081,18)
    for i in range(4):
        for j in range(3):
            if i+j<4:
                egg((i-1.5)*.201,(j-1)*.176,.304,.076,8 if j else 21)

def canopy():
    for s in [-1,1]:
        box(1.336*s,0,1.135,.143,.152,2.27,17)
        for t in [-1,1]:
            rod((s*1.336,0,1.991),(s*1.336,.817*t,2.316),.081,18)
        box(0,s*.411,.483,2.546,.093,.962,18)
    box(0,0,.943,2.814,1.113,.114,17)
    for i in range(11):
        x=(i-5)*.293
        c=26 if i%2 else 21
        for s in [-1,1]:
            rod((x,0,2.784),(x,1.041*s,2.334),.207,c)
        box(x,-1.07,2.243,.291,.087,.258,c)
        rod((x,-1.119,2.141),(x,-1.026,2.141),.145,c,10)
        if abs(x)<1.2:
            box(x,-.465,.466,.18,.022,.749,19)
    egg(0,-.491,.194,.229,8)


def seat():
    for s in [-1,1]:
        box(s*.293,0,.042,.094,.591,.084,17)
        rod((s*.293,-.257,.039),(s*.293,.226,.539),.052,19)
        rod((s*.221,.257,.039),(s*.221,-.226,.539),.052,18)
        rod((s*.184,0,.303),(s*.351,0,.303),.051,20,8)
        box(0,.224*s,.528,.693,.088,.082,17)
    for i in range(7):
        box((i-3)*.073,0,.571,.072,.482,.043,25 if i%3 else 21)


items={
    canopy:("Scalloped awning counter","farm stall",(2.777,1,1.087),(0,.44,0,0)),
    basket:("Hay lined hamper","egg wicker",None,(-.868,.395,1,0)),
    grader:("Four slot gauge","egg sizing",None,(.122,.218,1,0)),
    candle:("Shell tester","candling lamp",None,(.923,.289,1,0)),
    trays:("Stacked flats","egg crates",(.858,.539,.384),(-2.181,-.476,0,0)),
    seat:("Crossfold stool","vendor sling",(.638,.551,.574),(2.043,.276,0,-.47)),
}
route=[(-2,1.731),(2,1.731)]

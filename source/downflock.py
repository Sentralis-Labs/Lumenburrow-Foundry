from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("222336 403745 744837 96583d c1844a e6ac64 f5e2b9 fff4dc 1e4945 2f7253 60a056 90ba50 cbd964 e58781 f68737 9b899c".split())
theme=["cozy","meadow","goose"]

def bun(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,.49*r),(.816*h,r),(1.677*h,.745*r),(2*h,.301*r)],c,n)



title="Cozy Domestic Geese"
category="animal"


def bird(size,hip,neck,head,pose,c,d):
    t=size
    for s in (-1,1):
        y=.091*s if pose=="stride" else 0
        box(s*.081*t,(y-.036)*t,.021*t,.109*t,.159*t,.042*t,30)
        rod((s*.081*t,y*t,.032*t),(s*.081*t,.012*t,hip),.027*t,30,7)
    bun(0,0,hip,.191*t,.155*t,c,10)
    bun(0,.123*t,hip+.012*t,.157*t,.124*t,c,8)
    rod((0,.158*t,hip),(0,.336*t,hip+.085*t),.084*t,d,7)
    for s in (-1,1):
        a=(s*.123*t,-.049*t,hip+.039*t)
        if pose=="stretch":
            b=(s*.324,.012,.484)
            rod(a,b,.086,d,8)
            for i in range(5):
                rod((s*.29,.012,.455),(s*(.609-.036*i),.06*i-.044,.731-i*.058),.045,23 if i<3 else 22,6)
        else:
            rod(a,(s*.131*t,.221*t,hip+.019*t),.088*t,d,8)
            for j in range(3):
                rod((s*.181*t,.012*t,hip+.064*t-j*.04*t),(s*.173*t,(.182+.032*j)*t,hip+.021*t-j*.023*t),.029*t,c,6)
    rod((0,-.103*t,hip+.038*t),neck,.067*t,c,8)
    rod(neck,head,.061*t,c,8)
    bun(*neck,.071*t,.069*t,c)
    x,y,z=head
    bun(x,y,z,.103*t,.094*t,c,9)
    for s in (-1,1):
        bun(x+.084*t*s,y-.042*t,z+.017*t,.018*t,.021*t,16)
    drop=.069 if pose=="graze" else -.048 if pose=="call" else .015
    rod((x,y-.072*t,z-.012*t),(x,y-.207*t,z-drop*t),.038*t,30,7)
    if pose=="call":
        rod((x,y-.069,z-.038),(x,y-.186,z-.057),.022,21,6)


def hatch():
    bird(.52,.142,(0,-.085,.219),(0,-.094,.251),"chick",22,21)


def call():
    bird(1,.321,(0,-.161,.574),(0,-.197,.804),"call",23,22)


def stride():
    bird(.89,.293,(0,-.213,.443),(0,-.302,.553),"stride",31,17)


def stretch():
    bird(1,.327,(0,-.236,.494),(0,-.244,.648),"stretch",23,22)


def graze():
    bird(.94,.281,(0,-.267,.266),(0,-.329,.126),"graze",22,19)


def rest():
    bird(.93,.171,(.097,-.182,.274),(.176,-.081,.349),"rest",23,31)


items={
    hatch:("Downy gosling","chick",(.196,.278,.292),(-1.72,1.551,0,0)),
    call:("Calling sentinel","lookout",(.341,.832,.399),(0,1.551,0,0)),
    stride:("Marching gander","walking",(.313,.586,.442),(1.72,1.551,0,0)),
    stretch:("Flight stretch","wings",(.373,.681,.452),(-1.72,-1.551,0,0)),
    graze:("Grazing goose","forage",(.331,.394,.512),(0,-1.551,0,0)),
    rest:("Settled hen","resting",(.352,.34,.413),(1.72,-1.551,0,0)),
}
route=[(-3.185,0),(3.287,0)]

"""Cozy Highland Cattle. Shaggy coats and dark hooves."""
from source.mesh import box,pot,rod,loft,palette
from math import cos,sin,pi
palette.extend("222336 403745 744837 96583d c1844a e6ac64 f5e2b9 fff4dc 1e4945 2f7253 60a056 90ba50 cbd964 e58781 f68737 9b899c".split())
theme=["cozy","highland","cattle"]

def bun(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,.49*r),(.621*h,.951*r),(1.269*h,r),(1.791*h,.699*r),(2*h,.301*r)],c,n)


title="Cozy Highland Cattle"
category="animal"



def cow(r,h,neck,lift,spread,tip,c,fringe,stride=0,bell=False):
    def tuft(x,y,z,a,b,t):
        pot(x*r,y*r,z*r,[(0,.312*a*r),(.68*b*r,a*r),(b*r,.674*a*r)],t,4)
    for s in (-1,1):
        for k in (-1,1):
            x=s*.228*r
            y=k*.468*r
            foot=y+s*k*stride*r
            pot(x,foot,0,[(0,.107*r),(.138*r,.096*r)],17,6)
            rod((x,foot,.105*r),(x,y,h*r),.122*r,c,6)
    for i in (-1,1):
        bun(0,i*.291*r,h*r,.435*r,.481*r,c,7)
        for s in (-1,1):
            for j in (0,1):
                tuft(.334*s,.312*i-.123+j*.252,h-.476+.046*j,.149,.519,fringe)
    rod((0,.613*r,h*r),(.205*r,.841*r,(h-.409)*r),.05*r,c,5)
    tuft(.206,.839,h-.559,.096,.229,fringe)
    rod((0,-.424*r,h*r),(0,-neck*r,lift*r),.298*r,c,7)
    bun(0,-neck*r,lift*r,.368*r,.387*r,c,8)
    bun(0,-(neck+.282)*r,(lift-.13)*r,.253*r,.168*r,22,7)
    for s in (-1,1):
        bun(s*.091*r,-(neck+.499)*r,(lift-.126)*r,.046*r,.039*r,17,4)
        bun(s*.201*r,-(neck+.273)*r,(lift+.034)*r,.046*r,.058*r,16,4)
        rod((s*.249*r,-neck*r,lift*r),(s*.532*r,-neck*r,(lift+.096)*r),.087*r,c,5)
        a=(s*.219*r,-neck*r,(lift+.197)*r)
        b=(s*spread*r,-neck*r,(lift+.293)*r)
        d=(s*(spread+.102)*r,-(neck+.079)*r,(lift+tip)*r)
        rod(a,b,.078*r,22,6)
        rod(b,d,.054*r,23,5)
    for i in range(-2,3):
        tuft(.107*i,-neck-.293+.024*abs(i),lift+.032+.067*abs(i),.114,.351-.032*abs(i),fringe)
    if bell:
        pot(0,-(neck+.046)*r,(lift-.529)*r,[(0,.104*r),(.172*r,.059*r)],30,7)


def bull():
    cow(1.088,.872,.815,1.077,.817,.581,18,19)


def calf():
    cow(.631,.936,.666,1.189,.337,.382,20,21,.079)


def grazer():
    cow(.929,.837,.944,.395,.612,.522,19,20,.093)


def stride():
    cow(.957,.926,.863,1.018,.519,.713,21,22,.184)


def leader():
    cow(1.015,.874,.736,1.269,.664,.452,19,21,bell=True)


def yearling():
    cow(.782,.917,.894,.806,.463,.489,17,18,-.124)


items={
    bull:("Broad horn bull","long horns",(.949,1.419,1.944),(-2.873,2.492,0,0)),
    calf:("Honey calf","short horns",(.539,.946,1.148),(0,2.492,0,0)),
    grazer:("Grazing heifer","head down",(.763,1.207,1.949),(2.873,2.492,0,0)),
    stride:("Walking cow","long stride",(.814,1.339,1.861),(-2.873,-2.492,0,0)),
    leader:("Bell cow","head high",(.853,1.498,1.845),(0,-2.492,0,0)),
    yearling:("Dark yearling","trotting calf",(.645,1.092,1.461),(2.873,-2.492,0,0)),
}
route=[(-4.867,0),(4.879,0)]

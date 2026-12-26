"""Cozy River Otters. Static fishing, floating and grooming poses."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("231b28 4a3036 784437 a8603b ce814a edb970 fce6b5 fff6d6 214348 337679 62b9ae 81a74b cdd65a ffa499 dd5145 979493".split())
theme=["cozy","river","fishing"]

title="Cozy River Otters"
category="animal"


def roundel(x,y,z,r,h,c,n=6):
    pot(x,y,z-h,[(0,.41*r),(.82*h,r),(1.44*h,.923*r),(2*h,.455*r)],c,n)


def face(y,z,r,c,shut=False):
    roundel(0,y,z,r,.808*r,c,10)
    for s in (-1,1):
        roundel(.803*r*s,y+.101*r,z+.435*r,.215*r,.226*r,c,5)
        roundel(.821*r*s,y-.054*r,z+.434*r,.122*r,.138*r,20,4)
        if shut:
            rod((s*.327*r,y-.854*r,z+.098*r),(s*.631*r,y-.722*r,z+.146*r),.057*r,16,5)
        else:
            roundel(.478*r*s,y-.801*r,z+.136*r,.116*r,.128*r,16)
            roundel(.496*r*s,y-.903*r,z+.185*r,.043*r,.048*r,23,3)
        roundel(.229*r*s,y-.894*r,z-.193*r,.342*r,.241*r,22)
        for j in range(2):
            rod((s*.328*r,y-1.109*r,z-.17*r),(s*.921*r,y-1.171*r,z+(.014-.291*j)*r),.021*r,17,4)
    roundel(0,y-1.118*r,z-.071*r,.176*r,.132*r,16,5)


def tail(y,z,x,l):
    rings=[]
    for t,r in [(0,.115),(.389,.086),(.718,.063),(1,.021)]:
        rings.append([(x*t*t+r*cos(k*pi/4),y+t*l,z*(1-t)+.069*t-.71*r*sin(k*pi/4)) for k in range(8)])
    loft(rings,18)


def feet(w,y):
    for s in (-1,1):
        roundel(w*s,y,.068,.106,.068,17)
        for j in (-1,0,1):
            pot(w*s+.051*j,y-.084,0,[(0,.034),(.056,.028)],17,4)


def upright(h,c):
    feet(.126,-.062)
    tail(.084,.139,.341,.652)
    roundel(0,0,h+.042,.256,h,c,9)
    roundel(0,-.105,h+.054,.178,.828*h,21,8)


def fisher():
    upright(.321,18)
    face(-.022,.764,.253,18)
    rod((-.321,-.287,.403),(.214,-.287,.403),.079,26,8)
    rod((.207,-.287,.403),(.321,-.287,.503),.042,25,5)
    rod((.207,-.287,.403),(.321,-.287,.303),.042,25,5)
    roundel(-.249,-.364,.421,.019,.021,16,3)
    for s in (-1,1):
        rod((s*.192,-.041,.446),(s*.156,-.343,.398),.069,18,7)
        roundel(s*.151,-.345,.392,.065,.074,17,5)


def watch():
    upright(.432,19)
    face(.011,.972,.231,19)
    for s in (-1,1):
        rod((s*.17,0,.574),(s*.234,-.144,.319),.07,19,6)
        roundel(s*.234,-.145,.312,.068,.076,17)


def wash():
    upright(.259,18)
    face(-.106,.612,.241,18,True)
    for s in (-1,1):
        rod((s*.201,-.021,.306),(s*.219,-.277,.606),.067,18,7)
        roundel(s*.172,-.29,.654,.075,.105,17)


def paddle():
    roundel(0,0,.172,.261,.172,18,9)
    roundel(0,.261,.16,.223,.139,18)
    tail(.368,.142,-.292,.481)
    face(-.241,.347,.229,18)
    for s in (-1,1):
        rod((s*.174,-.081,.186),(s*.374,.118,.103),.067,18,7)
        roundel(s*.398,.143,.105,.083,.041,17)
        roundel(s*.152,.419,.128,.078,.061,17)


def floatnap():
    roundel(0,.078,.191,.278,.191,19,8)
    roundel(0,.064,.299,.199,.11,22)
    tail(.253,.162,.292,.519)
    face(-.204,.277,.218,19,True)
    for s in (-1,1):
        roundel(s*.123,.341,.284,.084,.116,17)
        rod((s*.21,-.072,.261),(s*.046,.021,.412),.057,19,6)
        roundel(s*.049,.022,.421,.051,.052,17)


def pup():
    roundel(0,0,.161,.166,.161,20,8)
    face(-.063,.386,.203,20)
    tail(.089,.132,-.204,.312)
    for s in (-1,1):
        roundel(.118*s,-.082,.051,.067,.051,17)
        rod((s*.123,0,.193),(s*.092,-.194,.145),.046,20,5)
    roundel(0,-.198,.141,.094,.106,31,7)


items={
    fisher:("Proud angler","catch fish",(.524,.91,.479),(-1.71,1.822,0,0)),
    watch:("River lookout","standing alert",(.461,1.087,.451),(0,1.822,0,0)),
    wash:("Face scrub","washing eyes",(.497,.753,.524),(1.71,1.822,0,0)),
    paddle:("Paddling otter","swimming stroke",(.553,.389,.808),(-1.71,-1.822,0,0)),
    floatnap:("Drifting sleeper","floating nap",(.511,.407,.749),(0,-1.822,0,0)),
    pup:("Pebble pup","stone cub",(.367,.503,.38),(1.71,-1.822,0,0)),
}
route=[(-2.822,0),(2.854,0)]

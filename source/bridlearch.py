from source.mesh import loft,pot,rod,box,faces,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])


theme=["painted","coaching","stable"]

title="Painted Coaching Inn Stable"
category="structure"


def uprights(lintel=True):
    for s in (-1,1):
        x=s*1.793
        box(x,0,.252,.414,.612,.504,18)
        if lintel:box(x,0,1.881,.283,.354,2.923,20)
        else:box(x,0,1.577,.283,.354,2.719,20)
        for z in (.593,2.953 if lintel else 2.654):box(x,0,z,.351,.427,.136,22)
    if lintel:box(0,0,3.347,4,.467,.286,21)


def drive():
    uprights()
    for s in (-1,1):
        rod((s*1.777,0,2.425),(s*.893,0,3.297),.143,20,4)
        for z in (.927,2.199):
            rod((s*1.798,-.143,z),(s*1.798,-.269,z),.106,27,8)
    box(0,-.186,3.168,.866,.205,.549,24)
    for j in range(8):
        a=j*pi/8
        rod((.192*cos(a),-.304,3.215-.181*sin(a)),(.192*cos(a+pi/8),-.304,3.215-.181*sin(a+pi/8)),.033,27,5)
    for x in (-.192,.192):box(x,-.292,3.261,.064,.068,.147,27)


def stall():
    uprights()
    for i in range(17):
        box((i-8)*.198,0,.573,.196,.122,1.146,21 if i%3 else 22)
    for z in (.204,1.158,2.385):box(0,0,z,3.513,.206,.146,20)
    for j in range(15):pot((j-7)*.216,0,1.188,[(0,.034),(1.168,.034)],17,6)
    for s in (-1,1):rod((s*1.672,0,2.393),(s*.684,0,3.341),.116,21,4)


def hatch():
    uprights()
    for s in (-1,1):
        box(s*1.323,0,1.716,.776,.191,3.117,23)
        box(s*.91,0,1.621,.153,.317,3.219,20)
        box(s*1.326,-.112,1.843,.631,.165,1.524,24)
        for j in range(7):
            box(s*1.326,-.197,1.217+.195*j,.626,.054,.083,25)
    box(0,0,.62,1.784,.152,1.24,21)
    box(0,0,2.949,1.768,.164,.576,23)
    for z in (1.219,2.644):box(0,-.08,z,1.941,.473,.144,20)
    rod((-.821,-.083,.073),(.824,-.083,1.171),.093,22,4)


def hitch():
    for x in (-1.707,0,1.707):
        box(x,0,.172,.433,.478,.344,18)
        box(x,0,.862,.236,.259,1.273,21)
        box(x,0,1.469,.312,.325,.112,20)
        paint(x,0,1.513,[(0,.175),(.236,.028)],[(24,25)],4)
    rod((-2,0,1.233),(2,0,1.233),.134,22,8)
    for j in range(4):
        x=(j-1.5)*.858
        rod((x,-.088,1.221),(x,-.207,1.221),.053,17,6)
        for i in range(8):
            a=i*pi/4
            rod((x+.104*cos(a),-.198,1.125+.104*sin(a)),(x+.104*cos(a+pi/4),-.198,1.125+.104*sin(a+pi/4)),.021,27,4)


def hay():
    uprights()
    box(0,0,1.668,3.433,.142,3.182,23)
    for z in (.285,1.341,2.713):box(0,-.111,z,3.482,.141,.163,20)
    for s in (-1,1):
        rod((s*1.674,-.139,2.728),(0,-.139,3.336),.104,21,4)
    for x in (-.9,.9):
        box(x,-.388,1.107,1.331,.665,.536,27)
        for j in range(7):
            u=x+(j-3)*.219
            rod((u,-.312,.602),(u,-.842,1.377),.063,21,5)
            rod((u,-.474,1.266),(u+.063*sin(j),-.521,1.557+.143*cos(4*j)),.064,23,4)
        for z,y in ((.646,-.356),(1.339,-.81)):box(x,y,z,1.522,.135,.143,20)


def loftbay():
    uprights(False)
    for s in (-1,1):
        box(s*1.811,.956,1.426,.293,.293,2.852,21)
        rod((s*1.792,0,1.727),(s*1.792,-1.223,2.782),.113,20,4)
        box(s*1.794,0,2.802,.221,3.162,.166,21)
    for j in range(15):box(0,(j-7)*.214,2.951,4,.214,.132,22 if j%2 else 21)
    for x in (-1.779,-.633,.633,1.779):box(x,-1.481,3.418,.138,.143,.829,20)
    for z in (3.368,3.799):box(0,-1.488,z,4,.158,.127,24)


items={
    drive:("Horseshoe carriage entry","coach",None,(-4.738,3.316,0,0)),
    stall:("Grilled stall partition","stall",(4,3.49,.394),(0,3.316,0,0)),
    hatch:("Green shutter half door","hatch",(4,3.49,.436),(4.738,3.316,0,0)),
    hitch:("Brass ring hitch rail","hitch",(4,1.451,.357),(-4.738,-3.316,0,0)),
    hay:("Twin hay mangers","hay",(4,3.49,1.121),(0,-3.316,0,0)),
    loftbay:("Raised fodder loft","loft",None,(4.738,-3.316,0,0)),
}
proxies={
    "drive":[proxy(s*1.776,1.592,0,.433,3.184,.519) for s in (-1,1)]+[proxy(0,3.182,0,4,.616,.493)],
    "loftbay":[proxy(s*1.794,1.373,-.453,.391,2.746,1.382) for s in (-1,1)]+[proxy(0,2.889,0,4,.256,3.21),proxy(0,3.425,1.475,4,.816,.161)],
}
route=[(-7.126,0),(7.135,0)]

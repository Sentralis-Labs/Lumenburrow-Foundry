from source.mesh import box,rod,loft,pot,palette
from math import sin,cos,pi
palette.extend("161229 28234b 433681 6c51b1 9b78d2 ebb4ed 16638b 16aec5 55eeee 9effed fce6b7 ffba5a fa686a e1397a 8d255a 595879".split())
theme=["retro","dessert","parlor"]


def globe(x,y,z,r,c,n=8):
    pot(x,y,z-r,[(0,r*.23),(.433*r,r*.829),(r,r),(r*1.673,r*.748),(2*r,r*.241)],c,n)


palette.extend("321839 603749 aa5844 d79155 f9bf68 fffcda b8f3ef 5899b8".split())

title="Retro Sundae Desserts"
category="food"


def cherry(x,y,z):
    globe(x,y,z,.023,28,6)
    rod((x,y,z+.011),(x+.022,y+.009,z+.054),.004,22,5)


def split():
    loft([[(.234*r*cos(j*pi/6),.093*r*sin(j*pi/6),z) for j in range(12)] for z,r in [(0,.634),(.063,1),(.078,1)]],23)
    for s in (-1,1):
        for k in (-1,1):rod((0,.051*s,.078),(.172*k,.051*s,.129),.027,36,7)
    for j in range(3):
        x=(j-1)*.122
        globe(x,0,.128,.069,[33,26,29][j])
        cherry(x,0,.202)


def floatcup():
    pot(0,0,0,[(0,.065),(.022,.069),(.048,.047),(.204,.082)],34,10)
    for z in (.105,.149):pot(0,0,z,[(0,.069+(z-.105)*.188),(.014,.073+(z-.105)*.188)],36,10)
    globe(.002,0,.229,.072,26)
    rod((.032,.02,.174),(.102,.022,.36),.009,29,6)
    rod((.101,.022,.356),(.155,.022,.371),.009,29,6)


def parfait():
    pot(0,0,0,[(0,.081),(.021,.08),(.057,.022),(.105,.021),(.156,.089)],39,9)
    for j in range(5):
        r=.084+j*.005
        pot(0,0,.151+.031*j,[(0,r),(.034,r+.006)],[29,26,28,26,29][j],9)
    for k in range(5):globe(.061*cos(k*1.257),.061*sin(k*1.257),.319,.034,37,6)
    cherry(0,0,.323)


def waffle():
    pot(0,0,0,[(0,.124),(.027,.186)],25,10)
    box(0,0,.044,.227,.218,.042,35)
    for j in range(5):
        box((j-2)*.046,0,.067,.012,.221,.013,36)
        box(0,(j-2)*.046,.067,.227,.012,.013,36)
    globe(-.032,.013,.121,.068,26)
    globe(.059,-.018,.111,.055,33)
    cherry(-.026,.013,.195)


def sundae():
    pot(0,0,0,[(0,.095),(.025,.091),(.053,.039),(.082,.047),(.146,.145)],29,10)
    for j in range(3):globe(.067*cos(j*2.094),.067*sin(j*2.094),.165,.071,25,7)
    globe(0,0,.249,.066,33,7)
    for k in (-1,1):rod((k*.054,.037,.185),(k*.143,.074,.33),.016,35,6)
    cherry(0,0,.319)


def twist():
    pot(0,0,0,[(0,.073),(.122,.102)],23,9)
    pot(0,0,.091,[(0,.102),(.033,.105)],25,9)
    for j in range(7):
        r=.098-j*.012
        a=j*1.45
        pot(.019*cos(a),.019*sin(a),.111+j*.026,[(0,.78*r),(.019,r),(.044,.76*r)],21 if j%2 else 37,9)


items={
    split:("Banana split","banana",(.409,.194,.158),(-1.18,1.31,0,0)),
    floatcup:("Cola float","float",(.144,.268,.143),(0,1.31,0,0)),
    parfait:("Berry parfait","berry",(.172,.331,.172),(1.18,1.31,0,0)),
    waffle:("Waffle plate","waffle",(.271,.134,.274),(-1.18,-1.31,0,0)),
    sundae:("Mint chip sundae","mint",(.204,.311,.214),(0,-1.31,0,0)),
    twist:("Lilac soft serve","twist",(.186,.264,.184),(1.18,-1.31,0,0)),
}
route=[(-2.417,0),(2.417,0)]

from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("402345 763858 aa454c dc5c45 f88447 ffa852 ffd884 fff0b4 123947 12635f 28966f 7bc45a d9e764 d82962 ff6083 ffb591".split())
theme=["stylized","temple","wind"]


palette.extend("123350 256781 28a6a7 70e0cd c7ffde b15b30 db8c39 ffc14f".split())


title="Stylized Wind Temple Terraces"
category="structure"


def base(w,d):
    box(0,0,.187,w-.121,d-.121,.374,18)
    box(0,0,.421,w-.219,d-.219,.152,19)
    box(0,0,.499,w,d,.106,21)
    box(0,0,.595,w-.089,d-.089,.11,22)
    for s in (-1,1):
        box(0,s*(d/2-.171),.634,w-.281,.063,.041,37)


def socket():
    pot(0,0,.646,[(0,.693),(.089,.634),(.161,.588)],37,12)
    pot(0,0,.794,[(0,.581),(.036,.581)],39,12)


def stack(x,y,h):
    box(x,y,.823,.466,.473,.391,19)
    box(x,y,.831+h*.5,.318,.323,h,20)
    for z in (h+.571,h+.791):
        box(x,y,z,.409,.423,.101,32)
    pot(x,y,h+.814,[(0,.218),(.177,.297),(.416,.071)],38,8)


def landing():
    base(3.38,3.31)
    socket()
    for j in range(3):
        box(0,-1.69-.243*j,.247-j*.083,1.79,.374,.494-j*.166,21-j)
    for s in (-1,1):stack(1.215*s,1.103,.77)


def hall():
    base(3.817,3.727)
    socket()
    for s in (-1,1):
        for y in (-1.327,1.327):stack(1.427*s,y,2.386)
        box(1.427*s,0,3.103,.243,2.837,.157,37)
        box(0,1.327*s,3.103,3.102,.243,.157,37)
    box(0,0,3.622,3.812,3.714,.137,32)
    for j in range(4):
        box(0,0,3.733+j*.107,3.471-j*.658,3.418-j*.651,.139,33+j%2)
    pot(0,0,4.093,[(0,.363),(.275,.169),(.497,.067)],39,8)


def dais():
    base(3.589,2.957)
    socket()
    for s in (-1,1):
        for j in range(4):
            pot(s*1.417,.52*j-.774,.629,[(0,.196),(.256,.127),(.561,.192)],37,7)
        box(1.417*s,0,1.196,.199,1.984,.102,39)


def stair():
    base(2.584,2.142)
    for j in range(5):
        box(0,-1.122-.259*j,.271-.053*j,2.348,.339,.542-.106*j,21)
        box(0,-1.209-.259*j,.511-.106*j,2.317,.071,.039,37)
    for s in (-1,1):
        stack(s*1.017,-.706,.563)
        rod((s*1.017,-.714,1.222),(s*1.017,-2.201,.633),.073,37,7)
        box(s*1.017,-2.201,.351,.113,.123,.611,38)


def arch():
    base(3.672,1.739)
    for s in (-1,1):
        stack(1.325*s,0,1.967)
        rod((1.325*s,0,2.957),(0,0,3.686),.193,33,8)
        rod((1.325*s,0,3.116),(0,0,3.88),.087,39,6)
    rod((0,.235,3.624),(0,-.248,3.624),.294,38,8)
    rod((0,-.214,3.624),(0,-.286,3.624),.17,35,8)


def pool():
    base(3.411,2.743)
    pot(0,0,.631,[(0,.851),(.191,1.077),(.329,1.166)],37,12)
    pot(0,0,.945,[(0,1.048),(.026,1.023)],34,12)
    for j in range(6):
        a=j*pi/3
        pot(.781*cos(a),.781*sin(a),.964,[(0,.132),(.123,.112),(.197,.048)],23,6)


items={
    landing:("Sunrise terrace","socket stairs",None,(-4.484,3.542,0,0)),
    hall:("Pavilion of winds","socket canopy",None,(0,3.542,0,0)),
    dais:("Bronze rail dais","socket terrace",None,(4.484,3.542,0,0)),
    stair:("Pilgrim stairs","steps",None,(-4.484,-2.911,0,0)),
    arch:("Sky eye gateway","entrance",None,(0,-2.911,0,0)),
    pool:("Reflection terrace","bowl",None,(4.484,-2.911,0,0)),
}


def floor(w,d):
    return [proxy(0,.325,0,w,.65,d)]


hub=[proxy(0,.74,0,1.111,.18,1.111)]
proxies={
    "landing":floor(3.38,3.31)+hub+[proxy(s*1.215,1.302,-1.103,.362,1.304,.371) for s in (-1,1)]+[proxy(0,.247-j*.083,1.776+j*.243,1.79,.494-j*.166,.24) for j in range(3)],
    "hall":floor(3.817,3.727)+hub+[proxy(s*1.427,2,y,.357,2.7,.356) for s in (-1,1) for y in (-1.327,1.327)]+[proxy(0,3.76,0,3.797,.422,3.711)],
    "dais":floor(3.589,2.957)+hub+[proxy(s*1.417,.943,0,.229,.586,1.961) for s in (-1,1)],
    "stair":floor(2.584,2.142)+[proxy(0,.271-.053*j,1.201+.259*j,2.344,.542-.106*j,.257) for j in range(5)],
    "arch":floor(3.672,1.739)+[proxy(s*1.325,1.857,0,.401,2.414,.386) for s in (-1,1)]+[proxy(0,3.36,0,2.231,.602,.389)],
    "pool":floor(3.411,2.743)+[proxy(0,.81,0,1.927,.32,1.921)],
}
route=[(-7.177,0),(7.182,0)]

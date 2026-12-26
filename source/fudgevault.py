"""Cartoon Candy Caverns. Three metre paths with a level 30 cm deck."""
from source.mesh import pot,rod,box,palette
from math import sin,cos,pi
palette.extend("201530 592448 9e2949 e1374a ff795e ffaf31 ffe64e fff9d7 194d47 15964e 96d835 31d9ce 333183 7450bb ed559a ffc4bf".split())
theme=["cartoon","candy","cavern"]


palette.extend("552936 874337 bb6744 e99f52 ffd18e".split())


def ball(x,y,z,r,c,n=6):
    pot(x,y,z-r,[(0,.47*r),(.753*r,r),(1.503*r,.857*r),(2*r,.328*r)],c,n)

from source.collision import box as proxy
title="Cartoon Candy Caverns"
category="structure"


def candy(x,y,z,h):
    for i in range(6):
        pot(x,y,z+i*h/6,[(0,.129),(h/6,.129)],19 if i%2 else 23,8)
    ball(x,y,z+h,.163,30,7)


def arch():
    for s in (-1,1):
        for j in range(1,8):
            pot(s*1.252,0,j*.311,[(0,.226),(.311,.226)],19 if j%2 else 23,10)
        pot(s*1.252,0,0,[(0,.286),(.253,.286),(.336,.235)],32,9)
    box(0,0,2.549,2.789,.436,.392,30)
    for i in range(7):
        ball(i*.419-1.257,0,2.691,.235,23 if i%2 else 19)
    rod((0,-.124,2.641),(0,-.359,2.641),.345,27,10)
    rod((0,-.346,2.641),(0,-.388,2.641),.251,23,10)


def bridge():
    for i in range(5):
        box(0,0,.03+i*.06,3,3,.06,35 if i%2 else 36)
    for s in (-1,1):
        for x in (-1.28,0,1.28):
            box(x,s*1.282,.698,.145,.151,.805,33)
            ball(x,s*1.282,1.147,.144,30)
        rod((-1.437,s*1.282,1.014),(1.437,s*1.282,1.014),.068,19,8)
        for i in range(7):
            box(i*.429-1.286,s*1.331,.395,.226,.142,.19,34)


def trail():
    box(0,0,.084,3,3,.168,32)
    for i in range(4):
        for j in range(4):
            box(i*.75-1.125,j*.75-1.125,.234,.75,.75,.132,33+(i+j)%2)
    for x,y in [(-.95,1.156),(.18,-1.206),(.937,-1.153)]:
        pot(x,y,.299,[(0,.274),(.371,.239),(.482,.123)],27 if x<0 else 19,8)


def causeway():
    box(0,0,.102,3,3,.204,34)
    for i in range(10):
        box(i*.3-1.35,0,.252,.3,3,.096,21 if i%3 else 35)
    for s in (-1,1):
        for i in range(5):
            x=i*.591-1.182
            ball(x,s*1.249,.385,.243 if i%2 else .178,23 if i%2 else 29)


def pillars():
    pot(0,0,0,[(0,.901),(.273,.834)],33,10)
    for x,y,h,c in [(-.418,-.173,1.417,27),(.328,-.236,1.01,30),(.027,.36,2.021,29)]:
        pot(x,y,.232,[(0,.289),(h,.311),(h+.183,.178)],c,8)
        for j in range(3):
            pot(x,y,.367+.307*j,[(0,.328),(.083,.332)],23,8)
        ball(x,y,h+.469,.197,22,7)


def kettle():
    pot(0,0,0,[(0,.697),(.343,.897),(.854,.973),(1.122,.788),(1.23,.838)],28,12)
    pot(0,0,1.224,[(0,.789),(.027,.793)],35,12)
    for i in range(6):
        t=i*pi/3
        ball(.5*cos(t),.5*sin(t),1.275,.108+.061*(i%3),21+i%2,7)
    for s in (-1,1):
        rod((s*.781,0,.889),(s*1.211,0,.889),.11,32,8)
    candy(0,0,1.222,1.081)


items={
    bridge:("Wafer bridge","rails cream",None,(-3,2.56,0,0)),
    trail:("Chocolate trail","gumdrops floor",(3,.3,3),(0,2.56,0,0)),
    causeway:("Caramel causeway","sugar rocks",(3,.3,3),(3,2.56,0,0)),
    arch:("Sugar arch","striped mint",None,(-3,-2.297,0,0)),
    pillars:("Candy pillars","crystal tubes",(1.375,1.762,1.321),(0,-2.297,0,0)),
    kettle:("Toffee kettle","syrup pot",(1.749,1.233,1.782),(3,-2.297,0,0)),
}
proxies={
    "bridge":[proxy(0,.15,0,3,.3,3)]+[proxy(0,.71,s*1.282,2.881,.82,.154) for s in (-1,1)],
    "arch":[proxy(s*1.252,1.198,0,.51,2.396,.503) for s in (-1,1)]+[proxy(0,2.618,0,2.859,.549,.492)],
}
route=[(-5.436,0),(5.49,0)]

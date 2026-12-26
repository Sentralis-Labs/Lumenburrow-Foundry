from source.mesh import loft,faces
from source.mesh import pot,rod,box,palette
from math import sin,cos,pi
palette.extend("201530 592448 9e2949 e1374a ff795e ffaf31 ffe64e fff9d7 194d47 15964e 96d835 31d9ce 333183 7450bb ed559a ffc4bf".split())
theme=["cartoon","pirate","fish"]


palette.extend("552936 874337 bb6744 e99f52 ffd18e".split())


def ball(x,y,z,r,c,n=6):
    pot(x,y,z-r,[(0,.47*r),(.753*r,r),(1.503*r,.857*r),(2*r,.328*r)],c,n)


from source.collision import box as proxy
title="Cartoon Pirate Skiffs"
category="vehicle"


def hull(w,d,c):
    loft([[(x*r,y*h,z) for x,y in [(-.6,-.85),(0,-1),(.6,-.85),(1,-.46),(1,.74),(.68,1),(-.68,1),(-1,.74),(-1,-.46)]] for z,r,h in [(0,.68,d*.831),(.461,w*.963,d*.974),(.631,w,d),(.729,w,d)]],c)
    for j in range(-6,7):box(0,.214*j,.693,1.827,.208,.094,34 if j%3 else 35)
    for s in (-1,1):
        box(s*(w-.057),.106,.788,.174,2.246,.145,32)
        for i in range(3):
            rod((s*(w-.205),-.688+i*.695,.423),(s*w,-.688+i*.695,.423),.132,22,8)
            rod((s*(w-.061),-.688+i*.695,.423),(s*(w+.023),-.688+i*.695,.423),.083,16,7)


def pennant(y,h,c):
    rod((0,y,.702),(0,y,h),.064,33,8)
    box(.357,y,h-.237,.729,.057,.402,c)
    ball(.371,y-.023,h-.228,.097,23)


def sloop():
    hull(1.107,2.161,19)
    pennant(1.385,3.463,16)
    for j in range(4):
        box(0,1.275-.108*sin(j*pi/3),1.33+.421*j,1.917,.157,.421,23 if j%2 else 19)
    for h in (1.119,2.99):box(0,1.276,h,2.266,.117,.119,32)


def chest():
    hull(1.219,2.017,28)
    for y in (-1.211,1.257):
        box(0,y,.927,1.293,.666,.431,33)
        rod((-.635,y,1.131),(.635,y,1.131),.334,34,10)
        for s in (-1,1):box(.448*s,y,1.113,.089,.687,.719,22)
        box(0,y-.345,1.109,.182,.051,.217,21)


def lookout():
    hull(1.152,2.147,25)
    pennant(1.29,3.491,19)
    pot(0,1.29,2.148,[(0,.307),(.462,.538),(.53,.544)],34,9)
    pot(0,1.29,2.618,[(0,.576),(.091,.574)],22,9)
    for i in range(5):box(0,1.211,1.018+i*.236,.524,.114,.062,35)


def lamp():
    hull(1.083,2.049,24)
    for y in (-1.229,1.242):
        pot(0,y,.711,[(0,.321),(.174,.144),(.744,.116),(.838,.349)],32,8)
        ball(0,y,1.727,.307,22)
        pot(0,y,1.937,[(0,.382),(.246,.036)],19,8)


def paddler():
    hull(1.113,2.232,20)
    for s in (-1,1):
        rod((s*.834,.162,.579),(s*1.584,.162,.579),.141,32,8)
        rod((s*1.243,.162,.579),(s*1.413,.162,.579),.47,19,10)
        for i in range(8):
            a=i*pi/4
            box(1.324*s,.162+.444*cos(a),.579+.444*sin(a),.49,.161,.164,35)
    pot(0,1.308,.739,[(0,.317),(.15,.262),(.943,.244),(1.086,.383)],16,9)


def galley():
    hull(1.162,2.094,27)
    for s in (-1,1):
        for i in range(3):
            y=-.661+i*.668
            rod((s*.941,y,.624),(s*1.921,y-.291,.182),.048,33,6)
            box(1.914*s,y-.297,.179,.473,.254,.111,34)
    rod((0,-1.504,.641),(0,-1.798,1.302),.143,22,7)
    ball(0,-1.83,1.33,.193,21)


items={
    sloop:("Striped sloop","sail",None,(-4.697,3.288,0,0)),
    chest:("Treasure lighter","gold cargo",None,(0,3.288,0,0)),
    lookout:("Watch boat","crow nest",None,(4.697,3.288,0,0)),
    lamp:("Lantern boat","navigation lamps",None,(-4.697,-3.288,0,0)),
    paddler:("Paddle tug","steamer",None,(0,-3.288,0,0)),
    galley:("Oar galley","figurehead",None,(4.697,-3.288,0,0)),
}
proxies={fn.__name__:[proxy(0,.37,0,2.102,.74,3.648)] for fn in items}
proxies["sloop"].append(proxy(0,2.1,-1.283,1.898,2.72,.402))
proxies["lookout"].append(proxy(0,2.103,-1.29,.684,2.726,.498))
for s in (-1,1):
    proxies["chest"].append(proxy(0,1.11,1.228*s,1.298,.74,.681))
    proxies["lamp"].append(proxy(0,1.41,1.234*s,.571,1.34,.628))
    proxies["paddler"].append(proxy(s*1.324,.569,-.162,.49,.996,1.016))
proxies["paddler"].append(proxy(0,1.277,-1.308,.602,1.074,.602))
proxies["galley"].append(proxy(0,1.106,1.733,.39,.732,.51))
route=[(-7.785,0),(7.823,0)]

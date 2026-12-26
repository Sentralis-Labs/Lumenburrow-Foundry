"""Cartoon Cloud Ports. Land on the green surface 2.25 m above each tip."""
from source.collision import box as proxy
from source.mesh import loft,faces
from source.mesh import pot,rod,box,palette
from math import sin,cos,pi
palette.extend("201530 592448 9e2949 e1374a ff795e ffaf31 ffe64e fff9d7 194d47 15964e 96d835 31d9ce 333183 7450bb ed559a ffc4bf".split())
theme=["cartoon","port","sky"]


palette.extend("552936 874337 bb6744 e99f52 ffd18e".split())


def ball(x,y,z,r,c,n=6):
    pot(x,y,z-r,[(0,.47*r),(.753*r,r),(1.503*r,.857*r),(2*r,.328*r)],c,n)



title="Cartoon Cloud Ports"
category="structure"


def port(t):
    pot(0,0,0,[(0,.288),(1.03,1.453),(1.639,2.525),(2.121,2.598)],28,8)
    pot(0,0,2.072,[(0,2.663),(.178,2.58)],26,8)
    for i in range(9):
        a=t+i*.6981
        r=.332+.078*((i+t)%3)
        ball(1.972*cos(a),1.972*sin(a),1.421+.114*sin(a*3),r,23 if i%3 else 27)
    for s in (-1,1):
        for i in range(3):
            box(s*(1.52-i*.308),-1.51,2.234,.222,.233,.069,22)


def ring():
    port(1)
    for s in (-1,1):
        pot(s*1.766,0,2.232,[(0,.359),(.395,.282),(2.447,.161)],29,7)
    for i in range(8):
        def point(j):
            return (1.766*cos(j*pi/8),0,4.513+1.558*sin(j*pi/8))
        rod(point(i),point(i+1),.211,19+i%4,7)
    ball(0,0,6.07,.36,22)


def tower():
    port(2)
    pot(0,1.714,2.224,[(0,.926),(1.98,.593)],29,8)
    for i in range(3):
        pot(0,1.714,2.732+i*.461,[(0,.863-i*.074),(.115,.845-i*.074)],31,8)
    pot(0,1.714,4.144,[(0,.792),(.201,1.033),(1.033,.84)],27,8)
    pot(0,1.714,5.14,[(0,1.103),(.649,.243)],30,8)
    ball(0,1.714,5.848,.235,22)
    for i in range(6):
        a=i*pi/3
        rod((cos(a),1.714+sin(a),4.284),(.831*cos(a),1.714+.831*sin(a),5.212),.066,28,5)


def stop():
    port(3)
    for s in (-1,1):
        box(s*1.291,1.231,3.441,.174,.179,2.424,28)
    box(0,1.222,2.496,2.521,.603,.506,29)
    box(0,1.246,2.811,2.672,.737,.163,31)
    for i in range(7):
        box((i-3)*.481,1.188,4.725,.481,1.722,.21,19 if i%2 else 23)
        ball((i-3)*.481,.419,4.701,.236,20 if i%2 else 23)


def windsock():
    port(4)
    pot(-1.37,.618,2.24,[(0,.491),(.384,.409),(.581,.218)],21,8)
    rod((-1.37,.618,2.714),(-1.37,.618,5.937),.09,28,8)
    for i in range(6):
        rod((-1.37+i*.486,.618,5.589-i*.127),(-.867+i*.486,.618,5.466-i*.127),.436-.049*i,23 if i%2 else 19,8)
    ball(-1.37,.618,5.987,.183,22)


def balloon():
    port(5)
    box(0,1.615,2.576,1.516,1.117,.687,34)
    box(0,1.615,2.924,1.642,1.216,.167,21)
    for x in (-.651,.651):
        for y in (1.186,2.044):
            rod((x,y,2.931),(x,y,4.46),.064,32,6)
    start=len(faces)
    pot(0,1.615,3.928,[(0,.521),(.548,.972)],19,12)
    pot(0,1.615,4.476,[(0,.972),(.434,1.281),(1.316,1.191),(2.038,.446)],19,12)
    for i in range(48):
        k=start+2+i+(2 if i>=12 else 0)
        faces[k]=(faces[k][0],(19,21,22,23)[i%4])


def signal():
    port(6)
    for s in (-1,1):
        pot(s*1.671,0,2.245,[(0,.445),(.274,.396),(1.475,.202),(1.669,.422)],28,8)
        ball(s*1.671,0,4.193,.414,26 if s==1 else 19)
        pot(s*1.671,0,4.491,[(0,.421),(.321,.127)],21,8)
    for i in range(5):
        box(0,(i-2)*.685,2.235,1.21,.365,.045,23)


items={
    ring:("Rainbow boarding arch","approach gate",None,(-6.33,3.79,0,0)),
    tower:("Sky radio tower","control cabin",None,(0,3.79,0,0)),
    stop:("Striped waiting stand","covered bench",None,(6.33,3.79,0,0)),
    windsock:("Wind gauge island","striped windsock",None,(-6.33,-3.79,0,0)),
    balloon:("Balloon landing","basket ropes",None,(0,-3.79,0,0)),
    signal:("Flight signal pad","runway beacons",None,(6.33,-3.79,0,0)),
}
proxies={f.__name__:[proxy(0,1.866,0,4.24,.768,4.24),proxy(0,.741,0,1.365,1.482,1.365)] for f in items}
for s in (-1,1):
    proxies["ring"].append(proxy(s*1.766,3.387,0,.472,2.274,.472))
    proxies["signal"].append(proxy(s*1.671,3.523,0,.694,2.546,.694))
    proxies["stop"].append(proxy(s*1.291,3.438,-1.231,.182,2.376,.182))
proxies["ring"].append(proxy(0,5.742,0,3.433,1.016,.407))
proxies["stop"] += [proxy(0,2.571,-1.222,2.575,.642,.696),proxy(0,4.703,-1.188,3.367,.31,1.722)]
proxies["tower"] += [proxy(0,3.208,-1.714,1.43,1.916,1.43),proxy(0,4.982,-1.714,1.796,1.632,1.796)]
proxies["windsock"] += [proxy(-1.37,3.616,-.618,.412,2.732,.412),proxy(.076,5.227,-.618,3.03,.735,.541)]
proxies["balloon"] += [proxy(0,2.626,-1.615,1.589,.752,1.173),proxy(0,5.214,-1.615,2.173,2.572,2.173)]
route=[(-10.461,0),(10.428,0)]

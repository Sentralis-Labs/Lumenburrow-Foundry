from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("151932 283254 40527a 667fa3 a4bdd4 e9f9ef 246475 35a7ac 7dddd3 24565e 449673 a4cb65 eec564 fd8338 cb4547 fff3bc".split())
theme=["stylized","iceberg","polar"]


palette.extend("2257aa 458bce 80c5ed afeaf5 dffaff f9ffff 7c97ce 1d3260".split())

title="Stylized Iceberg Coast"
category="structure"


def shelf(w,d,n):
    for z,levels,c in [(0,[(0,.952),(.223,1)],32),(.211,[(0,.977),(.128,1)],34),(.314,[(0,1.012),(.106,.984)],36)]:
        loft([[(w*r*cos(i*2*pi/n),d*r*sin(i*2*pi/n),z+h) for i in range(n)] for h,r in levels],c)


def ice(x,y,z,r,h,lean,c):
    for low,high,u,v,k in [(0,.633,1,.64,c),(.631,.86,.642,.473,35),(.858,1,.479,.113,37)]:
        loft([[(x+t*lean+r*s*cos(i*pi/3),y+.812*r*s*sin(i*pi/3),z+h*t) for i in range(6)]
              for t,s in ((low,u),(high,v))],k)


def spire():
    shelf(1.743,1.667,9)
    ice(-.311,1.118,.388,.578,2.219,.428,33)
    ice(.374,1.137,.39,.367,1.321,.241,34)
    ice(-.872,.852,.38,.274,.861,-.261,38)


def arch():
    shelf(2.117,1.445,12)
    for s in (-1,1):
        ice(s*1.44,0,.397,.517,1.928,-s*.29,33)
    rod((-1.174,0,2.007),(1.174,0,2.007),.281,35,7)
    box(0,0,2.266,2.094,.365,.112,37)
    for j in range(7):
        h=.229+.131*cos(j*3)
        pot(.291*(j-3),-.117,1.843-h,[(0,.012),(h,.091)],34,6)


def ridge():
    shelf(1.981,1.695,10)
    for i in range(5):
        ice((i-2)*.568,1.045,.387,.379,.922+.338*sin(i*2),.146,38 if i%2 else 33)


def beach():
    shelf(1.454,1.603,8)
    for j in range(3):
        box(0,-1.47-.246*j,.173-.054*j,1.424-.246*j,.486,.346-.108*j,35+j)


def hollow():
    shelf(1.857,1.691,12)
    for s in (-1,1):
        for j in range(3):
            ice(1.261*s,.621*j-.691,.394,.391,.642+j*.271,s*.071,34)
    box(0,.188,1.56,2.681,1.51,.263,35)
    box(0,.188,1.719,2.522,1.492,.109,37)


def drift():
    shelf(1.709,1.409,7)
    for j in range(5):
        t=2*pi*j/5
        pot(1.164*cos(t),.936*sin(t),.404,[(0,.209),(.118,.187),(.168,.091)],37,6)


items={
    spire:("Leaning berg","needle",None,(-4.515,2.832,0,0)),
    arch:("Icicle arch","bridge",None,(0,2.832,0,0)),
    ridge:("Blue ice ridge","seracs",None,(4.515,2.832,0,0)),
    beach:("Landing steps","shore",None,(-4.515,-3.136,0,0)),
    hollow:("Seal refuge","lair",None,(0,-2.832,0,0)),
    drift:("Drifting pack ice","snow",None,(4.515,-2.832,0,0)),
}


def base(w,d):
    return proxy(0,.21,0,w,.42,d)


proxies={
    "spire":[base(2.831,2.712),proxy(-.183,1.239,-1.11,1.35,1.638,.621)],
    "arch":[base(3.512,2.308),proxy(0,2.011,0,2.667,.541,.502)]+[proxy(s*1.374,1.08,0,.73,1.32,.683) for s in (-1,1)],
    "ridge":[base(3.29,2.793),proxy(0,.842,-1.041,2.933,.844,.524)],
    "beach":[base(2.376,2.74)]+[proxy(0,.173-.054*j,1.491+.246*j,1.424-.246*j,.346-.108*j,.242) for j in range(3)],
    "hollow":[base(3.036,2.783),proxy(0,1.632,-.188,2.665,.39,1.481)]+[proxy(s*1.26,.928,0,.559,1.016,1.625) for s in (-1,1)],
    "drift":[base(2.789,2.291)],
}
route=[(-6.319,0),(6.731,0)]

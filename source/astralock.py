"""Astralock. Observatory roof kit."""
from math import cos,sin,tau
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
category="structure"
theme=["fantasy","town"]
title="Astralock   /   Star dome"
palette.extend("242641 323454 46446c 535684 6675a4 704136 97603e cc8548 efb95c ffdf99 288082 86ddd7".split())
sides=(-1,1)


def arc(i,r,s,z,h,c):
    loft([[(x*cos(a),x*sin(a),k) for x,k in [(r,z),(r,z+h),(s,z+h),(s,z)]]
          for a in (i*tau/16,(i+1)*tau/16)],c)


def base():
    for i in range(16):
        arc(i,2.237,2.561,0,.121,17)
        arc(i,2.342,2.439,.114,.113,22)
        arc(i,2.218,2.522,.216,.091,24)


def dome():
    for i in range(10):
        loft([[(x*cos(a),x*sin(a),h) for x,h in
               [(2.37,0),(2.291,.662),(1.792,1.39),(1.11,1.92),(.48,2.135),(.48,2.301),
                (1.163,2.082),(1.956,1.49),(2.407,.736),(2.499,0)]]
              for a in (i*tau/16,(i+1)*tau/16)],18+i%2)
        a=i*tau/16
        if i%2==0:
            path=[(2.489,0),(2.414,.736),(1.961,1.49),(1.166,2.082),(.477,2.301)]
            for (r,h),(s,k) in zip(path,path[1:]):
                rod((r*cos(a),r*sin(a),max(h,.054)),(s*cos(a),s*sin(a),k),.046,23,5)


def slit():
    for i in (10,11,14,15):
        loft([[(x*cos(a),x*sin(a),h) for x,h in
               [(2.37,0),(2.291,.662),(1.792,1.39),(1.11,1.92),(.48,2.135),(.48,2.301),
                (1.163,2.082),(1.956,1.49),(2.407,.736),(2.499,0)]]
              for a in (i*tau/16,(i+1)*tau/16)],20)
    for i in (12,14):
        a=i*tau/16
        path=[(2.443,.065),(2.414,.736),(1.961,1.49),(1.166,2.082),(.477,2.301)]
        for (r,h),(s,k) in zip(path,path[1:]):
            rod((r*cos(a),r*sin(a),max(h,.054)),(s*cos(a),s*sin(a),k),.065,24,6)
    pot(0,0,2.161,[(0,.512),(.157,.519),(.269,.245)],22,16)


def platform():
    pot(0,0,0,[(0,2.674),(.141,2.674),(.225,2.586)],17,16)
    for i in range(1,16,2):
        x,y=2.381*cos(i*tau/16),2.381*sin(i*tau/16)
        pot(x,y,.199,[(0,.178),(.213,.184),(.293,.124),(2.014,.121),(2.132,.199),(2.187,.194)],21,8)
        pot(x,y,2.177,[(0,.162),(.11,.177)],24,8)


def telescope():
    pot(0,0,0,[(0,.472),(.097,.488),(.222,.222),(.999,.104),(1.161,.226)],17,10)
    rod((-.259,0,1.136),(.259,0,1.136),.172,22,10)
    rod((0,.658,.978),(0,-.944,1.863),.161,18,12)
    for t in (0,.246,.842,1):
        def p(a):
            return (0,.658-1.602*a,.978+.885*a)
        rod(p(t-.03),p(t+.03),.194,24,12)
    rod(p(1.02),p(1.041),.143,27,12)
    rod(p(-.114),p(.014),.082,21,10)


def chart():
    pot(0,0,0,[(0,.584),(.153,.592),(.242,.246),(.796,.211),(.893,.841),(.952,.834)],21,12)
    pot(0,0,.943,[(0,.751),(.027,.74)],16,16)
    def point(i):
        t=i*tau/22
        r=.078+i*.0098
        return (r*cos(t),r*sin(t),.975)
    for i in range(60):
        rod(point(i),point(i+1),.011,23,4)
        if i%7==0:
            pot(*point(i),[(0,.037),(.037,.024)],25,5)


items={
    platform:("Open rotunda","floor posts",None,(0,0,0,0)),
    base:("Azimuth ring","rotation base",None,(0,0,2.386,0)),
    dome:("Ribbed dome","roof shell",None,(0,0,2.693,0)),
    slit:("Viewing slit","roof aperture",None,(0,0,2.693,0)),
    telescope:("Telescope pier","lens barrel",(.689,1.498,.722),(-1.137,.02,.225,0)),
    chart:("Spiral chart","star table",(1.483,.964,1.488),(1.227,.219,.225,0)),
}
proxies={"platform":[proxy(0,.1125,0,4.311,.225,4.311)]+
         [proxy(2.381*cos(i*tau/16),1.301,-2.381*sin(i*tau/16),.256,2.154,.256) for i in range(1,16,2)]}
route=[(0,2.113),(0,-2.113)]
route_height=1.139

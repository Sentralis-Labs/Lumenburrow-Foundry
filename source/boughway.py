"""Boughway. Trail through the forest giants."""
from math import sin, cos, tau
from source.mesh import box, pot, rod, loft, palette
from source.collision import box as proxy

palette.extend("4a3029 714237 97543a bd7c45 e4b269 536443 84994c abbe61".split())
title="Boughway   /   Deep woods"
category="structure"
sides=(-1,1)


def log():
    for k in range(11):
        a=k*tau/22
        b=(k+1)*tau/22
        r=1.332+.049*(k%3)
        loft([[(u*cos(t),y,1.214+u*sin(t)) for u,t in [(.984,a),(r,a),(r,b),(.984,b)]]
              for y in (1.25,-1.22-.063*(k%3))],16+k%3)
        loft([[(u*cos(t),y,1.214+u*sin(t)) for u,t in [(.981,a),(r-.05,a),(r-.05,b),(.981,b)]]
              for y in (-1.215-.063*(k%3),-1.275-.063*(k%3))],19+k%2)
    for i in sides:
        for j in range(4):
            box(i*1.16,0,.154+.303*j,.397+.061*(j%2),2.551,.308,16+j%3)
        rod((i*1.119,.261,1.801),(i*1.609,.419,2.352),.216,17,7)
    for j in range(3):
        pot(-.333+j*.296,.582-j*.453,2.482,[(0,.344),(.162,.414),(.231,.193)],21+j%2,7)


def roots():
    for i in sides:
        points=[(i*1.226,0,.017),(i*1.142,-.042,.753),(i*1.233,.067,1.593),
                (i*.842,.07,2.342),(i*.461,0,2.644),(0,0,2.727)]
        for j,(a,b) in enumerate(zip(points,points[1:])):
            r=.291-.028*j
            rod(a if j else (i*1.226,0,.055),b,r,17,7)
            if j<4:
                pot(b[0],b[1],b[2]-r*.89,[(0,.7*r),(.88*r,1.07*r),(1.8*r,.77*r)],17,7)
        for j in sides:
            rod((i*1.139,0,.721),(i*1.634,j*.517,.134),.131,16,6)
        pot(i*1.192,0,0,[(0,.503),(.391,.288)],16,7)
        pot(.538*i,0,2.68,[(0,.416),(.237,.327),(.333,.128)],22,7)
        rod((i*.624,0,2.747),(i*.546,-.287,2.021),.032,21)


def bridge():
    for j in range(11):
        box(0,.256*(j-5),.412,1.428,.247,.096,18+j%2)
    for i in sides:
        for j in sides:
            pot(.656*i,1.314*j,0,[(0,.096),(1.456,.084)],16,7)
        for j in range(10):
            y=.256*(j-5)
            def cord(t):
                return (.66*i,t,1.083+.153*t*t)
            rod(cord(y),cord(y+.256),.042,20,6)
            rod((.661*i,y,.351),cord(y),.023,19)
        box(i*.596,0,.336,.093,2.766,.078,16)


def trail():
    pot(0,0,0,[(0,.137),(.423,.094),(1.961,.073)],16,7)
    for j in range(3):
        i=1 if j!=1 else -1
        h=1.693-.394*j
        ring=[(-.251,-.137),(.661,-.137),(.823,0),(.661,.137),(-.251,.137)]
        loft([[(i*x,y,h+t) for x,t in ring[::i]] for y in (-.063,-.143)],18+j)
        for u in (.249,.419):
            for k in sides:
                rod((u*i,-.159,h+k*.071),((u+.077)*i,-.159,h),.024,8)
    pot(0,0,1.902,[(0,.145),(.188,.017)],21,7)


def marker():
    pot(0,0,0,[(0,.454),(.233,.492),(.394,.307)],6,7)
    pot(.021,0,.327,[(0,.287),(.517,.276),(.731,.169)],7,6)
    pot(.022,0,1.001,[(0,.244),(.111,.231),(.156,.113)],22,7)
    for i in sides:
        rod((.022,-.257,.614),(.174*i+.022,-.251,.748),.042,8)
        pot(i*.316,-.266,.258,[(0,.169),(.097,.154)],21,7)


def stones():
    for j in range(4):
        x=.116*(-1)**j
        y=(j-1.5)*.811
        pot(x,y,0,[(0,.407),(.161,.401),(.245,.343)],6+j%2,7)
        pot(x+.291,y,.145,[(0,.137),(.12,.077)],22,6)


items={
    log:("Hollow log","bark tunnel",None,(0,-.82,0,0)),
    roots:("Root arch","vines entrance",None,(0,1.804,0,0)),
    bridge:("Rope bridge","forest footbridge",None,(3.162,.584,0,-14)),
    trail:("Switchback post","chevrons route",(.216,1.949,.22),(-2.672,-2.033,0,19)),
    marker:("Moss waystone","direction stone",(.621,.991,.598),(1.961,-1.911,0,-12)),
    stones:("Stream crossing","stepping stones",None,(-3.29,.499,0,18)),
}
proxies={
    "log":[proxy(i*1.126,1.018,0,.478,2.036,2.578) for i in sides]+[proxy(0,2.378,0,1.961,.65,2.562)],
    "roots":[proxy(i*1.159,1.143,0,.556,2.286,.52) for i in sides]+[proxy(0,2.587,0,1.939,.627,.548)],
    "bridge":[proxy(0,.392,0,1.429,.136,2.819)]+[proxy(i*.655,.879,0,.108,.861,2.796) for i in sides],
    "stones":[proxy(.116*(-1)**j,.1225,(1.5-j)*.811,.583,.245,.593) for j in range(4)],
}
route=[(0,2.744),(0,-2.599)]

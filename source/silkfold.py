"""Silkfold. Plum and saffron cloth shop."""
from source.mesh import box,pot,rod,palette
from source.collision import box as proxy
title="Silkfold   /   Draper's shop"
category="structure"
palette.extend("462937 764234 aa6641 dca365 632943 ad4060 e68475 f7cc77 15515e 368687 ece1be".split())
dyes=[20,21,22,23,24,25]
sides=(-1,1)


def cubby():
    box(0,.248,.945,1.89,.063,1.89,16)
    for i in range(4):
        box(0,-.021,.036+.606*i,1.89,.532,.072,17)
        box((i-1.5)*.606,-.021,.946,.072,.522,1.884,18)
    for i in range(3):
        for j in range(3):
            for k in range(3):
                x=(i-1)*.606+(.124*(2*k-1) if k<2 else 0)
                z=j*.606+.1865+.203*(k==2)
                rod((x,-.317,z),(x,.212,z),.124,dyes[(i*2+j+k)%6],8)
                rod((x,-.329,z),(x,-.316,z),.047,19,6)


def counter():
    box(0,0,.435,1.67,.766,.87,17)
    box(0,0,.899,1.817,.883,.081,19)
    for i in range(5):
        x=.334*(i-2)
        box(x,-.045,.952,.321,.814,.032,dyes[i])
        h=.259+.131*(i%3)
        box(x,-.442,.966-h/2,.321,.029,h,dyes[i])
        for j in range(2):
            box(x,-.459,1.001-h+.037*j,.316,.011,.015,26)


def carousel():
    pot(0,0,0,[(0,.352),(.117,.297),(.231,.112),(.958,.063)],17)
    from math import sin,cos,tau
    for j in range(3):
        r=.42-.069*j
        z=.236+.268*j
        pot(0,0,z,[(0,r),(.064,r)],18)
        for i in range(7):
            x=(r-.092)*cos(i*tau/7)
            y=(r-.092)*sin(i*tau/7)
            pot(x,y,z+.064,[(0,.077),(.144,.076)],dyes[(i+j)%6],8)
            pot(x,y,z+.204,[(0,.042),(.039,.041)],19,6)
    pot(0,0,.944,[(0,.094),(.073,.082),(.14,.009)],23,8)


def measure():
    for s in sides:
        box(.899*s,0,.408,.135,.505,.816,17)
        box(.899*s,0,.057,.266,.652,.114,18)
    box(0,0,.237,1.793,.113,.116,16)
    box(0,0,.852,2.124,.67,.092,19)
    box(0,-.196,.902,2.023,.134,.011,23)
    for j in range(41):
        box((j-20)*.05,-.221,.909,.009,.109 if j%5==0 else .049,.006,16)
    rod((-.893,.126,1.002),(.504,.126,1.002),.112,24,10)
    for x in (-.751,.379):
        rod((x,.126,1.002),(x+.069,.126,1.002),.119,26,10)


def panel():
    for s in sides:
        box(.571*s,0,.895,.083,.087,1.79,17)
        box(.571*s,0,.044,.164,.568,.088,18)
    box(0,0,1.672,1.324,.112,.118,19)
    box(0,0,1.027,1.014,.057,1.223,24)
    for j in range(3):
        for i in range(3):
            x=.312*(i-1)
            z=1.031+.364*(j-1)
            for s in sides:
                for t in sides:
                    rod((x+.118*s,-.043,z),(x,-.043,z+.147*t),.019,23 if i!=j else 22)
            box(x,-.051,z,.053,.047,.076,26)


def awning():
    for s in sides:
        box(1.523*s,0,1.314,.119,.119,2.628,17)
        box(1.523*s,0,.132,.297,.284,.264,18)
        rod((1.523*s,0,1.92),(1.523*s,-.704,2.317),.069,19)
    box(0,-.704,2.321,3.228,.118,.104,17)
    box(0,0,2.569,3.23,.11,.094,17)
    for i in range(9):
        x=.361*(i-4)
        c=21 if i%2==0 else 26
        for j in range(8):
            box(x,-.101*j,2.645-.034*j,.359,.113,.071,c)
        box(x,-.746,2.287,.358,.052,.227,c)
        rod((x,-.777,2.193),(x,-.722,2.193),.174,c,10)


items={
    cubby:("Bolt cubby","rolls shelves",(1.89,1.89,.56),(-1.558,1.513,0,0)),
    counter:("Swatch counter","striped cloth",(1.787,.944,.823),(-1.671,.103,0,0)),
    carousel:("Thread carousel","spools stand",(.636,.981,.636),(-1.162,-1.285,0,0)),
    measure:("Measuring bench","ruler fabric",(2.119,.897,.658),(1.821,-1.291,0,0)),
    panel:("Pattern panel","sample diamond",(1.173,1.722,.157),(1.731,1.43,0,0)),
    awning:("Silk awning","canopy entrance",None,(0,-2.337,0,0)),
}
proxies={"awning":[proxy(s*1.523,1.314,0,.129,2.628,.129) for s in sides]}
route=[(0,3.71),(0,-1.587)]

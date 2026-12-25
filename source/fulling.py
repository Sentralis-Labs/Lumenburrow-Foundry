"""Medieval Fulling Mill. Twin eccentric cams and a shared pivot shaft."""
from math import sin,cos,pi,tau
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy

theme=["medieval","textiles","rural"]
palette.extend("392437 693638 995138 cf8451 eab773 27394a 4f7680 9ababa f4dfae 23767b 40a49a 91304a c5514d c69c51 e6c983 586386".split())

title="Medieval Fulling Mill"
category="structure"
lift=.105+.22*cos(pi/16)
heel=.08+(.105**2+.22**2+2*.105*.22*cos(pi/16))**.5
pitch=1+heel


def wheel():
    rod((-.439,0,1),(.439,0,1),.227,17,12)
    for s in (-1,1):
        rod((s*.336,0,1),(s*.407,0,1),.248,22,12)
        for j in range(12):
            a=j*tau/12
            b=a+tau/12
            rod((s*.283,.748*cos(a),1+.748*sin(a)),(s*.283,.748*cos(b),1+.748*sin(b)),.071,18,6)
            if j%2==0:
                rod((s*.283,0,1),(s*.283,.782*cos(a),1+.782*sin(a)),.054,19,6)
    for j in range(12):
        a=j*tau/12
        loft([[(x,r*cos(a)-t*sin(a),1+r*sin(a)+t*cos(a)) for x,r in
               [(-.352,.702),(.352,.702),(.352,1),(-.352,1)]] for t in (-.046,.046)],19 if j%3 else 20)


def camshaft():
    z=lift
    rod((-2.15,0,z),(1.226,0,z),.085,17,12)
    for s in (-1,1):
        x=.415*s
        rod((x-.107,0,z+s*.105),(x+.107,0,z+s*.105),.22,22,16)
        rod((x-.12,0,z),(x+.12,0,z),.122,19,10)
        rod((s*.94,0,z),(s*1.106,0,z),.113,23,10)


def stock():
    box(0,.094,1,.244,2.012,.16,18)
    box(0,-.819,.662,.276,.239,.683,17)
    box(0,-.819,.185,.438,.386,.37,19)
    for z in (.076,.301):
        box(0,-.819,z,.464,.404,.052,22)
    box(0,.986,1.198,.282,.223,.259,21)
    rod((-.166,0,1),(.166,0,1),.142,20,10)


def stand():
    for s in (-1,1):
        x=s*1.012
        box(x,0,.084,.267,2.262,.168,17)
        for y,h in ((0,pitch),(.726,1)):
            box(x,y,h*.5,.178,.184,h,18)
            box(x,y,h,.232,.278,.27,22)
            rod((x-.144,y,h),(x+.144,y,h),.085,29,10)
        rod((x,-.93,.127),(x,0,1.181),.071,19,6)
    rod((-1.19,0,pitch),(1.19,0,pitch),.077,21,12)
    box(0,.726,.164,2.133,.19,.201,18)


def trough():
    box(0,0,.105,1.656,1.174,.21,17)
    for s in (-1,1):
        box(.778*s,0,.284,.102,1.17,.48,18)
        box(0,.544*s,.273,1.512,.092,.459,18)
        for t in (-1,1):
            box(.703*s,.544*t,.288,.074,.117,.45,22)
    for j in range(6):
        box(0,(j-2.5)*.161,.302,1.427,.161,2*(heel-.302),25+j%2)


def sluice():
    box(0,0,.049,1.001,3.143,.098,17)
    for s in (-1,1):
        box(s*.466,0,.267,.092,3.143,.534,18)
        for y in (-1.416,-.644,.644,1.416):
            box(s*.521,y,.325,.087,.125,.65,17)
            box(s*.521,y,.578,.108,.156,.062,22)
    box(0,0,.189,.873,3.128,.185,25)
    for i in range(5):
        box((i-2)*.143,(-1)**i*.67,.281,.043,.946,.018,26)


items={
    stand:("Bearing frame","pivot cradle",None,(0,0,0,0)),
    camshaft:("Opposed camshaft","eccentric axle",None,(0,.726,1-lift,0)),
    wheel:("Race wheel","paddle drive",None,(-1.82,.726,0,0)),
    stock:("Fulling stock","tilting hammer",None,[(x,0,heel,0) for x in (-.415,.415)]),
    trough:("Cloth bed","wet wool vat",(1.66,.52,1.174),(0,-.829,0,0)),
    sluice:("Timber millrace","water channel",(1.09,.5,3.143),(-1.82,.726,-.134,0)),
}
proxies={"stand":[proxy(x,.72,0,.242,1.44,2.23) for x in (-1.012,1.012)]}
route=[(-3,2.017),(2,2.017)]

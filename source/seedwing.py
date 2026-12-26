from source.mesh import box,pot,rod,loft,palette
from math import cos,sin,pi
palette.extend("222336 403745 744837 96583d c1844a e6ac64 f5e2b9 fff4dc 1e4945 2f7253 60a056 90ba50 cbd964 e58781 f68737 9b899c".split())
theme=["cozy","fairy","postal"]

def bun(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,.49*r),(.816*h,r),(1.677*h,.745*r),(2*h,.301*r)],c,n)


title="Cozy Fairy Couriers"
category="animal"


def courier(c,hair,wing,w,h,hat,load,skin):
    for s in (-1,1):
        bun(s*.073,-.032,.049,.067,.049,18,6)
        rod((s*.073,0,.051),(s*.059,0,.229),.042,skin,6)
        # Folded leaves with a fine raised midrib.
        for end,tip,r in [(w,h,.099),(w-.03,.199,.069)]:
            dx,dz=end-.067,tip-.344
            length=(dx*dx+dz*dz)**.5
            loft([[(s*(.067+t*dx+k*dz/length),.073+.087*t+d,.344+t*dz-k*dx/length) for k,d in [(0,-b),(size,0),(0,b),(-size,0)]][::s] for t,size,b in [(0,.024,.017),(.64,r,.039),(1,.011,.008)]],wing)
            rod((s*.067,.062,.344),(s*end,.153,tip),.011,22,4)
        rod((s*.108,0,.371),(s*.129,-.188,.317),.049,c,6)
        bun(s*.129,-.188,.317,.041,.05,skin,5)
    pot(0,0,.153,[(0,.174),(.167,.112),(.223,.137),(.27,.076)],c,9)
    bun(0,0,.542,.178,.162,skin,9)
    bun(0,.039,.608,.193,.167,hair,8)
    for s in (-1,1):
        bun(s*.069,-.151,.544,.022,.029,16,5)
        rod((s*.125,0,.537),(s*.222,.015,.588),.041,skin,5)
        bun(s*.138,-.061,.606,.053,.091,hair,5)
    box(0,-.17,.489,.054,.024,.012,19)
    if hat=="leaf":
        rod((-.142,0,.681),(.193,0,.831),.069,26,6)
    elif hat=="cap":
        pot(0,0,.665,[(0,.229),(.071,.178),(.176,.035)],29,9)
        bun(.062,-.083,.762,.046,.031,23,5)
    elif hat=="bud":
        for i in range(5):
            a=i*2*pi/5
            bun(.079*cos(a),.079*sin(a),.761,.067,.109,c,5)
    elif hat=="hood":
        pot(0,0,.636,[(0,.193),(.141,.159),(.251,.019)],c,8)
    elif hat=="sun":
        pot(0,0,.659,[(0,.226),(.033,.228),(.061,.147),(.146,.092)],21,8)
    else:
        for s in (-1,1):
            rod((s*.041,0,.71),(s*.119,0,.831),.019,18,5)
            bun(s*.119,0,.831,.036,.034,21,5)
    if load=="letter":
        box(0,-.194,.314,.241,.049,.15,23)
        for s in (-1,1):rod((s*.105,-.219,.377),(0,-.219,.307),.009,20,4)
        bun(0,-.223,.307,.026,.025,29,5)
    elif load=="basket":
        pot(0,-.182,.216,[(0,.081),(.141,.137)],20,8)
        for x in (-.062,.027):bun(x,-.19,.36,.052,.052,30,5)
    elif load=="box":
        box(0,-.198,.316,.226,.165,.203,20)
        box(0,-.198,.318,.036,.175,.213,23)
        box(0,-.198,.325,.231,.174,.038,23)
    elif load=="scroll":
        rod((-.182,-.213,.341),(.182,-.213,.341),.054,22,8)
        rod((-.024,-.213,.341),(.024,-.213,.341),.061,29,8)
    elif load=="lamp":
        pot(0,-.212,.193,[(0,.11),(.041,.109)],18,8)
        bun(0,-.212,.306,.115,.098,28)
        pot(0,-.212,.377,[(0,.129),(.058,.045)],18,8)
    else:
        bun(0,-.224,.286,.127,.127,31,7)
        pot(0,-.224,.388,[(0,.052),(.054,.05)],18,6)


def maple():
    courier(25,18,27,.318,.61,"leaf","letter",21)


def coral():
    courier(29,21,22,.284,.711,"cap","basket",20)


def iris():
    courier(31,17,29,.336,.573,"bud","box",22)


def spruce():
    courier(24,19,28,.25,.718,"hood","scroll",20)


def amber():
    courier(30,18,21,.331,.522,"sun","lamp",22)


def moth():
    courier(29,22,31,.322,.678,"feelers","bottle",21)


items={
    maple:("Maple letter carrier","leaf",(.391,.778,.419),(-1.814,1.516,0,0)),
    coral:("Toadstool gleaner","fruit basket",(.387,.799,.45),(0,1.516,0,0)),
    iris:("Iris parcel runner","package",(.398,.839,.468),(1.814,1.516,0,0)),
    spruce:("Spruce herald","scroll",(.377,.865,.457),(-1.814,-1.516,0,0)),
    amber:("Marigold lamplighter","lantern",(.413,.787,.493),(0,-1.516,0,0)),
    moth:("Dusk moth apothecary","potion",(.392,.828,.473),(1.814,-1.516,0,0)),
}
route=[(-3.611,0),(3.66,0)]

"""Cozy Rabbit Family. Six static domestic poses."""
from source.mesh import box,pot,rod,loft,palette
from math import cos,sin,pi
palette.extend("222336 403745 744837 96583d c1844a e6ac64 f5e2b9 fff4dc 1e4945 2f7253 60a056 90ba50 cbd964 e58781 f68737 9b899c".split())
theme=["cozy","rabbit","burrow"]

def bun(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,.49*r),(.621*h,.951*r),(1.269*h,r),(1.791*h,.699*r),(2*h,.301*r)],c,n)


title="Cozy Rabbit Family"
category="animal"


def head(y,z,r,c,spread,lift,sleep=False):
    bun(0,y,z,r,.899*r,c,10)
    for s in (-1,1):
        # Long tapered ears with a separate pink inner stripe.
        dx=spread*(1 if s>0 else .74)
        dz=lift*(1 if s<0 else .84)
        def stalk(t,d):
            return (s*r*(.372+dx*t),y+r*(.23*t-d),z+r*(.517+dz*t))
        rod(stalk(0,0),stalk(1,0),r*.24,c,7)
        bun(*stalk(1,0),r*.236,r*.24,c,6)
        rod(stalk(.116,.185),stalk(.953,.185),r*.105,29,6)
        if sleep:
            rod((s*.231*r,y-.912*r,z),(s*.566*r,y-.789*r,z+.085*r),.039*r,16,5)
        else:
            bun(s*.409*r,y-.853*r,z+.066*r,.117*r,.158*r,16,6)
            bun(s*.443*r,y-.942*r,z+.117*r,.039*r,.048*r,23,5)
        bun(.145*r*s,y-.911*r,z-.178*r,r*.176,r*.146,23,6)
    bun(0,y-1.081*r,z-.106*r,.101*r,.081*r,29,6)


def hind(x,y,r,c):
    for s in (-1,1):
        bun(x*s,y,.56*r,r,.56*r,c,7)


def nibble():
    hind(.162,-.122,.131,22)
    bun(0,0,.229,.26,.228,21)
    head(-.088,.557,.249,22,.42,1.33)
    pot(0,-.351,.131,[(0,.016),(.263,.092),(.314,.081)],30,8)
    for s in (-1,1):
        bun(s*.116,-.28,.311,.079,.107,22,6)
        rod((0,-.355,.415),(.13*s,-.393,.528),.028,26,5)


def doze():
    bun(0,.139,.182,.341,.182,31,10)
    head(-.162,.213,.224,31,1.581,.264,True)
    for s in (-1,1):
        bun(.145*s,-.279,.061,.099,.061,22)
    bun(0,.457,.243,.123,.131,23)


def listen():
    hind(.128,-.077,.109,23)
    bun(0,0,.335,.189,.31,23,8)
    head(0,.714,.202,23,.152,1.78)
    for s in (-1,1):
        rod((s*.137,0,.453),(s*.222,-.127,.296),.065,22,7)
    pot(0,0,.494,[(0,.175),(.097,.196)],25,9)
    box(.109,-.15,.419,.119,.066,.253,26)


def dig():
    hind(.164,.201,.126,19)
    bun(0,.087,.262,.284,.244,20,9)
    head(-.189,.294,.235,20,1.122,.79)
    for s in (-1,1):
        rod((s*.168,-.014,.237),(s*.222,-.344,.068),.068,21,6)
        bun(s*.23,-.366,.055,.124,.055,19)
    bun(0,.345,.407,.119,.136,22)


def kit():
    pot(0,0,0,[(0,.202),(.164,.244),(.197,.248)],20,10)
    pot(0,0,.166,[(0,.257),(.049,.251)],21,10)
    bun(0,0,.198,.216,.127,29)
    head(-.04,.342,.18,23,.778,.884)
    for s in (-1,1):
        bun(.117*s,-.188,.223,.063,.05,23)
    for x in (-.052,.052):
        bun(x,-.221,.103,.061,.045,26,6)


def gather():
    hind(.191,-.051,.144,21)
    bun(0,.026,.371,.272,.317,22,8)
    head(-.013,.799,.268,21,.927,1.407)
    for s in (-1,1):
        rod((s*.207,0,.486),(s*.247,-.262,.423),.068,21,6)
    pot(0,-.311,.175,[(0,.174),(.218,.254),(.254,.261)],19,9)
    for x,y in [(-.114,-.301),(.107,-.269),(0,-.429)]:
        bun(x,y,.454,.096,.106,29,6)
        rod((x,y,.531),(x+.038,y,.619),.016,25,5)


items={
    nibble:("Carrot nibbler","eating snack",(.454,.742,.47),(-2.126,1.631,0,0)),
    doze:("Dozing lop","rest closed",(.623,.391,.703),(0,1.641,0,0)),
    listen:("Listening rabbit","scarf lookout",(.353,.939,.351),(2.168,1.611,0,0)),
    dig:("Digging rabbit","paws tail",(.543,.458,.684),(-2.186,-1.681,0,0)),
    kit:("Basket kit","baby cradle",(.471,.487,.468),(0,-1.614,0,0)),
    gather:("Apple gatherer","basket fruit",(.545,.962,.67),(2.167,-1.611,0,0)),
}
route=[(-3.89,0),(3.91,0)]

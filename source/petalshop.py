"""Village Florist Stall. Two-metre pitch with a working lane behind."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("39243a 66393e a6553b d08555 f0b46e ffe4ad 833454 c53550 f16a69 ffa38b 234f43 367559 69a459 b2c654 4aa294 90d5ac".split())
theme=["cozy","village","flowers"]


def rose(x,y,z,r,c):
    pot(x,y,z,[(0,r*.38),(r*.92,r),(r*1.48,r*.709)],c,5)
    pot(x,y-r*.334,z+r*.706,[(0,r*.603),(r*.883,r*.427)],c+1,4)


def spray(x,y,z,r,c):
    pot(x,y,z-r*.58,[(0,r*.434),(r*.617,r),(r*1.24,r*.479)],c,6)


def flower(x,y,z,r,c):
    rod((x,y,z),(x,y,z+1.3*r),.016,26)
    rose(x,y,z+r,r,c)

title="Village Florist Stall"
category="furniture"
categories={"awning":"structure","barrow":"vehicle"}


def posy(x,y,z,s,n=3):
    for i in range(n):
        u=x+s*.098*(i-(n-1)/2)
        h=z+s*(.21+.101*(i%2))
        rod((x,y,z),(u,y,h),.017*s,27)
        rose(u,y,h-.031*s,.099*s,22+i)


def awning():
    for s in (-1,1):
        for t in (-1,1):
            x,y=.882*s,.501*t
            box(x,y,1.179,.106,.104,2.358,18)
            box(x,y,.122,.167,.168,.244,17)
            box(x,y,2.26,.162,.161,.083,20)
        box(0,s*.501,2.266,1.827,.109,.119,19)
        rod((s*.882,-.493,1.878),(s*.423,-.493,2.292),.053,18)
    for i in range(10):
        x=(i-4.5)*.198
        for s in (-1,1):
            loft([[(u,y,z) for y,z in [(0,2.577),(s*.722,2.161),(s*.722,2.216),(0,2.632)]] for u in (x-s*.099,x+s*.099)],21 if i%2 else 23)
            box(x,s*.703,2.107,.195,.061,.146,21 if i%2 else 23)
    box(0,0,2.631,1.993,.111,.081,27)
    for x in (-.73,-.365,0,.365,.73):
        spray(x,-.648,2.181,.247,27)
        rose(x,-.826,2.156,.113,24)


def barrow():
    for s in (-1,1):
        rod((-.438,s*.323,.293),(-.438,s*.435,.293),.293/cos(pi/12),17,12)
        rod((-.438,s*.421,.293),(-.438,s*.452,.293),.229,19,10)
        rod((-.438,s*.45,.293),(-.438,s*.481,.293),.069,20,7)
        box(.551,s*.288,.236,.102,.093,.472,17)
        box(.63,s*.288,.518,1.43,.095,.094,18)
        box(0,s*.341,.658,1.479,.079,.329,30)
        box(s*.711,0,.654,.083,.697,.341,18)
    rod((-.438,-.389,.293),(-.438,.389,.293),.083,17,7)
    box(-.438,0,.387,.121,.713,.19,17)
    box(0,0,.482,1.413,.719,.102,17)
    for j in range(4):
        x=(j-1.5)*.33
        pot(x,0,.524,[(0,.115),(.401,.164)],19+j%2,6)
        posy(x,0,.899,1.14,2+j%2)


def counter():
    box(0,0,.396,1.412,.604,.792,27)
    box(0,0,.811,1.553,.679,.069,20)
    box(0,-.3,.408,1.247,.042,.537,31)
    for x in (-.42,0,.42):
        rose(x,-.326,.263,.156,23)
    box(0,0,.085,1.529,.676,.133,17)
    pot(.439,0,.844,[(0,.113),(.264,.156)],18,7)
    posy(.439,0,1.081,1.137)


def spool():
    for s in (-1,1):
        box(.509*s,0,.592,.078,.317,1.184,18)
        box(.509*s,0,.062,.122,.627,.124,17)
    for j in range(2):
        z=.396+j*.546
        rod((-.583,0,z),(.583,0,z),.051,20,6)
        for i in range(3):
            x=(i-1)*.303
            rod((x-.115,0,z),(x+.115,0,z),.18,22+i+4*j,7)
            box(x,-.165,z-.121,.103,.033,.244,22+i+4*j)


def buckets():
    for x in (-.347,0,.347):
        box(x,0,.062,.347,.467,.124,17)
        pot(x,0,.116,[(0,.131),(.319,.161),(.367,.164)],30,6)
        posy(x,0,.469,1.083,2)


def board():
    for s in (-1,1):
        box(s*.339,0,.068,.104,.593,.136,17)
        rod((s*.339,-.228,.085),(s*.339,.142,1.308),.055,18)
        rod((s*.339,.228,.085),(s*.339,.048,1.112),.047,18)
    box(0,0,.787,.746,.188,.832,18)
    box(0,-.101,.787,.663,.055,.738,26)
    for i,w in enumerate((.441,.319,.417)):
        box(0,-.133,.531+i*.081,w,.02,.023,21)
    for x in (-.128,.125):
        rose(x,-.162,.856,.128,24)


items={
    awning:("Rose awning","striped canopy",None,(0,1.72,0,0)),
    counter:("Posy counter","floral relief",(1.55,.85,.697),(0,1.732,0,0)),
    barrow:("Market barrow","flower cart",(1.514,.936,.934),(-2.699,1.651,0,0)),
    spool:("Ribbon ladder","double spindle",(1.167,1.184,.619),(2.117,1.693,0,0)),
    buckets:("Bouquet buckets","three bunches",(1.071,.827,.467),(-1.74,-1.515,0,0)),
    board:("Florist board","chalk sign",(.766,1.32,.596),(1.998,-1.597,0,0)),
}
proxies={"awning":[proxy(x,1.178,y,.114,2.356,.112) for x in (-.882,.882) for y in (-.501,.501)]+[proxy(0,2.344,0,2,.627,1.491)]}
route=[(-4.108,0),(4.158,0)]

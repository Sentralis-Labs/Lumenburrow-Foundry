"""Ditchward. Moat retaining walls."""
title="Ditchward   /   Moat"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("272737 464555 6b6a73 959092 c4b8a7 59342d 844730 b96a3e d09151 e2b262 883038 c53e39".split())
category="structure"


def wall():
    loft([[(x,y,z) for x in [-1.5,1.5] for y in ([-d,.563] if x>0 else [.563,-d])] for z,d in [(0,1.158),(2.048,.529)]],18)
    box(0,0,2.108,3,1.327,.204,20)
    for i in range(4):
        for j in range(5):
            x=(j-2)*.595
            z=.282+i*.481
            box(x,-1.091+z*.305,z,.571,.18,.437,17+(i+2*j)%3)


def outfall():
    box(0,0,1.017,2.636,1.103,2.034,18)
    box(0,0,2.117,2.636,1.289,.186,19)
    box(0,-.573,.601,1.461,.082,1.012,16)
    rod((0,-.539,1.091),(0,-.626,1.091),.726,16,16)
    for j in range(7):
        x=(j-3)*.199
        h=1.03+(.728**2-x*x)**.5
        box(x,-.636,.092+h/2,.066,.084,h,17)
    for i in range(11):
        a=(i+.5)*pi/11
        rod((.74*cos(a),-.634,1.091+.74*sin(a)),(.954*cos(a),-.634,1.091+.954*sin(a)),.157,19+i%2)
    for s in [-1,1]:
        for j in range(3):
            box(.831*s,-.607,.178+.355*j,.251,.265,.34,19+j%2)


def stakes():
    box(0,0,.159,2.762,.523,.318,21)
    for j in range(9):
        x=(j-4)*.303
        h=1.017+.221*cos(j*3)
        rod((x,.049,.21),(x,-.717,h),.126,22+j%2,7)
        loft([[(x+r*cos(i*pi/3),y+r*sin(i*pi/3)*.722,z+r*sin(i*pi/3)*.692) for i in range(6)] for y,z,r in [(-.705,h-.011,.128),(-.984,h+.309,.012)]],24)


def boom():
    for s in [-1,1]:
        pot(1.934*s,0,0,[(0,.252),(.213,.259),(.307,.151),(1.132,.145),(1.247,.039)],17,8)
    for j in range(14):
        def center(t):
            return ((t-7)*.276,0,.488+.009*(t-7)**2)
        rod(center(j),center(j+1),.052+j%2*.024,16+j%2,6)
    for j in range(5):
        x=(j-2)*.686
        rod((x,-.296,.429+.114*x*x),(x,.296,.429+.114*x*x),.179,22,8)

def flap():
    for j in range(9):
        box((j-4)*.192,0,.758,.19,.141,1.516,22+j%2)
    for s in [-1,1]:
        box(0,-.081,.74+.557*s,1.759,.073,.157,16)
        rod((s*.688,-.131,.205),(s*.381,-.131,1.43),.085,17)
    rod((-1.086,0,1.546),(1.086,0,1.546),.114,17,8)


def turret():
    pot(0,0,0,[(0,1.321),(.301,1.324),(.478,1.138),(3.459,1.11),(3.741,1.316),(3.912,1.323)],18,16)
    for j in range(8):
        a=j*pi/4
        x,y=cos(a),sin(a)
        pot(x*1.088,y*1.088,3.881,[(0,.289),(.556,.264)],19,6)
        rod((x*1.031,y*1.031,2.934),(x*1.129,y*1.129,2.934),.156,16,7)
        rod((x*1.109,y*1.109,2.503),(x*1.109,y*1.109,2.97),.068,16,6)
    pot(0,0,2.083,[(0,1.172),(.127,1.177)],20,16)


items={
    wall:("Battered bank","slope stone",(3,2.21,1.08),(-.174,2.591,0,0)),
    outfall:("Arched drain","outfall grate",(2.63,2.21,1.1),(2.644,2.591,0,0)),
    turret:("Watch round","sentry turret",(2.05,4.132,2.05),(-2.794,2.591,0,0)),
    stakes:("Pointed fence","moat stakes",(2.639,1.165,.749),(-2.413,.072,0,0)),
    boom:("Timber floats","moat chain",(4.066,.826,.393),(1.091,-1.423,0,0)),
    flap:("Drain shutter","sluice gate",(1.703,1.464,.212),(2.491,.039,0,0)),
}
route=[(-4.339,-1.029),(4.331,-1.029)]

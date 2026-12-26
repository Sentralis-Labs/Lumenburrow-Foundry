from source.mesh import loft,faces
from source.mesh import pot,rod,box,palette
from math import sin,cos,pi
palette.extend("201530 592448 9e2949 e1374a ff795e ffaf31 ffe64e fff9d7 194d47 15964e 96d835 31d9ce 333183 7450bb ed559a ffc4bf".split())
theme=["cartoon","phoenix","fire"]


palette.extend("552936 874337 bb6744 e99f52 ffd18e".split())


def ball(x,y,z,r,c,n=6):
    pot(x,y,z-r,[(0,.47*r),(.753*r,r),(1.503*r,.857*r),(2*r,.328*r)],c,n)



from source.collision import box as proxy


def flame(x,y,z,r,h,c):
    loft([[(x+t*t*.41*r+u*cos(k*pi/3),y+u*sin(k*pi/3),z+h*t) for k in range(6)]
          for t,u in ((0,r*.416),(.28,r),(.637,r*.72),(1,.054*r))],c)


title="Cartoon Phoenix Flock"
category="animal"


def firebird(scale,neck,reach,rise,tail,crest,c,d):
    def pt(x,y,z):return x*scale,y*scale,z*scale
    def bead(x,y,z,r,t,n=5):ball(*pt(x,y,z),r*scale,t,n)
    def shaft(p,q,r,t):rod(pt(*p),pt(*q),r*scale,t,5)
    def plume(p,q,r,t):
        x,y,z=p
        u,v,w=q
        loft([[pt(x+(u-x)*j+r*k*cos(a*pi/3),y+(v-y)*j+r*k*sin(a*pi/3),z+(w-z)*j) for a in range(6)] for j,k in [(0,.71),(.52,1),(1,.087)]],t)
    bead(0,.023,.322,.209,c,9)
    bead(0,-.096,.323,.154,d,7)
    shaft((0,-.05,.364),(0,-.142,neck),.112,c)
    bead(0,-.154,neck,.154,c,9)
    loft([[pt(r*cos(a*pi/3),b,z+r*.719*sin(a*pi/3)) for a in range(6)] for b,z,r in [(-.252,neck-.021,.077),(-.374,neck-.057,.014)]],21)
    for s in (-1,1):
        bead(s*.089,-.266,neck+.017,.041,16)
        bead(s*.094,-.298,neck+.034,.013,23,5)
        shaft((s*.079,0,.232),(s*.081,-.033,.052),.037,21)
        bead(s*.081,-.059,.045,.045,21)
        bead(s*.186,.016,.343,.102,c)
        for k in range(4):
            tip=(s*(reach-k*.051),-.041+k*.082,.345+rise-.065*k)
            u,v,w=tip
            loft([[pt(s*.177+t*(u-s*.177),.012+t*(v-.012)+r*cos(a*pi/3),.34+t*(w-.34)+s*r*1.14*sin(a*pi/3)) for a in range(6)]
                  for t,r in ((0,.053),(.562,.082),(1,.008))],c if k%2 else d)
    for k in range(3):
        plume((0,.154,.329),((k-1)*.135,tail+.106*(k%2),.477+.187*(k%2)),.079,d if k%2 else c)
    for j in range(crest):
        a=j-(crest-1)*.5
        plume((a*.032,-.102,neck+.092),(a*.089,-.035,neck+.297-abs(a)*.064),.05,22 if j%2 else d)


def spark():firebird(.634,.507,.313,.123,.274,1,21,19)
def fledgling():firebird(.796,.592,.473,.263,.382,2,20,22)
def dawn():firebird(1.01,.641,.634,.119,.478,3,19,21)
def twilight():firebird(.928,.71,.582,.396,.533,3,29,30)
def solar():firebird(1.046,.736,.523,.557,.479,4,18,22)
def cinder():firebird(.967,.602,.391,-.041,.524,2,28,20)


items={
    spark:("Hearth hatchling","chick",(.272,.391,.312),(-2.24,1.816,0,0)),
    fledgling:("Kindling fledgling","juvenile",(.339,.562,.447),(0,1.816,0,0)),
    dawn:("Dawn glider","glide",(.479,.801,.578),(2.24,1.816,0,0)),
    twilight:("Violet upstroke","upstroke",(.434,.816,.514),(-2.24,-1.816,0,0)),
    solar:("Sun crest display","display",(.463,.951,.571),(0,-1.816,0,0)),
    cinder:("Cinder mantle","mantle",(.446,.732,.542),(2.24,-1.816,0,0)),
}
route=[(-4.141,0),(4.141,0)]

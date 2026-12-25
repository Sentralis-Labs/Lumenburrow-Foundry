"""Street Basketball Court. Small-sided urban pickup game."""
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("142139 243553 44556e 7186a0 b7c8d8 f5eed9 293f83 315592 187d89 37bdbe b94932 f87931 ffcd57 cf3447 982e46".split())
theme=["modern","urban","sport"]
deck=.104

title="Street Basketball Court"
category="structure"


def paint():
    box(0,0,.05,12,10,.1,22)
    box(0,1.954,.101,3.62,4.172,.003,24)
    for s in (-1,1):
        box(5.737*s,0,.101,.526,10,.003,23)
        box(5.45*s,0,.102,.05,9.54,.004,21)
        box(1.84*s,1.954,.102,.06,4.172,.004,21)
        for j in range(4):
            box(s*1.973,.24+j*.818,.102,.231,.074,.004,21)
    for y,w in [(-4.792,10.95),(4.069,10.95),(-.161,3.74)]:
        box(0,y,.102,w,.06,.004,21)

    for s in (-1,1):
        box(s*5.2175,3.475,.102,.055,1.16,.004,21)
    for y,r,n,a in [(-.161,1.84,20,pi),(2.91,5.19,28,pi),(-4.761,1.44,14,0)]:
        def edge(j):
            t=a+j*pi/n
            return [(d*cos(t),y+d*sin(t),z) for d,z in [(r,.099),(r+.055,.099),(r+.055,.104),(r,.104)]]
        for j in range(n):
            loft([edge(j+1),edge(j)],21)


def goal():
    box(0,0,.111,1.012,.671,.222,16)
    box(0,0,1.711,.228,.247,3.422,17)
    box(0,-.036,.967,.447,.447,1.554,23)
    box(0,-.263,.93,.329,.021,.083,28)
    box(0,-.64,3.328,.171,1.346,.188,17)
    for s in (-1,1):
        rod((0,0,2.47),(.571*s,-1.249,3.338),.048,18)
    box(0,-1.284,3.451,1.802,.119,1.065,21)
    for x in (-.299,.299):
        box(x,-1.346,3.273,.044,.014,.454,26)
    for z in (3.068,3.478):
        box(0,-1.346,z,.556,.014,.044,26)
    box(0,-1.432,3.024,.188,.199,.079,26)
    def node(i,r=.241,z=3.05):
        a=2*pi*i/16
        return (r*cos(a),-1.748+r*sin(a),z)
    for i in range(16):
        rod(node(i),node(i+1),.021,27,6)
        if i%2==0:
            for j in (-1,1):
                rod(node(i),node(i+j,.163,2.612),.009,21,4)
            rod(node(i-1,.163,2.612),node(i+1,.163,2.612),.011,20,4)


def cage():
    for s in (-1,1):
        box(1.449*s,0,1.312,.102,.126,2.624,16)
        box(1.449*s,0,2.581,.102,.133,.062,27)
    for z in (.172,1.112,2.491):
        box(0,0,z,2.84,.104,.089,17)
    for j in range(15):
        box((j-7)*.191,0,1.344,.024,.029,2.303,18)
    for i in range(10):
        box(0,.013,.328+i*.219,2.812,.024,.019,18)


def gate():
    for s in (-1,1):
        box(1.322*s,0,1.294,.356,.211,2.588,17)
        for i in range(4):
            box(1.322*s,-.108,.34+i*.142,.331,.028,.063,27)
    box(0,0,2.53,2.948,.217,.271,23)
    for x in (-.54,0,.54):
        for s in (-1,1):
            rod((x+.132*s,-.119,2.6),(x,-.119,2.46),.029,21)


def apron():
    box(0,0,.05,2,5,.1,18)
    for j in range(5):
        box(0,j-2,.101,1.982,.987,.002,19)
    box(-.879,0,.101,.139,5,.006,25)
    for j in range(12):
        box(.743,j*.394-2.166,.101,.249,.111,.006,16)


def lamp():
    pot(0,0,0,[(0,.249),(.278,.236),(.441,.109),(4.514,.081)],17,8)
    box(0,-.434,4.434,.096,.897,.109,18)
    rod((0,0,4.011),(0,-.571,4.424),.037,19,6)
    box(0,-.865,4.423,1.266,.482,.231,16)
    for i in range(5):
        box((i-2)*.239,-.927,4.292,.203,.429,.084,21)
    box(0,0,1.321,.247,.243,.459,18)
    box(0,-.129,1.399,.109,.028,.071,28)


items={
    paint:("Painted half court","arc markings",(12,deck,10),(0,0,0,0)),
    goal:("Basket standard","rim and net",None,(0,4.49,deck,0)),
    cage:("Ball fence","welded mesh",(3,2.624,.133),[(x,4.912,deck,0) for x in (-4.5,-1.5,1.5,4.5)]+[(s*5.883,y,deck,90) for s in (-1,1) for y in (-2.66,.34,3.34)]),
    gate:("Entry gantry","arrow header",None,(0,-4.87,deck,0)),
    apron:("Drained sideline","runoff slots",(2,deck,5),[(s*7,y,0,90-90*s) for s in (-1,1) for y in (-2.5,2.5)]),
    lamp:("Five-panel light","pole and brace",None,[(s*7,4.526,deck,0) for s in (-1,1)]),
}
proxies={"goal":[proxy(0,.875,0,1.012,1.75,.671),proxy(0,2.548,0,.228,1.612,.247),proxy(0,3.451,1.284,1.802,1.065,.119)],
         "gate":[proxy(s*1.322,1.294,0,.356,2.588,.211) for s in (-1,1)]+[proxy(0,2.53,0,2.948,.271,.217)],
         "lamp":[proxy(0,2.257,0,.43,4.514,.43)]}
route_height=deck+.92
route=[(0,5.911),(0,-2.81)]

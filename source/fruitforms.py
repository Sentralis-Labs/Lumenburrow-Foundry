"""Training silhouettes with a shared row clearance and distinct branching habits."""
from source.mesh import box, palette, pot, rod
from math import cos, sin, pi

palette.extend("453135 704233 a96643 dc9b57 ffe5b2 386161 76a39a b8d6bc 993740 db5242 f59f31 394250 315e46 579251 99bb53 e8da74".split())
theme=["cozy","orchard","rural"]

def sprig(x,y,z,s):
    rod((x,y,z),(x+s*.097,y,z+.057),.035,30,5)
    rod((x,y,z+.033),(x-s*.071,y,z+.106),.029,29,5)

title="Trained Orchard Trees"
category="vegetation"


def crown(x,y,z,r,c,fruit=False):
    pot(x,y,z-r*.55,[(0,.47*r),(.37*r,r),(.92*r,.833*r),(1.36*r,.233*r)],c,7)
    if fruit:
        a=y-.745*r
        pot(x,a,z-.48*r,[(0,.048),(.071,.098),(.149,.065)],25,7)
        rod((x,a,z-.351*r),(x+.034,a,z+.042),.013,17,5)


def trunk(h):
    pot(0,0,0,[(0,.201),(.219,.104),(h,.061)],17,8)
    for i in range(4):
        a=i*pi/2
        rod((0,0,.253),(.309*cos(a),.309*sin(a),.062),.059,18,7)


def frame(h):
    for s in (-1,1):
        box(1.06*s,.112,h/2,.088,.09,h,18)
        box(1.06*s,.112,h,.113,.113,.083,22)
    for i in range(3):
        box(0,.098,.666+i*.513,2.14,.047,.051,21)
    box(0,.045,.666,.225,.175,.08,19)


def fan():
    trunk(.73)
    frame(1.929)
    for j in range(-3,4):
        x=j*.324
        z=2.099-.079*j*j
        rod((0,0,.412),(x,0,z),.042,18,7)
        crown(x,0,z,.224,29+j%2,j%2==0)
        crown(x*.641,0,.412+.641*(z-.412),.159,28+j%2)


def tier():
    trunk(2.158)
    frame(2.094)
    for j in range(3):
        z=.666+j*.513
        for s in (-1,1):
            rod((0,0,z),(.956*s,0,z),.048,17,7)
            for k in (1,2,3):
                x=.307*k*s
                rod((x,0,z),(x,0,z+.209),.025,18,6)
                crown(x,0,z+.194,.178,29+(k+j)%2,k==2)


def pleach():
    for s in (-1,1):
        x=s*.722
        pot(x,0,0,[(0,.154),(.156,.1),(2.47,.068)],17,8)
        for i in range(3):
            rod((x,0,1.37+i*.29),(-x,0,1.76+i*.29),.041,18,6)
    for i in range(5):
        for j in range(2):
            crown((i-2)*.434,0,1.745+j*.508,.452,28+(i+j)%3)


def bow():
    trunk(1.661)
    for i in range(5):
        a=i*2*pi/5
        def at(r,z):
            return (r*cos(a),r*sin(a),z)
        peak=at(.58,1.935+.155*(i%2))
        tip=at(1.079,1.27+i*.056)
        rod((0,0,1.143),peak,.086,17,7)
        rod(peak,tip,.053,18,7)
        crown(*peak,.456,29+i%2)
        crown(*tip,.324,28+i%3,True)
        crown(*at(.876,(peak[2]+tip[2])*.5),.331,29+i%2,True)
    crown(0,0,1.902,.571,30)


def stake():
    pot(0,0,0,[(0,.231),(.211,.344),(.361,.281),(.456,.134)],19,9)
    box(.213,0,.887,.065,.073,1.774,18)
    rod((0,0,.353),(-.094,0,1.928),.044,17,7)
    for z in (.77,1.331):
        box(.078,0,z,.374,.127,.066,22)
    for i in range(5):
        x=.26*(-1)**i
        z=1.159+i*.155
        rod((-.061,0,z),(x,0,z+.219),.022,17,6)
        crown(x,0,z+.219,.143,29+i%2)
    crown(-.094,0,1.952,.192,30)


def arch():
    for s in (-1,1):
        x=s*1.184
        box(x,0,1.041,.134,.139,2.082,18)
        box(x,0,.129,.211,.212,.258,21)
        rod((x,0,2.021),(.69*s,0,2.572),.078,17,8)
        rod((.69*s,0,2.572),(0,0,2.652),.079,17,8)
        for i in range(4):
            crown(x,.027,.531+i*.424,.296,28+i%3,i%2==0)
        crown(.954*s,0,2.298,.344,30,True)
        crown(.589*s,0,2.586,.368,29)
    crown(0,0,2.669,.428,28,True)


from source.collision import box as proxy
items={
    fan:("Fan-trained plum","radial espalier",(2.21,1.92,.32),(-3,2,0,0)),
    tier:("Tiered pear","horizontal espalier",(2.21,2.09,.32),(0,2,0,0)),
    pleach:("Pleached apple pair","raised hedge",(1.72,2.43,.37),(3,2,0,0)),
    bow:("Laden apple","drooping boughs",(.34,1.7,.34),(3,-1.93,0,0)),
    stake:("Staked whip","wrapped rootball",(.56,1.67,.47),(-2,-1.7,0,0)),
    arch:("Fruit arch","orchard passage",None,(-4.75,0,0,90)),
}
proxies={"arch":[proxy(1.184*s,1.1,0,.54,2.2,.43) for s in (-1,1)]+[proxy(0,2.565,0,2.6,.53,.48)]}
route=[(-5.83,0),(4.733,0)]

"""Snareway. Spider silk and slate passage."""
title="Snareway   /   The webbed hollows"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("171428 29203a 433455 60516e 70698b b3aacd dee1df 754657 a03b5d e55b52 f9bd63 266064 48b8ab a8f6ce".split())
theme=["fantasy","dungeon"]


def bulb(x,y,z,w,d,h,c,n=8):
    loft([[(x+w*r*cos(i*pi*2/n),y+d*r*sin(i*pi*2/n),z+v*h) for i in range(n)]
          for r,v in [(.464,0),(1,.479),(.862,.755),(.435,1)]],c)

category="structure"


def web(x,y,z,r):
    def p(j,d):
        a=j*pi/4
        return x+r*d*cos(a),y,z+r*d*sin(a)
    for j in range(8):
        rod((x,y,z),p(j,1.05),.022,21,3)
        for d in [.277,.55,.893]:
            rod(p(j,d),p(j+1,d),.015,22,3)
    bulb(x,y,z-.073,.086,.086,.146,29,6)


def bridge():
    for j in range(11):
        y=(j-5)*.218
        box(0,y,.13,2.5,.148,.16,17+j%2)
    for s in [-1,1]:
        x=1.178*s
        box(x,0,.134,.144,2.5,.268,19)
        for j in range(6):
            x=s*(.087+.18*j)
            box(x,0,.231,.177,2.5,.042,20+j%3)
        for j in range(6):
            rod((s*1.085,-1.206+j*.426,.259),(s*.057,-.982+j*.426,.259),.013,22,4)


def pillar(x,y):
    pot(x,y,0,[(0,.467),(.242,.476),(.41,.317),(2.391,.283),(2.526,.421),(2.731,.435)],18,8)
    for i in range(6):
        pot(x,y,.793+.163*i,[(0,.332),(.137,.361-i*.008)],20+i%3,8)


def arch():
    for s in [-1,1]:
        pillar(1.73*s,0)
        rod((1.73*s,0,2.638),(0,0,3.384),.322,18,6)
        rod((s*1.662,-.227,2.593),(0,-.257,2.524),.026,21,3)
    box(0,0,3.386,.371,.679,.592,19)
    rod((0,-.364,3.343),(0,-.234,3.343),.086,28,6)
    web(0,-.264,2.996,.522)


def wall():
    for j in range(5):
        box(0,0,.262+j*.527,2.781,.502,.524,17+j%2)
        for s in [-1,1]:
            box(s*1.236,-.234,.267+j*.527,.351,.377,.524,18+j%2)
    for j in range(8):
        a=j*pi/4
        x,z=1.21*cos(a),1.349+1.21*sin(a)
        rod((x,-.2,z),(x,-.397,z),.057,28,6)
    web(0,-.334,1.349,1.253)


def column():
    pillar(0,0)
    for j in range(13):
        a=j*pi/4
        rod((.384*cos(a),.384*sin(a),.482+.149*j),(.384*cos(a+pi/4),.384*sin(a+pi/4),.631+.149*j),.043,22,4)
    for s in [-1,1]:
        bulb(s*.144,-.322,1.027,.166,.179,.432,28)


def supplies():
    pot(0,0,0,[(0,.089),(.222,.326),(.834,.512),(1.147,.247),(1.498,.061)],20,8)
    box(.071,-.194,.726,.64,.592,.591,23)
    for z in [.484,.952]:box(.071,-.194,z,.672,.619,.072,26)
    for i in range(7):
        z=.384+i*.117
        rod((-.42,-.461,z),(.42,-.496,z+.149),.043,22,4)
    for s in (-1,1):
        box(s*.269,-.467,1.003,.043,.053,.409,22)
    pot(0,0,1.442,[(0,.064),(.915,.046)],21,6)


def cart():
    for s in [-1,1]:
        x=.727*s
        rod((x-.084,0,.45*cos(pi/12)),(x+.084,0,.45*cos(pi/12)),.45,17,12)
        rod((x-.093,0,.45*cos(pi/12)),(x+.093,0,.45*cos(pi/12)),.357,23,12)
        box(x*.779,-.597,.561,.122,2.316,.108,23)
        for i in range(3):box(.591*s,0,.742+i*.212,.11,1.449,.194,23)
    box(0,0,.611,1.27,1.433,.124,18)
    box(0,.644,.898,1.227,.142,.512,23)
    for j in range(4):
        bulb(.237*(-1)**j,-.389+j*.258,.672,.298,.265,.64+j*.064,20+j%3)
    for j in range(7):
        rod((-.597,-.693+.192*j,1.204),(.589,-.524+j*.189,.967),.03,22,3)


items={
    arch:("Web arch","slate gate",None,(0,0,0,0)),
    bridge:("Silk bridge","strand deck",(2.5,.252,2.5),[(0,y,0,0) for y in [-2.5,0,2.5]]),
    wall:("Wall snare","radial web",(2.746,2.623,.576),(-4.045,2.377,0,35)),
    column:("Spun pillar","silk winding",(.716,2.721,.712),(-3.491,-2.015,0,0)),
    supplies:("Supply cocoon","bound chest",None,(3.413,2.011,0,0)),
    cart:("Stranded cart","wrapped cargo",(1.506,1.134,1.473),(3.663,-1.788,0,-28)),
}
proxies={"arch":[proxy(x,1.343,0,.839,2.686,.826) for x in [-1.73,1.73]]+
         [proxy(0,3.021,0,2.685,1.092,.604)]}
route=[(0,3.5),(0,-3.5)]
route_height=1.182

"""Violetwell. Stylized herb garden for fantasy scenes."""
from source.mesh import rod,pot,face,palette,loft
from math import sin,cos,tau
palette.extend("354337 426540 71964a afbe58 b9d38a 513456 a35993 d38397 f1b49e f4d576 d76728 a17ac2".split())
theme=["fantasy","garden"]
title="Violetwell   /   Herbal garden"
category="vegetation"


def leaf(x,y,z,a,d,w,h,c):
    def p(t,s,v):
        return (x+d*t*cos(a)-w*s*sin(a),y+d*t*sin(a)+w*s*cos(a),z+h*t+v)
    edge=[p(0,0,0),p(.43,-1,.021),p(1,0,0),p(.43,1,.021)]
    for i in range(4):
        face([edge[i-1],edge[i],p(.46,0,.049)],c)
        face([edge[i],edge[i-1],p(.46,0,.008)],16)


def base(n,d,w,h):
    pot(0,0,0,[(0,.068),(.084,.047)],16,5)
    for j in range(n):
        leaf(0,0,.032,j*tau/n,d,w,h+.092*(j%2),17+j%2)


def foxglove():
    base(8,.302,.094,.108)
    rod((0,0,.051),(.041,0,1.364),.018,17)
    for j in range(9):
        s=(-1)**j
        z=.587+.082*j
        loft([[(s*x+r*cos(-tau*i/4),r*sin(-tau*i/4),k) for i in range(4)]
              for x,r,k in [(.032*s,.022,z+.097),(.114,.071,z+.059),(.136,.055,z-.024)]],22+j%2)
    pot(.041,0,1.299,[(0,.04),(.132,.013)],23,5)


def angelica():
    base(4,.344,.068,.163)
    pot(0,0,0,[(0,.033),(.827,.021)],17,5)
    for j in range(6):
        a=j*tau/6
        x,y=.267*cos(a),.267*sin(a)
        rod((0,0,.787),(x,y,1.061),.013,18)
        pot(x,y,1.041,[(0,.051),(.037,.109),(.092,.053)],20,4)
    pot(0,0,.768,[(0,.016),(.371,.024),(.409,.113),(.461,.077)],20,5)


def mint():
    base(4,.131,.073,.097)
    for j in range(3):
        x,y=.106*cos(j*tau/3),.106*sin(j*tau/3)
        h=.387+.113*j
        rod((0,0,.041),(x,y,h),.013,17)
        for k in range(4):
            for s in range(2):
                t=.339+k*.209
                leaf(x*t,y*t,.041+(h-.041)*t,j+.78*k+3.142*s,.162-.017*k,.064,.069,17+k%3)


def calendula():
    base(7,.239,.061,.111)
    for s in (-1,1):
        x=.141*s
        z=.439+s*.093
        rod((0,0,.047),(x,0,z),.017,17)
        for j in range(8):
            leaf(x,0,z-.013,j*tau/8,.16,.052,.071,25+j%2)
        pot(x,0,z-.024,[(0,.061),(.051,.072),(.094,.033)],26,6)


def lavender():
    base(5,.218,.031,.188)
    for j in range(5):
        x,y=.211*cos(j*tau/5),.211*sin(j*tau/5)
        h=.527+.163*(j%3)
        rod((0,0,.051),(x,y,h),.013,17)
        pot(x,y,h-.07,[(0,.043),(.072,.069),(.126,.04),(.169,.053),(.278,.018)],27 if j%2 else 22,4)


def valerian():
    base(4,.211,.069,.167)
    rod((0,0,.033),(0,0,.998),.019,17)
    for j in range(4):
        a=j*tau/4
        x,y=.171*cos(a),.171*sin(a)
        z=.81+j*.068
        leaf(0,0,.242+.118*j,a,.26,.061,.103,18)
        rod((0,0,z-.269),(x,y,z),.015,18)
        for s in (-1,1):
            pot(x+s*.044,y,z-.02,[(0,.022),(.061,.069),(.124,.029)],23 if s==1 else 24,3)
    pot(0,0,.964,[(0,.019),(.118,.093)],24,4)


items={
    foxglove:("Foxglove","pink bells",None,(-.888,.749,0,0)),
    angelica:("Angelica","umbel green",None,(.923,.737,0,13)),
    mint:("Mint","paired leaves",None,(.631,-.796,0,-7)),
    calendula:("Calendula","orange blossom",None,(-.774,-.793,0,31)),
    lavender:("Lavender","purple spikes",None,(-1.428,-.073,0,9)),
    valerian:("Valerian","blush clusters",None,(1.384,-.08,0,8)),
}
route=[(0,1.17),(0,-1.11)]

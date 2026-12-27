"""Fictional dry forest succulent understory with spines and angular stems."""
from math import sin, cos, pi
from source.mesh import palette, pot, rod, loft

category = "vegetation"
theme = ["dry forest","savanna","understory"]
D, H, R, C, O, M, W, F, S, T, I, K = range(len(palette),len(palette)+12)
palette.extend("472b29 874331 b55739 d9793a c58d35 e8b657 f5d987 495537 6e773d a5a649 65866b 9eb27d".split())
sides = (-1,1)

title = "Dry Forest Thorny Succulents"


def prickle(x,y,z,a,r,h,c=W,w=.044):
    loft([[(x+(r*t+w*u*d)*cos(a)-w*v*d*sin(a),
            y+(r*t+w*u*d)*sin(a)+w*v*d*cos(a),z+t*h)
           for u,v in [(1,0),(-.6,1),(-.6,-1)]]
          for t,d in [(0,1),(1,.136)]],c)


def crown():
    # Single swollen caudex with two ranks of pale thorns.
    pot(0,0,0,[(0,.227),(.251,.317),(.966,.111),(1.133,.077)],H,7)
    for i in range(8):
        a=i*2.4
        z=.258+.085*i
        r=.286-.023*i
        prickle(r*cos(a),r*sin(a),z,a,.193,.139)
        prickle(0,0,1.04,a,.441,.211+.266*(i%2),K if i%2 else I,.133)
    pot(0,0,1.081,[(0,.092),(.15,.148),(.259,.061)],R,6)


def stars():
    # A pair of linked cushion rosettes with hooked outer leaves.
    rod((-.337,0,.075),(.337,0,.075),.074,H,5)
    for s in sides:
        x=.271*s
        pot(x,0,0,[(0,.178),(.194,.24),(.317,.131)],F,6)
        for i in range(6):
            a=i*pi/3+s*.276
            prickle(x,0,.172,a,.367,.224,T if i%2 else K,.119)
            prickle(x+.291*cos(a),.291*sin(a),.335,a,.049,.169,W,.028)


def fork():
    # Two outward ribs split a triangular stem below bright split buds.
    pot(0,0,0,[(0,.136),(.481,.201),(.637,.142)],F,5)
    for s in sides:
        loft([[(s*x+a*r,b*r,z) for a,b in [(1,0),(-.6,1),(-.6,-1)]]
              for z,x,r in [(.372,.084,.132),(.716,.344,.213),(1.238,.457,.102)]],I)
        for i in range(5):
            d=.341+i*.019
            prickle(s*d,0,.676+i*.103,0 if s>0 else pi,.281,.126,M)
        for j in sides:
            prickle(.448*s,0,1.166,pi*j/2,.073,.256,C,.102)


def necklace():
    # A low, arched chain of linked water-storing segments.
    for i in range(6):
        x=(i-2.5)*.219
        z=.218*sin(i*pi/5)
        pot(x,0,z,[(0,.104),(.149,.176),(.311,.102)],S if i%2 else T,5)
        for s in sides:
            prickle(x,s*.118,z+.134,s*pi*.5,.211,.193,M,.043)
    pot(.552,0,.293,[(0,.083),(.183,.053)],R,5)


def lantern():
    # Branches radiating from a compact trunk carry flared orange calyces.
    pot(0,0,0,[(0,.23),(.368,.123)],H,6)
    for i in range(4):
        a=i*pi/2+.321
        x,y=.443*cos(a),.443*sin(a)
        z=.586+.149*cos(a)
        rod((0,0,.263),(x,y,z),.085,F,5)
        pot(x,y,z-.057,[(0,.107),(.207,.169),(.304,.077)],K,5)
        pot(x,y,z+.238,[(0,.066),(.144,.127)],C,4)
        prickle(.76*x,.76*y,z-.079,a,.229,.094)


def comb():
    # Paddle-shaped fan with exposed ribs along one edge.
    pot(0,0,0,[(0,.257),(.341,.178)],O,6)
    for i in range(7):
        a=(i-3)*.319
        x,z=.746*sin(a),.318+.829*cos(a)
        loft([[(xx+u*r,y+v*r,zz) for u,v in [(1,0),(0,.642),(-1,0),(0,-.642)]]
              for xx,y,zz,r in [(.043*i-.132,0,.224,.051),(x*.79,0,.706*z,.189),(x,0,z,.087)]],
             I if i%2 else K)
        prickle(x,-.007,z-.024,a+1.364,.069,.148,R)


def stalks():
    # Thick, knuckled stems with staggered lateral spikes.
    pot(0,0,0,[(0,.327),(.197,.257)],D,6)
    for i in range(3):
        a=i*2*pi/3+.456
        x,y=.231*cos(a),.231*sin(a)
        h=.641+.197*i
        pot(x,y,.096,[(0,.116),(h*.42,.096),(h*.77,.164),(h,.124)],S if i==1 else I,5)
        for j in range(5):
            b=a-.98+.451*j
            prickle(x+.074*cos(b),y+.074*sin(b),.183+h*.169*j,b,.224,.078,M,.037)
        pot(x,y,.071+h,[(0,.104),(.117,.068)],R,4)


def spiral():
    # A squat corkscrew whose spine line travels up the stem.
    pot(0,0,0,[(0,.238),(.387,.315),(.884,.176)],S,8)
    for i in range(13):
        a=i*.959
        r=.223-.044*(i/13)
        x,y=r*cos(a),r*sin(a)
        z=.105+i*.053
        prickle(x,y,z,a,.241,.154,I if i%2 else K,.094)
        prickle(x+.177*cos(a),y+.177*sin(a),z+.11,a,.153,.094,W,.034)
    pot(0,0,.866,[(0,.136),(.108,.203),(.178,.111)],C,6)


items = {
    crown: ("Thorn crown caudex","tuft",(.392,1.137,.395),(-2.79,1.243,0,0)),
    stars: ("Hooked twin cushions","rosette",None,(-.93,1.243,0,0)),
    fork: ("Forked rib succulent","split bud",(.89,1.127,.272),(.93,1.243,0,0)),
    necklace: ("Rust chain creeper","linked segments",None,(2.79,1.243,0,0)),
    lantern: ("Lantern calyx shrub","flared flower",None,(-2.79,-1.243,0,0)),
    comb: ("Red spine fan","ribs",(1.023,.953,.269),(-.93,-1.243,0,0)),
    stalks: ("Knuckle stem cluster","lateral spines",(.629,.899,.558),(.93,-1.243,0,0)),
    spiral: ("Corkscrew spine stem","spiral bloom",(.466,.929,.469),(2.79,-1.243,0,0)),
}
route = [(-3.75,0),(3.75,0)]

"""Dry woodland grasses with folded blades and angular seed heads."""
from math import sin, cos, pi
from source.mesh import palette, pot, rod, loft

category = "vegetation"
theme = ["dry forest","savanna","understory"]
D, H, R, C, O, M, W, F, S, T, I, K = range(len(palette),len(palette)+12)
palette.extend("472b29 874331 b55739 d9793a c58d35 e8b657 f5d987 495537 6e773d a5a649 65866b 9eb27d".split())
sides = (-1,1)

title = "Dry Forest Grasses and Sedges"


def blade(x,y,z,a,r,h,w,c):
    # Triangular section along the midrib tapers to a fine folded tip.
    outline=[(.42,0),(-.32,1),(-.32,-1)]
    loft([[(x+(r*t+b*w*f)*cos(a)-u*w*f*sin(a),
            y+(r*t+b*w*f)*sin(a)+u*w*f*cos(a),z+t*h)
           for b,u in outline] for t,f in [(0,.45),(.49,1),(1,.091)]],c)


def feet(r=.173):
    pot(0,0,0,[(0,r),(.107,.79*r)],F,6)


def star():
    feet()
    for i in range(9):
        a=i*2.4
        blade(0,0,.062,a,.447+.136*cos(i),.414+.223*sin(a),.059,(I,K,F)[i%3])
    rod((0,0,.044),(.089,.031,1.157),.027,S)
    for i in range(7):
        a=i*2*pi/7
        rod((.087,.031,1.121),(.082+.384*cos(a),.031+.384*sin(a),1.241+.081*sin(i)),.047,M if i%2 else O)


def plume():
    feet(.228)
    for i in range(7):
        blade(0,0,.038,2.39*i,.464,.644+.243*sin(i),.077,(S,T,O)[i%3])
    for i in (-1,0,1):
        x,z=i*.283,1.217-.23*abs(i)
        rod((0,0,.057),(x,0,z),.03,T)
        pot(x,0,z-.067,[(0,.043),(.148,.133),(.382,.081),(.547,.016)],C if i==0 else M,5)


def runner():
    # Three fans at nodes along a creeping rhizome.
    rod((-.489,0,.067),(.493,0,.067),.057,H,5)
    for i in range(3):
        x=(i-1)*.445
        pot(x,0,0,[(0,.116),(.136,.086)],S,5)
        for j in range(5):
            blade(x,0,.061,j*2.34+i,.223+.083*cos(j),.451+.166*sin(4*j+i),.062,[T,I,K,S,F][j])


def nod():
    feet(.187)
    for i in range(6):
        blade(0,0,.041,i*2.399,.373,.516+.223*sin(i),.056,T if i%2 else O)
    for s in sides:
        x,z=.294*s,1.21+s*.148
        rod((0,0,.068),(x,0,z),.033,S)
        rod((x,0,z-.014),(x*1.94,0,z+.148),.032,T)
        rod((x*1.921,0,z+.144),(x*2.14,0,z-.085),.031,O)
        pot(x*2.14,0,z-.439,[(0,.033),(.137,.092),(.394,.027)],H,5)
        pot(x*2.14,0,z-.342,[(0,.098),(.086,.089)],M,5)


def ladder():
    feet(.148)
    rod((0,0,.042),(0,0,1.343),.038,F,3)
    for i in range(6):
        blade(0,0,.026+i*.078,2.4*i,.373,.489,.089,I if i%2 else K)
    for i in range(9):
        z=.664+i*.081
        blade(0,0,z,(i%2)*pi,.329-.023*i,.16,.068,M if i%2 else C)


def crown():
    feet(.194)
    for i in range(3):
        a=i*2*pi/3
        x,y=.285*cos(a),.285*sin(a)
        z=.717+.126*sin(a)
        rod((0,0,.067),(x,y,z),.041,S,3)
        for j in range(4):
            blade(x,y,z-.06,a+pi*j/2,.216,.135,.068,T if j%2 else K)
        pot(x,y,z-.023,[(0,.097),(.133,.027)],C,5)


def wind():
    # A low hummock of salt-dry leaves, all swept to one side.
    pot(0,0,0,[(0,.342),(.179,.261)],H,7)
    for i in range(18):
        a=2.4*i
        blade(.191*cos(a),.191*sin(a),.076,.811*sin(a),
              .494+.084*cos(i),.355+.243*cos(a*2),.067,(M,O,T,S)[i%4])


def club():
    feet(.206)
    for i in range(5):
        a=2*pi*i/5
        x,y=.327*cos(a),.327*sin(a)
        z=.521+.296*cos(a*2+.166)
        rod((0,0,.063),(x,y,z),.034,I,3)
        pot(x,y,z-.043,[(0,.051),(.096,.118),(.223,.073)],M if i%2 else H,4)
        blade(0,0,.069,a+.647,.477,.371,.062,F if i%2 else T)


items = {
    star: ("Fingered star grass","rays",None,(-2.79,1.243,0,0)),
    plume: ("Copper plume tussock","panicles",None,(-.93,1.243,0,0)),
    runner: ("Creeping fan sedge","rhizome",None,(.93,1.243,0,0)),
    nod: ("Drooping reed sedge","pendulous",None,(2.79,1.243,0,0)),
    ladder: ("Ladder spike grass","alternating",None,(-2.79,-1.243,0,0)),
    crown: ("Bracted crown sedge","umbels",None,(-.93,-1.243,0,0)),
    wind: ("Wind swept hummock","lean",None,(.93,-1.243,0,0)),
    club: ("Nut club sedge","heads",None,(2.79,-1.243,0,0)),
}
route = [(-3.75,0),(3.75,0)]

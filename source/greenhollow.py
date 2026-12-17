"""Greenhollow summer woodland. XYZ author space with Z up."""
from math import sin, cos, tau
from source.mesh import pot, rod, loft, palette

title = "Greenhollow   /   Woodland verge"
category = "vegetation"
# Additional foliage, bark and bole swatches follow the shared wood palette.
palette.extend("335642 537b40 82a946 b3c758 f4dfb0 604038 f3a14f".split())


def foliage(x,y,z,r,h,color):
    pot(x,y,z,[(0,r*.56),(h*.33,r),(h*.74,r*.83),(h,r*.36)],color,6)


def oak():
    pot(0,0,0,[(0,.48),(.41,.29),(1.6,.21),(2.45,.13)],21,8)
    for j in range(3):
        a = tau*j/3
        x,y = cos(a),sin(a)
        rod((0,0,1.22+.15*j),(x,y,2.21),.133,21,5)
        foliage(x*.87,y*.87,1.94+.16*j,1.05,1.42,16+j)
    foliage(0,0,2.79,1.25,1.43,18)


def birch():
    pot(0,0,0,[(0,.22),(.27,.142),(2.64,.096),(3.5,.06)],20,7)
    for j in range(6):
        a = -.9+j*2.3
        r = .14-j*.004
        rod((r*cos(a),r*sin(a),.36+.28*j),(r*cos(a+1),r*sin(a+1),.40+.28*j),.035,21)
    for i in (-1,1):
        rod((0,0,1.6),(.58*i,.18*i,2.47),.068,20)
        foliage(.5*i,.13*i,2.10+i*.23,.69,1.58,17 if i<0 else 18)
    foliage(.06,0,2.95,.81,1.86,19)


def stump():
    pot(0,0,0,[(0,.55),(.22,.375),(.68,.34)],21,9)
    for j in range(5):
        a = tau*j/5
        rod((.29*cos(a),.29*sin(a),.42),(.57*cos(a),.57*sin(a),.088),.107,1,5)
    for j,c in enumerate((3,2,3,2)):
        pot(0,0,.68+.006*j,[(0,.31-.066*j),(.007,.31-.066*j)],c,8)
    rod((.21,0,.36),(.50,0,.69),.109,21,5)
    rod((.50,0,.69),(.514,0,.706),.09,3,5)


def log():
    # Tangent height of a rotated octagon.
    z = .32*cos(tau/16)
    rod((-1.15,0,z),(1.15,0,z),.32,21,8)
    for side in (-1,1):
        for j,c in enumerate((3,2,3)):
            x = side*(1.15+j*.007)
            rod((x,0,z),(x+side*.008,0,z),.267-.075*j,c,8)
    rod((-.44,0,.42),(-.70,.02,.82),.113,21,5)
    for j in range(3):
        pot(.04+.28*j,-.06,.53,[(0,.16),(.105,.19),(.165,.08)],17+j%2,5)


def fern():
    for j in range(9):
        a = tau*j/9
        r = .54-.08*(j%3)
        h = .33+.11*(j%3)
        def point(d,w,z):
            return (r*d*cos(a)-w*sin(a),r*d*sin(a)+w*cos(a),z)
        rings = []
        for d,w,z in [(0,.012,.012),(.46,.086,h*.86),(.76,.069,h),(1,.006,h*.8)]:
            rings.append([point(d,w,z),point(d,0,z+.024),point(d,-w,z),point(d,0,z-.012)])
        loft(rings,16+j%4)


def caps():
    for j,(x,y,h,r) in enumerate([(-.215,.05,.32,.21),(.08,.14,.48,.24),(.18,-.15,.205,.16)]):
        pot(x,y,0,[(0,.093),(h,.052)],20,5)
        pot(x,y,h,[(0,r),(.043,r),(.11,r*.64),(.13,r*.28)],9 if j!=2 else 22,6)
        for a in (1,3,5):
            pot(x+r*.52*cos(a),y+r*.52*sin(a),h+.103,[(0,.026),(.016,.022)],8,4)


items = {
    oak: ("Broad oak","canopy tree deciduous",(.52,2.12,.52),(-2.45,1.42,0,0)),
    birch: ("Silver birch","tree pale woodland",(.29,2.55,.29),(2.30,1.68,0,0)),
    stump: ("Ringed stump","wood clearing roots",(.78,.68,.78),(-2.5,-1.18,0,0)),
    log: ("Mossy fallen log","fallen trunk moss",(2.3,.59,.58),(1.99,-1.03,0,-12)),
    fern: ("Star fern","groundcover plant",None,(-1.30,-1.28,0,0)),
    caps: ("Ember caps","toadstool mushrooms fungi",None,(1.18,-1.85,0,0)),
}
route = [(0,2),(0,-2)]

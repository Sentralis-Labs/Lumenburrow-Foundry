from math import sin, cos, tau
from source.mesh import box, rod, loft, palette, pot
from source.collision import box as proxy

palette.extend("323848 475464 667589 8aa4b5 b6cee1 d3e8ed f8f4e8 523630 885036 a7704b c49761 f1af3d e78a25 975343 345565 203442".split())
category = "structure"
theme = ["snow", "cliff", "trail", "mountain"]


def slab(x,y,z,w,d,h,c):
    # Chamfered stone with a small lip of snow above.
    corners=[(-1,-.64),(-.74,-1),(.59,-1),(1,-.52),(1,.76),(.63,1),(-.77,1),(-1,.82)]
    for a,b,s,t,col in ((0,.928,.846,1,c),(.916,1,1,.898,22)):
        loft([[(x+u*w*r/2,y+v*d*r/2,z+k*h) for u,v in corners] for k,r in ((a,s),(b,t))],col)


def stripe(x,y,z):
    box(x,y,z,.154,.143,.279,24)
    box(x,y,z+.071,.173,.168,.096,27)
    box(x,y,z+.143,.191,.184,.06,22)

title = "Elevated Ravine Crossings"


def deck():
    for y in (-.893,.893):
        box(0,y,.979,3,.197,.224,23)
        box(0,y,1.242,2.987,.145,.107,24)
    for i in range(12):
        box((i-5.5)*.25,0,1.129,.25,2.127,.142,25 if i%4 else 26)


def posts(xs,h):
    for y in (-.969,.969):
        for x in xs:
            box(x,y,h/2+1.085,.162,.163,h+.094,24)
            stripe(x,y,h+1.097)


def arches():
    deck()
    for y in (-.963,.963):
        for i in range(9):
            # Segmental masonry arch. Each ring shares a radial joint.
            def section(k):
                a=(k/9-.5)*2.41
                return [(r*sin(a),y+v,r*cos(a)-.477)
                        for r,v in ((1.35,-.181),(1.35,.181),(1.581,.181),(1.581,-.181))]
            loft([section(i),section(i+1)],17+i%3)
        for x in (-1.266,1.266):
            box(x,y,.48,.441,.482,.96,16)
        box(0,y,1.434,2.947,.198,.531,18)
        box(0,y,1.726,2.967,.243,.076,22)


def lattice():
    deck()
    posts((-1.371,0,1.371),.91)
    for y in (-.94,.94):
        box(0,y,2.02,2.94,.127,.123,23)
        for i in range(4):
            x=(i-2)*.689
            for a,b in ((1.236,2.031),(2.031,1.236)):
                rod((x,y,a),(x+.689,y,b),.068,25)
        for x in (-.743,.743):
            box(x,y,.45,.191,.177,.9,23)
            rod((x,y,.203),(x*1.89,y,.926),.083,24)
            rod((x,y,.203),(0,y,.926),.083,24)


def cable():
    deck()
    posts((-1.324,1.324),2.104)
    for y in (-.966,.966):
        box(0,y,1.71,2.703,.116,.093,23)
        for x in (-1.324,1.324):
            slab(x,y,0,.346,.681,.947,17)
        for i in range(-4,4):
            def anchor(j):
                return (.331*j,y,1.968+.077*j*j)
            rod(anchor(i),anchor(i+1),.047,16,6)
            rod((i*.331,y,1.184),anchor(i),.026,19,6)


def forks():
    deck()
    for y in (-.921,.921):
        slab(0,y,0,.663,.743,.496,16)
        for x in (-1.25,-.45,.45,1.25):
            rod((0,y,.312),(x,y,.938),.094,25)
        for x in (-1.398,-.699,0,.699,1.398):
            box(x,y,1.524,.103,.115,.711,24)
        for z in (1.526,1.853):
            box(0,y,z,2.919,.094,.096,27)


def portal():
    deck()
    for x in (-.939,.939):
        for y in (-1.021,1.021):
            box(x,y,1.774,.223,.219,3.548,17)
            box(x,y,2.197,.254,.257,.378,28)
            box(x,y,.278,.402,.393,.556,16)
        box(x,0,3.557,.306,2.449,.203,18)
        box(x,0,3.694,.419,2.622,.081,22)
    for y in (-.954,.954):
        box(0,y,1.652,2.938,.147,.112,24)
        box(0,y,3.49,2.194,.191,.142,23)


def jaw():
    deck()
    for x in (-1.268,1.268):
        box(x,0,.493,.444,2.158,.986,17)
        for y in (-.981,.981):
            rod((x,y,.234),(0,y,.932),.118,23)
            rod((x,y,1.221),(0,y,2.268),.102,23)
    posts((0,),1.325)
    for y in (-.981,.981):
        box(0,y,1.473,2.823,.129,.157,25)
        rod((0,y-.101,2.257),(0,y+.098,2.257),.123,27,8)


def teeth():
    deck()
    for y in (-.944,.944):
        box(0,y,1.489,2.923,.203,.577,16)
        for i in range(5):
            x=(i-2)*.588
            slab(x,y,1.751,.538,.275,.311,18)
        for x in (-1.156,0,1.156):
            box(x,y,.501,.309,.377,1.002,18)
            box(x,y,.139,.54,.526,.278,16)


def harp():
    deck()
    for y in (-.988,.988):
        box(0,y,1.552,.175,.211,3.104,23)
        stripe(0,y,3.212)
        for i in range(1,5):
            x=.323*i
            for sign in (-1,1):
                rod((sign*x,y,1.219),(0,y,1.598+i*.386),.037,27)
        box(0,y,1.708,2.932,.115,.111,24)
        for x in (-.907,.907):
            rod((0,y,.236),(x,y,.926),.11,23)
    box(0,0,.121,.537,2.377,.242,16)


items = {
    cable: ("Suspended cable span", "suspension rope", None,(-4.5,1.5,0,0)),
    portal: ("Paired stone portals", "lintels crossing", None,(-1.5,1.5,0,0)),
    harp: ("Harp stay crossing", "cable mast", None,(1.5,1.5,0,0)),
    teeth: ("Snow merlon span", "crenellated wall", None,(4.5,1.5,0,0)),
    arches: ("Segmental slate arch", "masonry keystone", None,(-4.5,-1.5,0,0)),
    lattice: ("Lattice trestle", "crossed rails", None,(-1.5,-1.5,0,0)),
    forks: ("Fan pier crossing", "braced pier", None,(1.5,-1.5,0,0)),
    jaw: ("King post truss", "timber triangle", None,(4.5,-1.5,0,0)),
}
proxies = {}
for fn in items:
    k=fn.__name__
    proxies[k]=[proxy(0,1.033,0,3,.334,1.683)]
    h={portal:3.39,cable:3.18,harp:3.244,jaw:2.367,arches:1.739}.get(fn,1.954)
    proxies[k]+=[proxy(0,h/2,y,2.897,h,.212) for y in (-.961,.961)]
for x in (-.939,.939):
    proxies["portal"].append(proxy(x,3.596,0,.313,.271,1.687))
route = [(-5.956,-1.5),(5.956,-1.5)]
route_height = 2.13

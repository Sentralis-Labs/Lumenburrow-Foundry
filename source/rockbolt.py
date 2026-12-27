"""Rock Support and Convergence Monitors. Braced gallery and optical alignment markers."""
from math import cos, pi, sin
from source.mesh import box, loft, palette, pot, rod
from source.collision import box as proxy

category = "structure"
palette.extend("202736 313946 49586b 748393 a0b8bf f4e1b4 af6c34 d59542 f9be4c f7dc77 8f3329 e14c2f 23474d 347071 5ba19b 875336 50302c".split())
sides = (-1,1)

title = "Rock Support and Convergence Monitors"
theme = ["mining", "underground", "survey"]


def rib():
    # Jointed narrow steel rib, with a straight bearing for the longitudinal tie.
    box(0,0,2.8,.2,2.34,.248,18)
    box(0,0,2.933,.18,2.388,.043,27)
    for s in sides:
        y = s*1.8
        box(0,s*1.84,.091,.2,.32,.182,16)
        box(0,y,1.143,.2,.24,2.056,18)
        box(.081,s*1.797,1.203,.046,.123,1.924,27)
        for z in (.237,1.338,2.084):
            box(0,s*1.815,z,.232,.27,.119,22)
            rod((.102,s*1.818,z),(.156,s*1.818,z),.035,21,6)
        rod((0,s*1.8,2.107),(0,s*1.076,2.8),.168,18,4)
        box(0,s*1.176,2.769,.2,.212,.248,22)
        rod((.041,s*1.757,1.966),(.041,s*.865,2.748),.055,19,5)


def lagging():
    box(0,.098,.927,2,.124,1.854,17)
    for i in range(8):
        z = .119+i*.232
        box(0,.008,z,1.988,.144,.223,31 if i%3 else 22)
        for s in sides:
            box(s*.814,-.045,z,.069,.078,.064,16)
    for s in sides:
        box(s*.761,-.088,.917,.098,.137,1.785,32)
        for z in (.417,1.613):
            box(s*.761,-.165,z,.265,.062,.223,28)
            rod((s*.761,-.179,z),(s*.761,-.252,z),.078,19,6)
    box(0,-.102,.775,1.38,.116,.734,18)
    for i in range(3):
        box(0,-.139,.514+i*.217,1.189,.025,.048,19)


def tie():
    box(0,0,.146,3.748,.092,.208,18)
    for z in (.037,.252):
        box(0,0,z,3.762,.247,.074,28)
    for s in sides:
        box(s*1.862,0,.145,.076,.276,.29,23)
        for i in range(3):
            x = s*(.269+i*.613)
            box(x,0,.141,.098,.18,.179,29)
            rod((x,-.075,.153),(x,-.129,.153),.046,20,6)


def jack():
    box(0,0,.077,.668,.603,.154,16)
    pot(0,0,.12,[(0,.223),(.168,.223),(.247,.165),(1.276,.165)],27,10)
    for z in (.415,1.292):
        pot(0,0,z,[(0,.197),(.106,.197)],18,10)
    pot(0,0,1.379,[(0,.104),(.946,.104)],20,10)
    for i in range(4):
        pot(0,0,1.503+i*.115,[(0,.109),(.033,.109)],26 if i==3 else 29,10)
    box(0,0,2.303,.333,.273,.183,17)
    for s in sides:
        rod((0,0,2.254),(s*.283,0,2.501),.061,28,5)
    box(0,0,2.529,.792,.354,.142,23)
    rod((0,-.135,.603),(.313,-.325,.905),.044,17,6)
    rod((.257,-.288,.853),(.362,-.363,.958),.062,24,6)


def telltale():
    # Paired registration plates and a staggered witness line.
    for s in sides:
        box(s*.297,0,.281,.293,.096,.562,28)
        for z in (.089,.472):
            rod((s*.319,-.038,z),(s*.319,-.103,z),.048,20,6)
    box(-.071,-.061,.253,.62,.048,.169,21)
    box(.069,-.099,.269,.518,.042,.092,19)
    for i in range(7):
        box((i-3)*.051,-.12,.276,.014,.019,.081 if i%2 else .053,16)
    box(.037,-.136,.278,.029,.021,.179,27)
    box(.268,-.065,.261,.075,.093,.163,23)


def strands():
    # Hanging multi-point displacement indicator.
    box(0,0,1.149,.583,.294,.102,28)
    for i in range(3):
        x = (i-1)*.175
        z = .044+i*.138
        pot(x,0,z,[(0,.073),(.137,.073),(.201,.057)],26+i,8)
        pot(x,0,z+.163,[(0,.041),(.973-z,.041)],20,8)
        for j in range(3):
            pot(x,0,z+.223+j*.086,[(0,.044),(.035,.044)],16,8)
        pot(x,0,1.029,[(0,.076),(.091,.076)],22,8)
    box(-.175,0,.037,.109,.116,.074,24)


def optic():
    for i in range(3):
        a = 2*i*pi/3
        x,y = .445*cos(a),.445*sin(a)
        pot(x,y,0,[(0,.088),(.103,.065)],16,6)
        rod((x,y,.067),(x*.179,y*.179,1.216),.061,24,5)
        rod((x*.748,y*.748,.414),(0,0,.608),.028,17,5)
    pot(0,0,1.152,[(0,.224),(.106,.224)],28,10)
    for x in (-.136,.136):
        box(x,0,1.384,.067,.189,.283,18)
    rod((0,-.311,1.504),(0,.271,1.504),.131,27,10)
    rod((0,-.388,1.504),(0,-.269,1.504),.164,16,10)
    rod((0,-.411,1.504),(0,-.364,1.504),.127,30,10)
    rod((0,.238,1.504),(0,.364,1.504),.09,16,10)
    box(.145,-.121,1.307,.2,.166,.12,20)


def plumb():
    box(0,0,.067,.911,.463,.134,17)
    for s in sides:
        box(s*.363,0,.996,.088,.114,1.827,29)
        rod((s*.377,0,.579),(s*.148,0,.118),.046,28,5)
    box(0,0,1.861,.873,.212,.102,18)
    box(0,.022,.479,.706,.081,.231,21)
    for i in range(9):
        box((i-4)*.067,-.032,.494,.022,.035,.103 if i%2 else .173,16)
    rod((0,-.075,.816),(0,-.075,1.887),.014,20,6)
    pot(0,-.075,.528,[(0,.017),(.207,.147),(.269,.147),(.341,.057)],23,10)
    pot(0,-.075,.709,[(0,.15),(.039,.15)],26,10)


items = {
    rib: ("Jointed gallery rib","support frame",None,[(x,0,0,0) for x in (-2,2)]),
    lagging: ("Bolted timber lagging","rock retaining wall",(2,1.854,.31),[(x,1.52,0,0) for x in (-1,1)]),
    tie: ("Longitudinal roof tie","beam brace",(3.8,.289,.23),(0,.887,2.6,0)),
    jack: ("Telescoping pressure jack","pit prop",(.407,2.586,.418),(.926,.887,0,0)),
    telltale: ("Crack displacement plates","wall monitor ruler",(.85,.548,.092),(-1,1.312,.477,0)),
    strands: ("Three strand roof indicator","extensometer rods",(.506,1.191,.174),(-.214,.887,1.4,0)),
    optic: ("Optical survey head","level tripod",(.591,1.455,.534),(1.197,-1.218,0,0)),
    plumb: ("Pendulum witness frame","plumb reference",(.826,1.873,.229),(-1.115,-1.249,0,0)),
}
proxies = {
    "rib": [proxy(0,1.091,s*1.8,.212,2.182,.236) for s in sides]+
           [proxy(0,2.427,s*1.461,.2,.493,.524) for s in sides]+
           [proxy(0,2.811,0,.197,.248,2.335)],
}
route = [(-2.606,0),(2.606,0)]

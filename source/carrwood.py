"""Woody fen growth, rooted at the bed below a 24 cm waterline."""
from math import sin, cos, pi
from source.mesh import palette, pot, rod, loft

category = "vegetation"
theme = ["fen","wetland","peat"]
D, H, R, C, O, M, W, F, S, T, I, K = range(len(palette),len(palette)+12)
palette.extend("37252a 5f392f 8b5b3a ae7747 b39054 e3bf79 f9e4aa 284a40 436944 749552 7eae7c bccd7e".split())
sides = (-1,1)

title = "Fen Carr Shrubs and Wet Woodland"


def crown(x,y,z,r,h,c,n=5):
    pot(x,y,z,[(0,r*.44),(.472*h,r),(h,r*.383)],c,n)


def stool():
    # Alder stool with radiating new trunks of unequal height.
    pot(0,0,0,[(0,.451),(.414,.264)],H,6)
    for i in range(6):
        a=2.4*i
        x,y=.674*cos(a),.674*sin(a)
        z=1.21+.187*i
        rod((0,0,.236),(x,y,z),.091,R if i%2 else D,5)
        crown(x,y,z-.137,.481,.825,[F,S,T][i%3])


def catkins():
    pot(0,0,0,[(0,.296),(.491,.137)],D,5)
    for i in range(5):
        x=(i-2)*.431
        y=.347*cos(i*2.4)
        z=1.379-.15*abs(i)
        rod((0,0,.266),(x,y,z),.054,H)
        rod((x*.77,y*.77,.248+.766*(z-.245)),(x+.124,y-.327,z+.277),.04,R)
        pot(x,y,z-.098,[(0,.11),(.282,.073)],W,5)
        pot(x+.109,y-.301,z+.223,[(0,.081),(.214,.058)],M,4)


def knee():
    # Crooked coppice trunk with exposed woody knees.
    pot(0,0,0,[(0,.46),(.913,.182)],H,6)
    rod((0,0,.687),(.55,.12,1.746),.172,R,6)
    rod((.49,.114,1.598),(.214,.193,2.723),.132,H,5)
    for i in range(4):
        a=i*pi/2+.44
        x,y=.742*cos(a),.742*sin(a)
        rod((0,0,.579),(x,y,.16),.116,D)
        pot(x,y,0,[(0,.137),(.531,.086)],R,4)
    crown(.345,.166,2.173,1.014,1.157,T,7)
    crown(-.223,-.145,2.029,.702,.99,S,5)
    crown(.347,.024,2.873,.707,.72,I,6)


def gale():
    # A low sweet gale with paired blades along four woody branches.
    pot(0,0,0,[(0,.274),(.415,.164)],H,5)
    for i in range(4):
        a=i*pi*.5+.473
        x,y=.739*cos(a),.739*sin(a)
        rod((0,0,.286),(x,y,.996),.038,R,3)
        for j in range(4):
            t=.397+.191*j
            b=a+1.181*(-1)**j
            loft([[(t*x+.38*u*cos(b)+p*r,t*y+.38*u*sin(b)+q*r,.267+t*.71+.244*u)
                   for p,q in [(1,0),(-.58,.91),(-.58,-.91)]]
                  for u,r in [(0,.051),(.5,.167),(1,.014)]],I if j%2 else T)
        pot(x,y,.964,[(0,.07),(.147,.032)],C,3)


def fall():
    # A living, fallen trunk sends up a line of shoots.
    pot(-.816,0,0,[(0,.483),(.486,.314)],D,7)
    rod((-.947,0,.442),(1.081,0,.233),.201,H,7)
    rod((1.05,0,.235),(1.143,0,.226),.167,M,6)
    for i in range(4):
        x=-.928+i*.506
        y=.212*(-1)**i
        z=1.428-.195*i
        rod((x,0,.399-.045*i),(x+.179,y,z),.072,R)
        crown(x+.149,y,z-.123,.369,.498,S if i%2 else I)
    crown(-.776,-.197,.409,.429,.228,K)


def pollard():
    pot(0,0,0,[(0,.334),(.95,.228),(1.367,.387)],R,7)
    pot(0,0,1.323,[(0,.344),(.121,.332)],O,7)
    for i in range(8):
        a=i*2.4
        x,y=.713*cos(a),.713*sin(a)
        z=2.206+.533*cos(i*2.2)
        rod((.312*x,.312*y,1.272),(x,y,z),.055,H,3)
        crown(x,y,z-.236,.231,.867,[T,K,I][i%3],4)


def snag():
    # Dead birch with a bracket fungus stair and one broken fork.
    pot(0,0,0,[(0,.294),(.73,.189),(2.346,.141)],W,6)
    rod((0,0,1.061),(-.527,0,1.483),.096,D)
    rod((-.502,0,1.451),(-.732,.171,1.973),.082,H)
    rod((0,0,1.807),(.45,.013,2.224),.078,D)
    for i in range(5):
        a=i*.781-3.141
        z=.338+i*.204
        r=.238-i*.021
        pot(.223*cos(a),.223*sin(a),z,[(0,r*.636),(.101,r),(.154,r*.776)],H if i%2 else R,5)
    for i in range(4):
        pot(0,0,1.453+.272*i,[(0,.211-i*.015),(.056,.207-i*.015)],D,6)


def berry():
    # Dense cluster with drooping fruit strings at the edges.
    pot(0,0,0,[(0,.294),(.638,.134)],D,5)
    crown(0,0,.431,.713,.821,F,6)
    for i in range(4):
        a=i*pi*.5+.331
        x,y=.476*cos(a),.476*sin(a)
        crown(x,y,.733,.501,.632+.146*cos(i),S if i%2 else T)
        for j in range(3):
            pot(1.752*x,1.752*y,.637+j*.117,[(0,.102),(.146,.083)],C if j%2 else M,4)


items = {
    stool: ("Alder coppice stool","sprouting",(.887,1.287,.873),(-4.5,1.983,0,0)),
    catkins: ("Bare catkin sprays","winter willow",None,(-1.5,1.983,0,0)),
    knee: ("Knee root tree","crooked",(.73,1.886,.751),(1.5,1.983,0,0)),
    gale: ("Sweet gale spread","shrub",None,(4.5,1.983,0,0)),
    fall: ("Sprouting fallen trunk","nurse log",(2.228,.585,.674),(-4.5,-1.983,0,0)),
    pollard: ("Pollard willow shoots","regrowth",(.598,1.425,.597),(-1.5,-1.983,0,0)),
    snag: ("Bracket birch snag","fungus",(.426,2.321,.417),(1.5,-1.983,0,0)),
    berry: ("Copper berry thicket","fruit",(.994,1.128,.931),(4.5,-1.983,0,0)),
}
route = [(-6.02,0),(6.02,0)]

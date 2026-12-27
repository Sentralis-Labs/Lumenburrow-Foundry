from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("271e39 49294f 80506c c17749 d6a470 f0d9ab fceaca 104543 248174 5ab792 bdc6a0 823442 a64237 eab052 45617a 91b5be".split())
from math import sin,cos,tau

theme = ["botany","magic","scenery"]
category = "structure"


title = "Magical Herbarium and Botanical Diagrams"


def jewel(x,y,z,r,c):
    pot(x,y,z-r,[(0,r*.21),(r*.84,r),(r*1.46,r*.84),(r*2,r*.13)],c,7)


def plinth(r):
    pot(0,0,0,[(0,r*.923),(.067,r),(.167,r*.836),(.201,r*.582)],17,10)
    pot(0,0,.081,[(0,r),(.043,r*.984)],29,10)


def circle(a,r,z):
    return (r*cos(a),r*sin(a),z)


def board(w,h):
    box(0,0,.064,w+.156,.528,.128,17)
    box(0,.017,h/2+.077,w,.107,h,18)
    box(0,-.047,h/2+.077,w-.131,.046,h-.142,21)
    for x in (-w*.454,w*.454):
        box(x,-.048,h/2+.074,.038,.08,h+.095,29)


def leaf(x,y,z,side,c):
    rod((x,y,z),(x+side*.218,y,z+.161),.093,c,6)
    rod((x+.163*side,y,z+.103),(x+side*.277,y,z+.207),.059,c,6)


def fern():
    board(1.133,1.582)
    rod((0,-.067,.246),(0,-.067,1.399),.033,23)
    for i in range(8):
        leaf(0,-.091,.324+i*.126,(-1)**i,24+i%2)
    jewel(0,-.101,1.411,.098,29)


def root():
    board(1.453,1.459)
    jewel(0,-.123,1.146,.174,27)
    for i in range(5):
        x=(i-2)*.186
        rod((0,-.107,1.116),(x,-.093,.786),.036,18)
        rod((x,-.093,.786),(x*1.33,-.093,.341+.109*(i%2)),.028,19)
    for s in (-1,1):
        leaf(0,-.097,1.171,s,24)


def bloom():
    plinth(.493)
    box(0,0,.786,.13,.112,1.34,17)
    rod((0,-.143,1.367),(0,.108,1.367),.817,17,12)
    rod((0,-.157,1.367),(0,-.131,1.367),.747,21,12)
    for i in range(9):
        a=i*tau/9
        rod((0,-.182,1.367),(.573*cos(a),-.182,1.367+.573*sin(a)),.121,27+i%2,6)
    jewel(0,-.238,1.367,.233,29)


def folio():
    box(0,0,.097,1.461,.992,.194,17)
    for s in (-1,1):
        box(s*.337,0,.217,.648,.882,.136,22)
        rod((s*.332,-.328,.288),(s*.332,.312,.288),.022,23)
        for i in range(5):
            y=(i-2)*.106
            rod((s*.332,y,.288),(s*.332+(-1)**i*.181,y+.091,.296),.047,24+i%2,6)
    box(0,0,.251,.041,.931,.132,29)


def cases():
    box(0,0,.719,1.437,.741,1.438,17)
    for i in range(4):
        for j in range(3):
            x=(i-1.5)*.332
            z=.299+j*.419
            box(x,-.377,z,.311,.041,.394,18)
            jewel(x,-.421,z,.118,[25,29,27][(i+j)%3])
    box(0,0,1.479,1.577,.847,.12,29)


def scroll():
    plinth(.561)
    box(0,0,.817,.153,.153,1.414,17)
    for z in (.724,1.748):
        rod((-.845,-.151,z),(.845,-.151,z),.096,29,10)
    box(0,-.088,1.23,1.364,.091,1.045,21)
    for i in range(5):
        x=(i-2)*.243
        h=1.043+i*.114
        rod((x,-.137,.862),(x,-.137,h),.034,24)
        jewel(x,-.147,h,.101,27)


def stand():
    plinth(.621)
    pot(0,0,.167,[(0,.182),(.794,.097),(1.027,.311)],18,8)
    box(0,0,1.191,1.341,.873,.091,17)
    for i in range(4):
        x=(i-1.5)*.316
        box(x,0,1.254,.287,.621,.069,21)
        jewel(x,0,1.322,.118,23+i)
        box(x,-.247,1.297,.161,.046,.033,29)


def vine():
    board(1.388,1.882)
    for i in range(11):
        a=i*.789
        b=a+.789
        x=.294*cos(a)
        z=.266+i*.132
        rod((x,-.096,z),(.294*cos(b),-.096,z+.132),.038,23,6)
        if i%2:
            leaf(x,-.136,z,1 if x>0 else -1,24)
        else:
            jewel(x,-.132,z,.098,29)


items = {
    fern: ("Fern specimen panel","leaf",(1.22,1.68,0.5),(-4.5,2.89,0,0)),
    root: ("Root branching study","bulb",(1.56,1.55,0.51),(-1.5,2.89,0,0)),
    bloom: ("Radial petal chart","flower",(1.45,2.1,0.53),(1.5,2.89,0,0)),
    folio: ("Open leaf folio","book",(1.46,0.31,0.99),(4.5,2.89,0,0)),
    cases: ("Gem fruit index","index",(1.49,1.53,0.81),(-4.5,-2.89,0,0)),
    scroll: ("Bloom calendar scroll","calendar",(1.32,1.82,0.52),(-1.5,-2.89,0,0)),
    stand: ("Seed comparison stand","study",(1.27,1.43,0.94),(1.5,-2.89,0,0)),
    vine: ("Twining vine panel","climber",(1.52,1.97,0.52),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]

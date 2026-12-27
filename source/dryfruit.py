from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("47262b 713a2b 9e4d31 c0703a d49545 f5c978 5a5529 80813c 999851 b8af70 9a3336 d2553c".split())
theme = ["vegetation","dry forest","seeds"]
category = "vegetation"


from math import cos, sin, tau


title = "Dry Forest Pods and Capsules"


def pea(x,y,z,r,c):
    pot(x,y,z,[(0,.46*r),(.77*r,r),(1.63*r,.44*r)],c,6)


def valve():
    for s in (-1,1):
        rod((-.152,0,.039),(.162,s*.069,.096),.044,19,5)
    for i in range(5):
        pea(-.104+.057*i,0,.051+i*.009,.037,22+i%3)
    pot(-.126,0,0,[(0,.019),(.063,.033)],17,5)


def berry():
    for i in range(6):
        a=tau*i/6
        x,y=.069*cos(a),.069*sin(a)
        pea(x,y,0,.049,26+i%2)
        rod((x,y,.049),(0,0,.163),.012,22,3)
    rod((0,0,.156),(.082,.022,.249),.016,17)


def capsule():
    pot(0,0,0,[(0,.056),(.134,.112),(.19,.096)],18,8)
    for i in range(5):
        a=tau*i/5
        x,y=.143*cos(a),.143*sin(a)
        rod((x*.432,y*.432,.173),(x,y,.269),.037,19,4)
        pea(x*.393,y*.393,.181,.036,21)


def bean():
    pot(0,0,0,[(0,.049),(.053,.069),(.097,.039)],17,6)
    for s in (-1,1):
        for i in range(3):
            rod((s*.096*i,0,.041+i*i*.011),(s*.096*(i+1),0,.041+(i+1)**2*.011),.043,18,5)
            pea(s*.096*(i+.5),0,.032+.011*i*i,.049,19)


def lantern():
    pot(0,0,0,[(0,.031),(.138,.137),(.259,.079),(.297,.026)],20,6)
    for i in range(6):
        a=tau*i/6
        x,y=.137*cos(a),.137*sin(a)
        rod((x*.151,y*.151,.021),(x,y,.139),.012,27,3)
        rod((x,y,.139),(x*.19,y*.19,.292),.012,27,3)
    rod((0,0,.269),(-.049,0,.362),.014,17)


def stone():
    pea(0,0,0,.117,26)
    for s in (-1,1):
        rod((0,0,.159),(.119*s,.046,.221),.042,23,4)
    rod((.02,0,.159),(-.047,.013,.257),.021,17,5)
    pea(.112,-.072,.01,.06,19)


def whorl():
    pot(0,0,0,[(0,.052),(.174,.093),(.314,.028)],17,6)
    for j in range(3):
        for i in range(5):
            a=tau*i/5+j*.39
            r=.087-j*.011
            rod((0,0,.043+j*.076),(r*cos(a),r*sin(a),.124+j*.076),.047,18+j,4)


def fig():
    pot(0,0,0,[(0,.074),(.122,.138),(.217,.101),(.274,.033)],26,9)
    rod((0,0,.251),(.057,.03,.346),.019,23)
    for i in range(6):
        a=tau*i/6
        rod((0,0,.208),(.113*cos(a),.113*sin(a),.236),.022,22+i%2,4)
    rod((.049,.03,.317),(.131,.042,.317),.041,24)



items = {
    valve: ("Open bean pod","legume",None,(-3,1.2,0,0)),
    berry: ("Scarlet berry spray","fruit",None,(-1,1.2,0,0)),
    capsule: ("Split woody capsule","seed",None,(1,1.2,0,0)),
    bean: ("Curved joint pod","pea",None,(3,1.2,0,0)),
    lantern: ("Papery lantern husk","husk",None,(-3,-1.2,0,0)),
    stone: ("Stone fruit and pit","pit",None,(-1,-1.2,0,0)),
    whorl: ("Layered cone","cone",None,(1,-1.2,0,0)),
    fig: ("Collared forest fig","fig",None,(3,-1.2,0,0)),
}
route = [(-5.442,0),(5.442,0)]

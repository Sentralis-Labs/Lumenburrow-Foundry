from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("47262b 713a2b 9e4d31 c0703a d49545 f5c978 5a5529 80813c 999851 b8af70 9a3336 d2553c".split())
theme = ["vegetation","dry forest","seeds"]
category = "vegetation"


from math import cos, sin, tau


title = "Dry Forest Seeds and Burs"


def seed(x,y,z,r,c):
    pot(x,y,z,[(0,r*.56),(r*.78,r),(r*1.72,r*.24)],c,6)


def samara():
    seed(0,0,0,.036,17)
    for s in (-1,1):
        rod((0,0,.037),(.137*s,.102,.077),.024,20)
        rod((.071*s,.06,.058),(.16*s,.134,.099),.034,21)
        rod((0,0,.051),(.171*s,.127,.112),.009,19)


def plume():
    seed(0,0,0,.034,18)
    rod((0,0,.051),(.031,0,.163),.009,17,5)
    for i in range(11):
        a=tau*i/11
        rod((.031,0,.161),(.031+.111*cos(a),.111*sin(a),.201+.026*(i%3)),.012,21 if i%2 else 25,3)


def burr():
    seed(0,0,0,.076,22)
    for i in range(9):
        a=tau*i/9
        x,y=.116*cos(a),.116*sin(a)
        rod((x*.376,y*.376,.064),(x,y,.113),.014,23,3)
        rod((x,y,.113),(x*.893,y*.893,.151),.012,20,3)


def sail():
    pot(0,0,0,[(0,.031),(.022,.14),(.037,.119)],21,10)
    seed(.024,0,.021,.054,18)
    for i in range(8):
        a=tau*i/8
        rod((.024,0,.064),(.122*cos(a),.122*sin(a),.031),.009,20,3)


def arrow():
    pot(0,0,0,[(0,.021),(.027,.038),(.134,.017)],19,6)
    for s in (-1,1):
        for i in range(4):
            z=.041+i*.021
            rod((0,0,z),(.064*s,.033,z+.064),.009,21,3)
    rod((0,0,.121),(.022,-.032,.248),.008,22)


def star():
    seed(0,0,0,.057,18)
    for i in range(5):
        a=tau*i/5
        x,y=.127*cos(a),.127*sin(a)
        rod((0,0,.052),(x,y,.087),.037,19,5)
        rod((x*.91,y*.91,.089),(x*1.39,y*1.39,.144),.014,21)


def tumble():
    seed(0,0,0,.063,20)
    for i in range(6):
        a=tau*i/6
        x,y=.153*cos(a),.153*sin(a)
        rod((0,0,.067),(x,y,.053),.019,22,3)
        rod((x,y,.053),(x*.733,y*.733,.158),.016,23,3)
        rod((x*.733,y*.733,.158),(x*.16,y*.16,.221),.013,24,3)


def tassel():
    for i in (-1,0,1):
        x=.048*i
        seed(x,0,0,.032,17+i%2)
        for j in (-1,0,1):
            y=.039*j
            rod((x,0,.036),(x*1.46,y,.176),.014,20,3)
            rod((x*1.46,y,.172),(x*2.071,y*1.707,.231-.038*abs(j)),.009,21,3)



items = {
    samara: ("Twin wing samara","flight",None,(-3,1.2,0,0)),
    plume: ("Parachute tuft","plume",None,(-1,1.2,0,0)),
    burr: ("Hooked seed bur","hook",None,(1,1.2,0,0)),
    sail: ("Papery seed disc","wing",None,(3,1.2,0,0)),
    arrow: ("Barbed grass awn","grass",None,(-3,-1.2,0,0)),
    star: ("Five horn burr","star",None,(-1,-1.2,0,0)),
    tumble: ("Rolling seed cage","tumble",None,(1,-1.2,0,0)),
    tassel: ("Silk tailed trio","silk",None,(3,-1.2,0,0)),
}
route = [(-5.442,0),(5.442,0)]

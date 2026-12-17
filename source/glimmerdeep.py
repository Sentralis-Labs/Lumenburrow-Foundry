"""Glimmerdeep. Cobalt caverns with mint and coral fruiting bodies."""
from math import cos, sin, tau
from source.mesh import rod, pot, loft, palette

title = "Glimmerdeep   /   Cave flora"
category = "vegetation"
palette.extend("302644 514474 304564 358699 7fffe3 dbfff0 ff8989 a94069 b284ee 5bb6b5".split())


def shelf():
    pot(0,.16,0,[(0,.457),(.474,.427),(1.08,.377),(1.36,.245)],17,6)
    for i in range(4):
        x,y=(-1)**i*.184,-.157
        r=.379-.038*i
        z=.287+i*.279
        pot(x,y,z,[(0,r*.42),(.111,r)],20,7)
        pot(x,y,z+.11,[(0,r),(.096,r*.54)],19,7)


def colony():
    for x,y,h in [(-.27,-.122,.48),(.02,.08,.84),(.318,-.07,.362)]:
        r=h*.464
        pot(x,y,0,[(0,r*.48),(h*.34,r*.21),(h,r*.292)],25,5)
        pot(x,y,h*.803,[(0,r*.394),(h*.12,r)],20,6)
        pot(x,y,h*.923,[(0,r),(h*.31,r*.57),(h*.4,r*.18)],19,6)
        pot(x,y,h*1.323,[(0,r*.18),(.024,r*.15)],21,5)


def pods():
    for i in range(4):
        a=tau*i/4
        x,y=.307*cos(a),.307*sin(a)
        h=(.54,.773,.62,.34)[i]
        pot(x,y,0,[(0,.072),(.047,.064)],16,4)
        rod((x,y,.02),(x,y,h),.052,17)
        pot(x,y,h-.1,[(0,.052),(.192,.171),(.32,.116)],23,6)
        pot(x,y,h+.22,[(0,.116),(.119,.086)],22,5)


def fringe():
    pot(0,0,1.20,[(0,.35),(.18,.504),(.27,.472)],18,7)
    for j in range(5):
        a=tau*j/5
        x,y=.301*cos(a),.301*sin(a)
        z=(.41,.216,0,.536,.249)[j]
        rod((x,y,1.24),(x*.62,y*.62,z+.49),.035,19)
        rod((x*.62,y*.62,z+.49),(x,y,z+.17),.024,25)
        pot(x,y,z,[(0,.021),(.122,.088),(.23,.041)],20,5)


def moss():
    pot(0,0,0,[(0,.677),(.167,.571)],18,8)
    for i in range(7):
        a=i*tau/7
        x,y=.412*cos(a),.412*sin(a)
        pot(x,y,.103,[(0,.242),(.172,.123)],19 if i%2 else 25,6)
        pot(x,y,.27,[(0,.068),(.071,.042)],20,4)
    pot(0,0,.135,[(0,.271),(.186,.09)],20,7)


def stalk():
    for i in range(5):
        a=i*tau/5
        x,y=.447*cos(a),.447*sin(a)
        pot(x,y,0,[(0,.085),(.081,.063)],16,5)
        rod((x,y,.065),(0,0,.422),.078,17)
    pot(0,0,.222,[(0,.184),(.417,.116),(1.083,.229)],17,7)
    pot(0,0,1.305,[(0,.228),(.212,.275),(.521,.032)],24,7)
    for j in range(5):
        a=tau*j/5
        rod((.108*cos(a),.108*sin(a),1.006),(.405*cos(a),.405*sin(a),1.554),.066,22)


items = {
    shelf: ("Shelf fungi","bracket mineral wall",(.79,1.25,.81),(-1.82,.97,0,0)),
    colony: ("Cap colony","mushroom cyan",None,(-1.26,-.148,0,0)),
    pods: ("Spore pods","coral bloom",None,(1.24,-.99,0,20)),
    fringe: ("Cave tendrils","ceiling hanging",None,(-.64,1.43,1.17,0)),
    moss: ("Glow moss","groundcover rocks",None,(-1.61,-1.13,0,0)),
    stalk: ("Rooted stalk","violet heart",(.61,1.53,.61),(1.41,.873,0,0)),
}
route = [(0,2),(0,-2)]

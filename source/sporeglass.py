from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("271e39 49294f 80506c c17749 d6a470 f0d9ab fceaca 104543 248174 5ab792 bdc6a0 823442 a64237 eab052 45617a 91b5be".split())
from math import sin,cos,tau

theme = ["botany","magic","scenery"]
category = "structure"


title = "Enchanted Pollen Observatories"


def jewel(x,y,z,r,c):
    pot(x,y,z-r,[(0,r*.21),(r*.84,r),(r*1.46,r*.84),(r*2,r*.13)],c,7)


def plinth(r):
    pot(0,0,0,[(0,r*.923),(.067,r),(.167,r*.836),(.201,r*.582)],17,10)
    pot(0,0,.081,[(0,r),(.043,r*.984)],29,10)


def circle(a,r,z):
    return (r*cos(a),r*sin(a),z)


def diadem():
    plinth(.622)
    for i in range(8):
        a=tau*i/8
        h=1.041+.261*(i%2)
        rod(circle(a,.314,.133),circle(a,.561,.791),.046,29,6)
        rod(circle(a,.561,.791),circle(a,.334,h),.039,29,6)
        jewel(*circle(a,.334,h),.103,25 if i%2 else 21)
    jewel(0,0,.631,.514,19)


def spiral():
    plinth(.549)
    pot(0,0,.147,[(0,.154),(1.616,.048)],17,8)
    last=(0,0,.16)
    for i in range(14):
        a=tau*i/8
        p=circle(a,.479-.013*i,.318+i*.116)
        rod(last,p,.033,29,6)
        jewel(*p,.091,[24,20,25][i%3])
        last=p
    jewel(0,0,1.837,.143,29)


def lens():
    plinth(.531)
    for s in (-1,1):
        rod((0,0,.165),(s*.642,0,.814),.082,17,6)
        rod((s*.642,0,.81),(s*.642,0,1.376),.057,29,6)
    rod((0,-.09,1.373),(0,.09,1.373),.669,29,16)
    rod((0,-.137,1.373),(0,.115,1.373),.589,23,16)
    for i in range(7):
        a=tau*i/7
        jewel(.349*cos(a),-.139,1.373+.349*sin(a),.094,25)
    jewel(0,-.144,1.373,.216,21)


def orrery():
    plinth(.538)
    pot(0,0,.141,[(0,.167),(.902,.082)],29,10)
    jewel(0,0,1.079,.226,17)
    for i in range(7):
        a=tau*i/7
        p=circle(a,.683,1.066+.387*sin(2*a))
        rod((0,0,1.082),p,.039,29,6)
        jewel(*p,.169 if i%2 else .121,25 if i%2 else 20)


def veil():
    plinth(.646)
    for x in (-.433,.433):
        rod((x,0,.13),(x*1.38,0,1.779),.069,17,6)
    rod((-.781,0,1.77),(.781,0,1.77),.077,29,8)
    for i in range(7):
        x=(i-3)*.157
        z=.443+.176*(i%3)
        rod((x,0,1.788),(x,0,z),.023,20,6)
        jewel(x,0,z,.123,24+i%2)
        jewel(x,0,1.318-.179*(i%2),.081,29)


def hour():
    plinth(.487)
    pot(0,0,.168,[(0,.341),(.253,.394),(.73,.062),(1.26,.402),(1.496,.303)],19,10)
    for i in range(4):
        a=tau*i/4
        rod(circle(a,.384,.121),circle(a,.384,1.713),.049,29,6)
    pot(0,0,1.611,[(0,.483),(.144,.487),(.204,.267)],17,10)
    jewel(0,0,1.916,.19,25)


def shell():
    plinth(.622)
    for i in range(6):
        a=tau*i/6
        rod(circle(a,.184,.179),circle(a,.497,.577),.146,24,6)
        rod(circle(a,.497,.577),circle(a,.614,.939),.112,25,6)
        jewel(*circle(a,.618,.986),.129,21)
    pot(0,0,.172,[(0,.123),(.273,.081),(.686,.056)],29,8)
    jewel(0,0,1.117,.319,29)


def dial():
    plinth(.747)
    pot(0,0,.184,[(0,.501),(.193,.666),(.249,.666)],23,12)
    for i in range(12):
        a=tau*i/12
        jewel(*circle(a,.558,.478),.102,20 if i%3 else 29)
    pot(0,0,.427,[(0,.227),(.321,.056)],17,8)
    rod((0,0,.736),(.484,-.361,.653),.038,29,6)
    jewel(0,0,.818,.139,25)


items = {
    diadem: ("Dew crown resonator","crown",(1.21,1.29,1.21),(-4.5,2.89,0,0)),
    spiral: ("Spiral mote gauge","helix",(0.95,1.9,0.95),(-1.5,2.89,0,0)),
    lens: ("Pollen eclipse lens","disc",(1.27,2,0.8),(1.5,2.89,0,0)),
    orrery: ("Orbiting spore map","star",(1.42,1.51,1.43),(4.5,2.89,0,0)),
    veil: ("Seed chime curtain","pendant",(1.36,1.83,0.55),(-4.5,-2.89,0,0)),
    hour: ("Amber bloom hourglass","time",(0.94,2.01,0.94),(-1.5,-2.89,0,0)),
    shell: ("Lotus mote receiver","petal",(1.29,1.42,1.24),(1.5,-2.89,0,0)),
    dial: ("Flower season dial","cycle",(1.46,0.93,1.44),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]

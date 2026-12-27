"""Insulated Dairy Entrances and Cold Air Passages. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("29313d 454955 666c70 89908b a8a999 d3ccb5 f7eacb fef5d7 132637 233e5c 3d6481 5a463d 885841 b68656 e5ae5a b06038".split())
theme = ["medieval","farm","cellar"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Insulated Dairy Entrances and Cold Air Passages"


def frost():
    for x in (-1.21,0,1.21):
        box(x,0,.069,.319,3,.138,17)
    for i in range(11):
        box(0,(i-5)*.272,.168,3,.259,.104,27+i%2)
    for s in sides:
        for i in range(5):
            box(s*1.355,(i-2)*.586,.087,.163,.489,.137,25)


def fleece():
    box(0,0,1.272,3,.222,2.544,20)
    for i in range(10):
        x = (i-4.5)*.262
        box(x,-.133,1.256,.26,.122,2.309,22)
        for z in (.367,1.198,2.07):
            rod((x,-.183,z),(x,-.229,z),.057,28,6)
    for x in (-1.373,1.373):
        box(x,-.138,1.239,.148,.166,2.478,27)
    box(0,0,2.519,3,.298,.162,24)


def curtain():
    for s in sides:
        x = s*1.239
        box(x,0,1.204,.522,.28,2.408,18)
        for i in range(4):
            u = s*(.938+.087*i)
            w = .131+i*.042
            loft([[(u+t*w,y,z) for t,y in [(-1,-.253-.023*i),(1,-.253-.023*i),(1,-.168),(-1,-.168)]]
                  for w,z in [(w,.141),(.089,1.344),(.181,2.368)]],24+i%3)
        box(s*1.182,-.216,1.342,.556,.281,.111,30)
    box(0,0,2.462,3,.435,.276,27)
    for i in range(11):
        x = (i-5)*.246
        box(x,-.216,2.39,.227,.13,.179,25+i%2)


def shaft():
    for s in sides:
        box(s*1.032,0,1.244,.936,.243,2.488,20)
        box(s*.548,-.08,1.331,.163,.211,2.511,27)
    box(0,.063,1.232,1.103,.083,2.464,16)
    for i in range(10):
        z = .176+i*.237
        loft([[(x,y,z+t) for y,t in [(-.273,-.064),(.069,.034),(.069,.109),(-.273,.011)]]
              for x in (-.547,.547)],25+i%2)
    for z in (.092,2.508):
        box(0,0,z,3,.312,.184,17)


def handwheel():
    box(0,0,.113,.742,.427,.226,17)
    box(0,0,.624,.132,.147,1.071,27)
    rod((0,-.151,1.074),(0,.139,1.074),.143,18,9)
    for i in range(10):
        a,b = tau*i/10,tau*(i+1)/10
        rod((.382*cos(a),-.13,1.074+.382*sin(a)),(.382*cos(b),-.13,1.074+.382*sin(b)),.047,25,6)
        if not i%2:
            rod((0,-.13,1.074),(.379*cos(a),-.13,1.074+.379*sin(a)),.031,28,5)


def grate():
    for y in (-.225,.225):
        box(0,y,.091,2.076,.103,.182,18)
    for i in range(16):
        x = (i-7.5)*.122
        box(x,0,.153,.073,.459,.132,25)
    for x in (-.971,.971):
        box(x,0,.113,.146,.568,.226,28)


def scoop():
    box(0,0,.073,1.447,.533,.146,17)
    for s in sides:
        box(s*.628,0,.471,.116,.489,.866,19)
    for i in range(7):
        x = (i-3)*.17
        rod((x,.076,.113),(x,.076,.698),.04,24,6)
        rod((x,.094,.677),(x,-.181,.889),.048,26,6)
    box(0,-.146,.901,1.291,.203,.099,28)


def plenum():
    box(0,0,.126,3,.412,.252,24)
    for i in range(9):
        x = (i-4)*.31
        box(x,-.201,.148,.217,.069,.116,16)
        for z in (.12,.182):
            box(x,-.237,z,.197,.031,.026,21)
    box(0,0,.297,3,.501,.132,18)


items = {
    frost: ("Ventilated sleeper walk","spruce path",(3,.22,3),[(x,0,0,0) for x in (-3,0,3)]),
    fleece: ("Padded cold wall","insulation wall",(3,2.6,.31),(-3,1.171,0.22,0)),
    curtain: ("Drawn thermal curtains","doorway",None,(0,1.171,0.22,0)),
    shaft: ("Sloped inlet slats","intake side",(3,2.6,.369),(3,1.171,0.22,0)),
    handwheel: ("Damper control wheel","draft adjustment",(.694,1.361,.372),(-3,-1.173,0.22,0)),
    grate: ("Cold return grate","air return",(2.079,.218,.493),(0,-1.177,0.22,0)),
    scoop: ("Low air scoop bank","air intake",(1.34,.933,.492),(3,-1.17,0.22,0)),
    plenum: ("Overhead bypass duct","vent cap",(3,.363,.464),[(x,1.171,2.82,0) for x in (-3,0,3)]),
}
route = [(-4.128,0),(4.128,0)]
route_height = 1.130

proxies = {"curtain":[proxy(s*1.111,1.149,0,.766,2.298,.411) for s in sides]+[proxy(0,2.462,0,3,.276,.411)]}

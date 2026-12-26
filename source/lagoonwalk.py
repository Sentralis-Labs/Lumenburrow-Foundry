"""Lagoon Gondola Landing. Timber and limestone canal furniture."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("151d2c 333245 683e30 95603f b07850 d89d67 f6dca7 fff4ce 1a414d 226477 3e9d99 89d3bc 86263f c53a41 eb9844 ffc84c".split())
theme=["classic","lagoon","gondola"]


title="Lagoon Gondola Landing"
category="structure"


def post(x,y,h,c):
    rod((x,y,0),(x,y,h),.116,c,9)
    for i in range(4):
        z=h*(.25+i*.182)
        rod((x,y,z),(x,y,z+h*.091),.119,23,9)
    pot(x,y,h,[(0,.137),(.078,.141),(.209,.021)],31,9)


def deck():
    for y in (-.601,.601):
        box(0,y,.204,3,.175,.408,18)
    for i in range(12):
        box((i-5.5)*.25,0,.469,.25,1.641,.122,20+i%2)


def pontoon():
    deck()
    for x in (-1.294,1.294):
        post(x,.611,1.929,29)


def stairs():
    for i in range(6):
        box(0,-.926+i*.371,.112*(i+1),3,.371,.224*(i+1),22 if i%2 else 21)
        for x in (-1.398,1.398):
            box(x,-.926+i*.371,.112*(i+1)+.091,.204,.371,.224*(i+1)+.182,19)
    for x in (-1.333,1.333):
        post(x,.873,2.239,25)


def mooring():
    for s in (-1,1):
        post(.562*s,0,2.167+.286*s,25)
    for z in (.406,.661):
        rod((-.556,0,z),(.556,0,z),.079,18,8)
    for i in range(-3,3):
        rod((i*.19,-.097,1.207+.048*i*i),((i+1)*.19,-.097,1.207+.048*(i+1)**2),.029,21,7)


def shelter():
    deck()
    for s in (-1,1):
        for y in (-.602,.602):
            box(s*1.319,y,1.622,.126,.126,2.336,18)
        box(s*1.313,0,2.712,.145,1.914,.138,19)
        for i in range(5):
            box(1.315*s,.126+i*.119,1.812,.139,.126,1.839,28+i%2)
        box(s*1.309,.367,1.742,.169,.639,.139,31)
    for i in range(-5,6):
        box(i*.269,0,2.832,.271,1.906,.161,23 if i%2 else 29)
        box(i*.269,-.907,2.673,.271,.092,.197,23 if i%2 else 29)


def jetty():
    for x in (-.469,.469):
        box(x,0,.141,.142,2.984,.282,18)
    for i in range(15):
        box(0,(i-7)*.2,.343,1.334,.2,.122,19+i%2)
    for x in (-.485,.485):
        pot(x,-1.194,.401,[(0,.144),(.074,.151),(.095,.089),(.312,.089),(.326,.143),(.401,.149)],16,9)


def bridge():
    for i in range(-6,7):
        z=.56-.012*i*i
        box(i*.23,0,z/2,.231,1.506,z,21+i%2)
        for y in (-.71,.71):
            box(i*.23,y,z+.341,.066,.069,.709,24)
            if i<6:
                rod((i*.23,y,z+.681),((i+1)*.23,y,1.241-.012*(i+1)**2),.041,25,8)
    for y in (-.71,.71):
        pot(0,y,1.225,[(0,.108),(.121,.141),(.133,.104),(.424,.141),(.451,.162),(.601,.032)],16,6)
        pot(0,y,1.341,[(0,.126),(.288,.156)],31,6)


items={
    pontoon:("Striped pontoon","red posts",(3,.53,1.64),(-3,2.516,0,0)),
    stairs:("Quay steps","stone treads",(3,.91,2.214),(0,2.516,0,0)),
    mooring:("Paired moorings","blue posts",(1.339,1.76,.214),(3,2.516,0,0)),
    shelter:("Curtained shelter","striped valance",(3,.53,1.64),(-3,-2.327,0,0)),
    jetty:("Low jetty","twin cleats",(1.325,.404,3),(0,-2.327,0,0)),
    bridge:("Lantern bridge","arched rails",(2.991,.519,1.481),(3,-2.327,0,0)),
}
route=[(-5.917,0),(5.941,0)]

from source.mesh import box,rod,loft,pot,palette
from math import sin,cos,pi
palette.extend("161229 28234b 433681 6c51b1 9b78d2 ebb4ed 16638b 16aec5 55eeee 9effed fce6b7 ffba5a fa686a e1397a 8d255a 595879".split())
theme=["retro","arena","laser"]


def globe(x,y,z,r,c,n=8):
    pot(x,y,z-r,[(0,r*.23),(.433*r,r*.829),(r,r),(r*1.673,r*.748),(2*r,r*.241)],c,n)



from source.collision import box as proxy
title="Retro Laser Tag Arena"
category="structure"


def panel(x,y,z,w,d,h,c):
    box(x,y,z+h/2,w,d,h,17)
    for t in (.145,h-.145):
        box(x,y,z+t,w,d+.042,.067,c)
    for s in (-1,1):
        box(x+s*(w/2-.078),y,z+h/2,.088,d+.048,h-.404,19)


def gate():
    for s in (-1,1):
        panel(s*1.25,0,0,.5,.714,2.352,24)
    panel(0,0,2.352,3,.715,.483,29)
    for j in range(7):
        box((j-3)*.214,-.374,2.586,.111,.038,.069,27)


def slot():
    panel(0,0,0,3,.41,.957,29)
    panel(0,0,1.604,3,.41,.689,24)
    for s in (-1,1):
        panel(s*1.127,0,.957,.746,.41,.647,24)


def corner():
    panel(0,.998,0,3,.5,1.934,29)
    panel(1.25,-.251,0,.5,1.998,1.934,24)
    for j in range(3):
        box(-.672+.38*j,.74,1.32-j*.184,.226,.069,.209,28)


def step():
    for j in range(3):
        panel(j-1,0,0,1,.601,.714+.498*j,23+j)


def score():
    for x in (-1.196,1.196):
        panel(x,0,0,.398,.568,2.245,20)
    panel(0,0,2.245,3,.572,1.054,27)
    for s in (-1,1):
        for j in range(5):
            box(s*(.321+j*.19),-.303,2.758,.119,.056,.442,24 if s==1 else 29 if j<3 else 18)


def target():
    panel(0,0,0,3,.669,.752,29)
    panel(0,0,.752,.638,.6,1.567,24)
    for j,c in enumerate([18,29,17,24,17,27]):
        rod((0,-.293,1.579),(0,-.413-j*.032,1.579),.712-j*.118,c,16)


items={
    gate:("Team start gate","entry",None,(-3,2.534,0,0)),
    slot:("Observation slit","window",None,(0,2.534,0,0)),
    corner:("Return corner","cover",None,(3,2.534,0,0)),
    step:("Stepped cover","shield",None,(-3,-2.534,0,0)),
    score:("Team scoreboard","points",None,(0,-2.534,0,0)),
    target:("Beacon target","bonus",None,(3,-2.534,0,0)),
}
proxies={
    "gate":[proxy(s*1.25,1.176,0,.5,2.352,.762) for s in (-1,1)]+[proxy(0,2.5935,0,3,.483,.763)],
    "slot":[proxy(0,.4785,0,3,.957,.458),proxy(0,1.9485,0,3,.689,.458)]+[proxy(s*1.127,1.2805,0,.746,.647,.458) for s in (-1,1)],
    "corner":[proxy(0,.967,-.998,3,1.934,.548),proxy(1.25,.967,.251,.5,1.934,2.046)],
    "step":[proxy(j-1,.357+.249*j,0,1,.714+.498*j,.649) for j in range(3)],
    "score":[proxy(s*1.196,1.1225,0,.398,2.245,.616) for s in (-1,1)]+[proxy(0,2.772,0,3,1.054,.662)],
    "target":[proxy(0,.376,0,3,.752,.717),proxy(0,1.5355,.125,1.411,1.567,.894)],
}
route=[(-5.179,0),(5.179,0)]

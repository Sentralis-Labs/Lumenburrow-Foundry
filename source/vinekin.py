from source.mesh import pot,rod,box,faces,palette
from math import sin,cos,pi
palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])


title="Painted Rainforest Primates"
category="animal"
theme=["painted","primate","rainforest"]


def bead(x,y,z,r,c):
    pot(x,y,z-r,[(0,.44*r),(.92*r,r),(1.69*r,.79*r),(2*r,.37*r)],c,6)


def pose(h,w,r,c,face,hands,eyes=.115):
    paint(0,0,h*.19,[(0,w*.61),(.21*h,w),(.446*h,w*.87),(.617*h,w*.56)],[[c],[c,c,c+1],[c+1]])
    bead(0,-.057,h*.85,r,c)
    bead(0,-.057-r*.48,h*.84,r*.811,face)
    bead(0,-.057-r*1.1,h*.797,r*.23,16)
    for s,(x,y,z) in zip((-1,1),hands):
        bead(s*r*.92,-.048,h*.875,r*.34,c+1)
        bead(s*r*.388,-.057-r*1.114,h*.878,r*eyes,16)
        bead(s*r*.36,-.057-r*(1.114+eyes*.76),h*.888,r*eyes*.29,31)
        box(s*w*.71,-.053,h*.049,w*.53,w*1.07,h*.098,16)
        rod((s*w*.71,0,h*.065),(s*w*.463,0,h*.341),w*.311,c,7)
        elbow=(s*(w*.71+x*.61),y*.403,(h*.56+z)*.51)
        rod((s*w*.601,0,h*.64),elbow,w*.293,c,7)
        rod(elbow,(s*x,y,z),w*.233,c+1,7)
        bead(s*x,y,max(z,.261*w),w*.261,16)


def tail(pts,r,tones):
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        rod(a,b,r,tones[i%len(tones)],6)


def lemur():
    pose(.586,.148,.136,18,31,[(.152,-.17,.214),(.18,-.166,.203)],.21)
    tail([(0,.079,.192)]+[(.18+.24*sin(i*.43),.199+.031*i,.17+i*.082) for i in range(11)],.042,[16,31])


def gibbon():
    pose(.873,.191,.17,22,16,[(.592,-.12,1.145),(.397,-.127,.117)],.16)
    for s in (-1,1):
        rod((s*.132,-.141,.804),(s*.123,-.158,.666),.045,31,7)


def tarsier():
    pose(.354,.11,.118,21,22,[(.154,-.141,.179),(.166,-.132,.207)],.341)
    for s in (-1,1):
        bead(s*.122,-.047,.364,.056,30)
    tail([(0,.05,.116),(-.109,.218,.051),(-.28,.268,.022),(-.32,.141,.029)],.018,[21])


def orangutan():
    pose(1.147,.347,.258,21,20,[(.518,-.3,.091),(.511,-.34,.091)],.15)
    for s in (-1,1):
        bead(s*.18,-.217,.963,.119,20)
    pot(0,-.259,.678,[(0,.05),(.206,.159)],21,7)


def tamarin():
    pose(.44,.115,.102,27,20,[(.186,-.101,.383),(.101,-.144,.228)],.186)
    for i in range(-3,4):
        rod((0,-.039,.368),(.15*sin(i*.573),-.034,.379+.144*cos(i*.573)),.047,22 if i%2 else 27,6)
    tail([(0,.071,.13),(.142,.178,.114),(.246,.271,.061),(.379,.284,.032)],.026,[22])


def mandrill():
    pose(.737,.217,.181,17,19,[(.234,-.251,.066),(.262,-.229,.066)],.128)
    for s in (-1,1):
        rod((s*.055,-.24,.626),(s*.069,-.319,.529),.037,25,7)
    rod((0,-.237,.657),(0,-.356,.531),.039,30,7)
    bead(0,-.217,.467,.092,27)


items={
    lemur:("Ring-tailed lemur","striped tail",(.324,.632,.378),(-2.121,1.627,0,0)),
    gibbon:("Reaching gibbon","long arms",(.411,.893,.409),(0,1.627,0,0)),
    tarsier:("Tarsier","large eyes",(.217,.396,.283),(2.121,1.627,0,0)),
    orangutan:("Orangutan","cheek pads",(.831,1.193,.796),(-2.121,-1.627,0,0)),
    tamarin:("Lion tamarin","golden mane",(.256,.463,.285),(0,-1.627,0,0)),
    mandrill:("Mandrill","striped muzzle",(.51,.78,.555),(2.121,-1.627,0,0)),
}
route=[(-3.932,0),(3.941,0)]

"""Cozy Barnyard Flock. Six species and roles on the farm."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("422c39 764244 a45133 c97549 eba35e ffd579 fff0c3 fffae6 922348 cc4350 f37a57 214d56 377977 73ad90 b2cc65 5c5264".split())
theme=["cozy","farm","poultry"]


def egg(x,y,z,r,c=22):
    pot(x,y,z,[(0,.47*r),(.67*r,r),(1.24*r,.897*r),(2.09*r,.322*r)],c,8)


title="Cozy Barnyard Flock"
category="animal"


def feet(w,h,r):
    for s in (-1,1):
        x=w*s
        rod((x,0,.014),(x,0,h),r*.24,20,6)
        box(x,-.037,r*.15,r*.831,r*1.412,r*.3,20)


def face(y,z,r,c,bill=1):
    pot(0,y,z-r*.818,[(0,.539*r),(.791*r,r),(1.446*r,.811*r),(1.69*r,.367*r)],c,9)
    for s in (-1,1):
        rod((s*.507*r,y-.493*r,z+.14*r),(s*.53*r,y-.873*r,z+.121*r),.145*r,16,7)
    loft([[(-w,d,z-h-.133*r),(w,d,z-h-.133*r),(w,d,z+h-.133*r),(-w,d,z+h-.133*r)] for d,w,h in [(y-.614*r,.421*r,.261*r),(y-(1+.472*bill)*r,(.04 if bill==1 else .339)*r,.048*r)]],20)


def bird(r,c,k):
    pot(0,0,r*.545,[(0,.451*r),(.632*r,r),(1.156*r,.941*r),(1.589*r,.421*r)],c,10)
    for s in (-1,1):
        rod((s*.812*r,-.261*r,1.412*r),(s*.812*r,.679*r,1.335*r),.411*r,k,8)
    feet(.434*r,1.018*r,r*.506)


def hen():
    bird(.263,21,19)
    face(-.216,.562,.152,22)
    for i in range(3):
        egg(0,-.306+.076*i,.659,.051,25)
        rod((0,.146,.361),((i-1)*.078,.377,.581-.043*i),.061,17+i,6)
    egg(0,-.376,.427,.041,25)


def rooster():
    bird(.291,18,27)
    rod((0,-.143,.381),(0,-.251,.718),.149,20,8)
    face(-.251,.744,.168,20)
    for i in range(4):
        egg(0,-.377+.082*i,.837,.069-i*.006,25)
    egg(0,-.448,.569,.055,24)
    for i in range(5):
        x=(i-2)*.079
        a=(x,.461,.779-abs(x))
        rod((0,.141,.402),a,.06,27+i%2,7)
        rod(a,(x,.625,.664-abs(x)),.056,28+i%2,7)


def goose():
    bird(.302,23,22)
    rod((0,-.168,.443),(0,-.393,.756),.126,23,9)
    rod((0,-.393,.698),(0,-.347,1.073),.091,23,9)
    face(-.366,1.094,.131,23,2)
    rod((0,.181,.43),(0,.472,.572),.131,23,7)


def turkey():
    bird(.333,17,31)
    for i in range(9):
        a=(i-4)*.331
        x,z=.581*sin(a),.531+.581*cos(a)
        rod((0,.216,.408),(x,.339,z),.129,18+i%2,7)
        rod((x,.339,z),(1.121*x,.354,z+.08*cos(a)),.126,21,7)
    face(-.282,.673,.17,28)
    egg(.026,-.468,.439,.084,25)


def chick():
    bird(.129,21,22)
    face(-.074,.297,.14,21)
    rod((0,0,.391),(.041,.008,.467),.029,20,6)
    rod((0,.069,.181),(0,.17,.237),.048,21,6)


def mallard():
    bird(.237,31,27)
    pot(0,-.148,.318,[(0,.129),(.154,.142)],17,9)
    pot(0,-.148,.445,[(0,.144),(.038,.138)],23,9)
    face(-.191,.567,.149,28,2)
    for s in (-1,1):
        rod((.053*s,.181,.34),(.104*s,.391,.414),.059,16,7)
        box(.251*s,.079,.34,.071,.165,.051,29)


items={
    hen:("Laying hen","chestnut wing",(.529,.582,.613),(-2.451,1.673,0,0)),
    rooster:("Long tail rooster","arched plumes",(.61,.748,.923),(.094,1.86,0,0)),
    goose:("White goose","long neck",(.635,.746,.907),(2.622,1.789,0,0)),
    turkey:("Fan turkey","banded feathers",(.874,.841,.793),(-2.616,-1.597,0,0)),
    chick:("Downy chick","tuft",(.258,.317,.316),(.136,-1.467,0,0)),
    mallard:("Green head drake","neck band",(.521,.484,.661),(2.517,-1.648,0,0)),
}
route=[(-4.169,0),(4.283,0)]

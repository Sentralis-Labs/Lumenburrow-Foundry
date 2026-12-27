from source.mesh import box, rod, pot, loft, palette
from source.collision import box as proxy

palette.extend("201b34 342b49 574056 855164 b77867 df9c77 f4c684 ffedbb 144957 267780 47ac91 9ccb76 ce535f f2ac53 355575 78c3c7".split())
from math import sin,cos,tau

theme = ["stylized","tapir","scenery"]
category = "structure"


title = "Stylized Tapir Pools and River Margins"


def bank(c):
    pot(0,0,0,[(0,1.06),(.109,1.211),(.191,1.186),(.249,1.122)],c,11)
    pot(.087,-.065,.227,[(0,.892),(.045,.879)],25 if c==24 else 19,9)


def plant(x,y,h):
    for i in range(6):
        t=tau*i/6
        z=.179+h*(.76+.131*(i%3))
        mid=x+.226*cos(t),y+.226*sin(t),.42+z*.32
        rod((x,y,.217),mid,.091,26,6)
        rod(mid,(x+.381*cos(t),y+.381*sin(t),z),.057,27 if i%2 else 26,6)


def stone(x,y,z,r,h,c):
    pot(x,y,z,[(0,r*.79),(.42*h,r),(.836*h,r*.753),(h,r*.388)],c,7)


def wallow():
    bank(20)
    for i in range(6):
        t=tau*i/6
        stone(.831*cos(t),.754*sin(t),.166,.229,.166+.111*(i%3),18+i%2)
    for i in range(3):
        pot(.063+i*.192,-.239,.239,[(0,.091),(.09,.066)],20,7)


def shade():
    bank(24)
    for i in range(3):
        x=(i-1)*.537
        rod((x,.656,.181),(x+.126,.463,1.43),.119,18,7)
        stone(x+.132,.291,1.301,.626,.586+.144*(i%2),24+i)
    plant(-.771,.129,.813)


def mineral():
    bank(20)
    for i in range(5):
        x=(i-2)*.346
        h=.366+.082*((i*3)%5)
        stone(x,.314,.153,.32,h,21)
        stone(x,.314,.117+h,.151,.146,23)
    plant(-.581,-.424,.619)


def fruit():
    bank(20)
    rod((-.81,.341,.384),(.841,.28,.347),.198,17,8)
    for i in range(7):
        x=(i-3)*.219
        stone(x,-.079-.137*(i%2),.245,.14,.246,28+i%2)
    plant(.631,.352,1.133)


def hollow():
    bank(20)
    for x in (-.683,.683):
        stone(x,.021,.168,.43,.916,18)
    rod((-.744,.093,.966),(.801,.128,1.014),.274,17,8)
    for i in range(5):
        x=(i-2)*.372
        stone(x,.071,1.131,.344,.401,24+i%3)


def ford():
    bank(24)
    for i in range(5):
        x=(i-2)*.411
        stone(x,.129*cos(i*1.641),.147,.241+.041*(i%2),.219+.043*i,30)
    plant(.182,.788,.67)


def reed():
    bank(24)
    for i in range(7):
        t=i*.439+.15
        x,y=.913*cos(t),.886*sin(t)
        h=.97+.21*(i%3)
        rod((x,y,.151),(x-.109,y,h),.037,26,6)
        stone(x-.109,y,h-.133,.091,.327,29)
    plant(-.714,-.302,.946)
    plant(.647,-.29,.735)


def cascade():
    bank(24)
    for i in range(3):
        x=(i-1)*.608
        stone(x,.452,.119,.507,1.068+.248*(i%2),30)
    for i in range(4):
        x=(i-1.5)*.118
        rod((x,.386,1.361),(x,-.144,.264),.107,31,6)
        stone(x,-.19,.25,.146,.14,22)
    plant(.846,.116,.932)


items = {
    wallow: ("Muddy wallow","bath",(2.14,0.39,2.13),(-4.5,2.89,0,0)),
    shade: ("Broadleaf shade pool","canopy",(2.12,1.89,2.11),(-1.5,2.89,0,0)),
    mineral: ("Salt lick outcrop","salt",(2.14,0.82,2.12),(1.5,2.89,0,0)),
    fruit: ("Fallen fruit patch","forage",(2.13,0.56,2.12),(4.5,2.89,0,0)),
    hollow: ("Calf cover log","nest",(2.18,1.45,2.11),(-4.5,-2.89,0,0)),
    ford: ("Shallow stone ford","water",(2.19,0.46,2.11),(-1.5,-2.89,0,0)),
    reed: ("Reed lined pool","rush",(2.19,0.43,2.14),(1.5,-2.89,0,0)),
    cascade: ("Rock seep pool","spring",(2.21,1.18,2.14),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]

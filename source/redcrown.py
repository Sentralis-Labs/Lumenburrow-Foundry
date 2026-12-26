"""Pomegranate Orchard. Raised planting and picking equipment."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("402d32 684032 8c5337 a66a40 cb8551 e5ad6d fbe4a3 fff0ce 254732 3e713f 73a044 acbb51 253f51 487583 bd2139 f48238".split())
theme=["classic","orchard","pomegranate"]


def crown(x,y,z,r):
    pot(x,y,z,[(0,.545*r),(.595*r,r),(1.412*r,.927*r),(1.73*r,.362*r)],30,8)
    pot(x,y,z+1.681*r,[(0,.211*r),(.41*r,.388*r)],31,6)


title="Pomegranate Orchard"
category="structure"


def row():
    box(0,0,.114,3.2,.937,.228,17)
    for s in (-1,1):
        x=s*.811
        rod((x,0,.189),(x,0,1.538),.119,18,7)
        for i in range(3):
            a=x+.469*(i-1)
            z=1.516+.477*(i%2)
            rod((x,0,.764),(a,0,z),.087,19,7)
            pot(a,0,z-.118,[(0,.249),(.271,.496),(.582,.284)],24+i,8)
            crown(a,-.338,z-.238,.151)


def shrub():
    pot(0,0,0,[(0,.381),(.467,.529),(.526,.546)],19,10)
    for i in range(5):
        a=i*2*pi/5
        x,y=.433*cos(a),.433*sin(a)
        z=1.009+i*.096
        rod((0,0,.472),(x,y,z),.062,18,7)
        pot(x,y,z-.106,[(0,.241),(.229,.355),(.385,.197)],25+i%3,7)
        pot(x,y,z+.25,[(0,.088),(.142,.144),(.247,.077)],31,7)


def fork():
    for x in (-.354,.354):
        rod((x,0,.065),(0,0,.717),.072,19,6)
        box(x,0,.061,.177,.741,.122,17)
    rod((0,0,.589),(0,0,1.778),.083,20,7)
    for s in (-1,1):
        rod((0,0,1.644),(s*.318,0,2.012),.077,18,6)
        rod((s*.271,0,1.961),(s*.34,0,2.048),.091,24,6)


def sling():
    pot(0,0,0,[(0,.241),(.23,.351),(.528,.388)],24,11)
    pot(0,0,.472,[(0,.395),(.068,.395)],21,11)
    for s in (-1,1):
        rod((s*.357,0,.496),(s*.217,0,1.224),.043,18,7)
        crown(s*.133,-.074,.458,.129)
    rod((-.217,0,1.224),(.217,0,1.224),.053,19,8)
    crown(.023,.148,.457,.137)


def picker():
    pot(0,0,0,[(0,.083),(.414,.083),(.469,.051),(1.736,.051)],19,9)
    for i in range(6):
        a=i*pi/6
        rod((.159-.159*cos(a),0,1.707+.159*sin(a)),(.159-.159*cos(a+pi/6),0,1.707+.159*sin(a+pi/6)),.036,29,7)
    rod((.318,0,1.711),(.301,0,1.604),.034,28,7)


def fruit():
    crown(0,0,0,.114)
    for i in range(6):
        a=i*pi/3
        rod((.031*cos(a),.031*sin(a),.218),(.068*cos(a),.068*sin(a),.269),.018,30,5)


items={
    row:("Pomegranate row","raised bed",(3.2,1.411,.929),(-4.012,2.194,0,0)),
    shrub:("Flowering shrub","orange buds",(1.291,1.236,1.235),(.076,2.204,0,0)),
    fork:("Forked branch support","padded tips",(.691,1.743,.546),(4.117,2.135,0,0)),
    sling:("Fruit picking sling","canvas pouch",(.753,.716,.725),(-4.119,-1.981,0,0)),
    picker:("Orchard hook","curved blade",(.145,1.738,.149),(.094,-2.147,0,0)),
    fruit:("Crowned pomegranate","six calyx points",(.213,.231,.208),(4.016,-2.086,0,0)),
}
route=[(-6.157,0),(6.123,0)]

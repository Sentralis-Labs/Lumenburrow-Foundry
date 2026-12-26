from source.mesh import box,rod,loft,pot,palette
from math import sin,cos,pi
palette.extend("161229 28234b 433681 6c51b1 9b78d2 ebb4ed 16638b 16aec5 55eeee 9effed fce6b7 ffba5a fa686a e1397a 8d255a 595879".split())
theme=["retro","energy","solar"]


def globe(x,y,z,r,c,n=8):
    pot(x,y,z-r,[(0,r*.23),(.433*r,r*.829),(r,r),(r*1.673,r*.748),(2*r,r*.241)],c,n)


def stand(h,r):
    pot(0,0,0,[(0,r),(.081,r),(.123,r*.71),(h-.141,r*.566),(h,r*.872)],17,10)
    pot(0,0,h-.068,[(0,r*.888),(.056,r*.898)],24,10)


title="Retro Solar Power Station"
category="structure"


def array(x,y,z,w,d,n,m):
    box(x,y,z,w,d,.079,31)
    for i in range(n):
        for j in range(m):
            u=x+w*((i+.5)/n-.5)
            v=y+d*((j+.5)/m-.5)
            box(u,v,z+.05,w/n-.028,d/m-.024,.026,18+(j+i)%2)
            box(u,v-.078,z+.067,w/n-.043,.012,.01,24)


def tracker():
    stand(1.081,.458)
    array(0,0,1.073,2.388,1.349,6,4)
    for x in (-.834,.834):
        rod((0,0,.558),(x,0,1.053),.064,22,7)


def flower():
    stand(1.324,.513)
    for j in range(8):
        a=j*pi/4
        x,y=.877*cos(a),.877*sin(a)
        rod((0,0,1.264),(x,y,1.264),.051,23,7)
        pot(x,y,1.254,[(0,.321),(.093,.324)],18,8)
        pot(x,y,1.342,[(0,.248),(.018,.242)],20,8)
        box(x,y,1.361,.398,.038,.014,24)
    globe(0,0,1.395,.214,27)


def bank():
    box(0,0,.128,1.914,.937,.256,17)
    for j in range(3):
        x=(j-1)*.591
        pot(x,0,.213,[(0,.284),(.157,.284),(.229,.236),(1.31,.236),(1.379,.274),(1.488,.274)],22,10)
        for k in range(4):
            box(x,-.233,.542+k*.221,.197,.06,.108,24 if k<=j+1 else 17)
        rod((x,0,1.639),(x,0,1.811),.086,27,8)
    rod((-.671,0,1.807),(.671,0,1.807),.053,27,7)


def tower():
    stand(1.887,.582)
    for j in range(3):
        pot(0,0,1.882+j*.229,[(0,.504-j*.082),(.118,.461-j*.082)],19,10)
    rod((0,0,1.817),(0,0,2.762),.129,23,8)
    globe(0,0,2.773,.296,27)
    for j in range(4):
        a=j*pi/2
        rod((0,0,1.132),(.379*cos(a),.379*sin(a),1.928),.049,28,6)


def charger():
    box(0,0,.098,1.538,.722,.196,17)
    box(0,0,.828,.732,.54,1.319,19)
    box(0,-.28,1.132,.567,.056,.426,16)
    for x in (-.164,0,.164):box(x,-.315,1.119,.106,.026,.211,25)
    for s in (-1,1):
        pts=[(s*.301,0,.412),(s*.741,0,.366),(s*.811,0,1.167),(s*.428,0,1.287)]
        for a,b in zip(pts,pts[1:]):rod(a,b,.047,16,7)
        box(s*.419,0,1.241,.162,.146,.333,28)
    array(0,0,1.516,1.698,.945,4,2)


def inverter():
    box(0,0,.487,1.423,.81,.974,17)
    box(0,-.419,.676,1.296,.084,.418,22)
    for x in (-.397,0,.397):
        rod((x,-.447,.691),(x,-.512,.691),.142,26,10)
        rod((x,-.523,.69),(x+.072,-.517,.779),.019,29,5)
    for j in range(9):
        box(-.568+j*.142,0,1.146,.064,.693,.351,31)
    for j in range(4):box(0,-.414,.107+.086*j,1.047,.05,.034,24)


items={
    tracker:("Tracking panel","collector",(1.116,1.096,.951),(-3.679,2.724,0,0)),
    flower:("Sun petal array","flower",(1.357,1.404,1.364),(0,2.724,0,0)),
    bank:("Three cell bank","storage",(1.911,1.711,.786),(3.679,2.724,0,0)),
    tower:("Solar relay tower","relay",(.971,2.713,.969),(-3.679,-2.724,0,0)),
    charger:("Dual charging point","charger",(1.468,1.529,.754),(0,-2.724,0,0)),
    inverter:("Finned inverter","power",(1.428,1.273,.86),(3.679,-2.724,0,0)),
}
route=[(-5.147,0),(5.169,0)]

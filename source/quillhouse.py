from source.mesh import pot,box,rod,loft,palette,faces
from source.collision import box as proxy
from math import cos,sin,pi,sqrt
palette.extend("161421 252239 373449 4b485b 666273 908690 c7b8ae eaddbf 44354a 5c303d 922d49 ca3f55 ee9361 eaca8f 174448 26706b 54bca6 173052 37467c 6873b7 8d659f".split())
theme=["gothic","canal","cartography"]


def pinnacle(x,y,z,r,h):
    pot(x,y,z,[(0,.87*r),(.12*h,r),(.161*h,.684*r),(.856*h,.117*r),(h,.023*r)],19,6)
    pot(x,y,z+.704*h,[(0,.337*r),(.047*h,.338*r)],31,6)


def lancet(x,y,z,r,h,c,d=.079):
    for s in (-1,1):
        for j in range(6):
            t,u=j*pi/18,(j+1)*pi/18
            def edge(a,k):
                return (x+s*(r*(2*cos(a)-1)+k*(1-a*3/pi)),z+h*sin(a)/sin(pi/3)+k*sin(a))
            points=[edge(t,0),edge(u,0),edge(u,.198*r),edge(t,.198*r)]
            loft([[(a,b,g) for a,g in points[::s]] for b in (y-d,y+d)],c+j%2)



def compass(x,y,z,r):
    rod((x,y+.052,z),(x,y-.052,z),r,29,12)
    rod((x,y-.047,z),(x,y-.079,z),.887*r,33,12)
    for j in range(8):
        t=j*pi/4
        h=r*(.811 if j%2==0 else .472)
        rod((x,y-.078,z),(x+h*cos(t),y-.078,z+h*sin(t)),r*.066,23,5)

title="Gothic Canal Map House"
category="structure"


def jambs():
    for s in (-1,1):
        x=1.583*s
        box(x,0,1.88,.434,.516,3.76,17)
        for j in range(7):
            box(x,-.14,.256+.51*j,.417,.34,.493,19+j%2)
        box(x,0,.246,.43,.818,.492,20)
        box(x,0,3.44,.429,.701,.162,21)
    box(0,0,3.599,3.6,.592,.322,18)
    box(0,-.266,3.656,3.6,.193,.126,21)


def waterdoor():
    jambs()
    for s in (-1,1):
        box(s*1.284,0,1.782,.187,.303,3.564,19)
        pot(s*1.188,-.157,0,[(0,.123),(.263,.136),(.326,.113),(2.224,.103)],21,8)
        for j in range(6):
            w=.236+.193*j
            box(s*(1.292-w/2),0,2.347+.208*j,w,.29,.211,18)
    lancet(0,-.236,2.163,1.192,1.127,20)
    compass(0,-.368,3.337,.284)


def chart():
    jambs()
    box(0,0,1.74,2.751,.259,3.48,18)
    compass(0,-.169,2.018,1.064)
    for j in range(20):
        t=j*pi*.1
        rod((.931*cos(t),-.256,2.018+.931*sin(t)),(.852*cos(t),-.256,2.018+.852*sin(t)),.024,29,5)
    box(0,-.171,.489,2.752,.181,.835,30)


def tracery():
    jambs()
    box(0,0,1.751,2.775,.302,3.502,17)
    for j in (-1,0,1):
        x=.841*j
        h=2.772-.471*abs(j)
        box(x,-.191,(h+.68)/2,.664,.124,h-.68,34 if j else 31)
        lancet(x,-.239,h,.343,.493,20)
        for s in (-1,1):
            box(x+s*.361,-.26,(h+.638)/2,.087,.17,h-.638,19)
        box(x,-.27,(h+.68)/2,.037,.072,h-.68,29)
        box(x,-.27,1.647,.684,.069,.051,29)
    box(0,-.251,.612,2.767,.384,.192,21)


def quay():
    box(0,0,.114,3.6,3.6,.228,18)
    for j in range(6):
        for k in range(4):
            box(.6*(j-2.5),.9*(k-1.5),.242,.592,.889,.036,19+(k+j)%2)
    for s in (-1,1):box(0,s*1.634,.254,3.6,.092,.014,29)


def canopy():
    for s in (-1,1):
        for k in range(9):
            box(0,s*(.1+.2*k),.084+.159*(8-k),3.6,.2,.168,30+k%2)
            box(-1.704,s*(.1+.2*k),.116+.159*(8-k),.171,.2,.201,19)
            box(1.704,s*(.1+.2*k),.116+.159*(8-k),.171,.2,.201,19)
    box(0,0,1.463,3.6,.364,.163,29)
    for x in (-1.591,1.591):pinnacle(x,0,1.513,.178,.65)


def baluster():
    box(0,0,.139,3.6,.587,.278,19)
    for j in range(-3,4):
        x=j*.486
        pot(x,0,.241,[(0,.187),(.119,.136),(.394,.093),(.729,.186)],20,7)
    box(0,0,1.061,3.6,.577,.21,21)
    for s in (-1,1):
        pot(s*1.503,0,1.114,[(0,.211),(.162,.181),(.424,.14)],30,7)
        pinnacle(s*1.503,0,1.516,.183,.421)


items={
    waterdoor:("Canal water arch","arch",None,(-3.6,2.881,0,0)),
    chart:("Compass rose wall","compass",(3.6,3.76,.623),(0,2.881,0,0)),
    tracery:("Tide chart windows","tracery",(3.6,3.76,.657),(3.6,2.881,0,0)),
    quay:("Quayside flags","quay",(3.6,.26,3.6),(-3.6,-2.881,0,0)),
    canopy:("Patinated roof","roof",(3.6,1.41,3.6),(0,-2.881,0,0)),
    baluster:("Map terrace parapet","baluster",(3.6,1.166,.582),(3.6,-2.881,0,0)),
}
proxies={"waterdoor":[proxy(s*1.421,1.084,.046,.758,2.168,.794) for s in (-1,1)]+[proxy(0,2.966,0,3.6,1.596,.592)]}
route=[(-6.185,0),(6.194,0)]

from source.mesh import pot,box,rod,loft,palette,faces
from source.collision import box as proxy
from math import cos,sin,pi,sqrt
palette.extend("161421 252239 373449 4b485b 666273 908690 c7b8ae eaddbf 44354a 5c303d 922d49 ca3f55 ee9361 eaca8f 174448 26706b 54bca6 173052 37467c 6873b7 8d659f".split())
theme=["gothic","archive","flooded"]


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

title="Gothic Drowned Archive"
category="structure"


def deck():
    box(0,0,.08,4,4,.16,31)
    for s in (-1,1):
        for j in range(4):
            box(1.51*s,j-1.5,.262,.98,1,.516,18+j%2)
        for j in range(3):
            box((.311+.135*j)*s,(1.171+.295*j)*s,.161,.246,.042,.014,32)
    for j in range(6):
        box(0,.31*(j-2.5),.416,2.04,.31,.208,20-j%2)


def plinth():
    box(0,0,.599,1.116,1.073,.169,17)
    pot(0,0,.663,[(0,.485),(.164,.321),(.488,.318),(.637,.506)],19,8)
    for z in (.825,1.092):
        pot(0,0,z,[(0,.356),(.051,.356)],29,8)
    box(0,0,1.335,1.048,1.028,.13,21)


def both(x,y,z):
    for s in (-1,1):
        pot(x*s,y,.514,[(0,.24),(.302,.206),(.399,.142),(z-.608,.14),(z-.504,.219)],19,8)
        pinnacle(x*s,y,z,.217,.752)
    lancet(0,y,z-.076,x,.978,20,.127)


def reading():
    deck()
    plinth()
    both(1.48,.599,2.691)


def chain():
    deck()
    plinth()
    for s in (-1,1):
        box(s*1.624,.383,1.241,.293,.308,1.451,18)
        for j in range(8):
            rod((s*1.624,.383,1.904-j*.131),(s*1.624,-.592,1.826-j*.131),.032,29,5)
        box(s*1.624,-.592,1.214,.182,.194,1.407,20)


def well():
    deck()
    plinth()
    for s in (-1,1):
        pot(1.531*s,1.435,.519,[(0,.412),(.13,.363),(.293,.273),(.484,.407)],17,9)
        pot(1.531*s,1.435,.975,[(0,.36),(.061,.36)],32,9)
        for i in range(5):
            a=i*2*pi/5
            pinnacle(1.531*s+.272*cos(a),1.435+.272*sin(a),1.004,.073,.296)


def stacks():
    deck()
    for s in (-1,1):
        box(1.516*s,1.455,1.54,.913,.155,2.052,24)
        for j in range(4):
            z=.633+.489*j
            box(1.516*s,1.274,z,.936,.504,.075,25)
            for k in range(5):
                x=s*(1.201+.155*k)
                box(x,1.232,z+.209,.143,.331,.373-(k%3)*.019,[26,31,33,24][(k+j)%4])
                box(x,1.062,z+.162,.14,.034,.039,29)


def grate():
    deck()
    for s in (-1,1):
        for y in (-1.393,1.393):
            box(s*1.647,y,1.028,.243,.267,1.063,17)
            pinnacle(1.647*s,y,1.513,.189,.523)
        box(1.647*s,0,1.332,.144,2.917,.183,29)
        for j in range(7):
            box(1.647*s,.375*(j-3),.947,.067,.07,.909,20)


def passage():
    deck()
    for y in (-1.363,1.363):both(1.503,y,2.951)
    for s in (-1,1):box(1.503*s,0,2.889,.225,2.879,.187,19)


items={
    reading:("Vaulted reading dais","display arch",None,(-4,3.214,0,0)),
    chain:("Chain rail exhibit","exhibit",None,(0,3.214,0,0)),
    well:("Twin font plinth","font",None,(4,3.214,0,0)),
    stacks:("Rescued stacks","bookcases",None,(-4,-3.214,0,0)),
    grate:("Gilded rail passage","balustrade",None,(0,-3.214,0,0)),
    passage:("Flooded archway","gallery",None,(4,-3.214,0,0)),
}


def floor():
    return [proxy(1.51*s,.26,0,.98,.52,4) for s in (-1,1)]+[proxy(0,.26,0,2.04,.52,1.86)]


def sides(y,h,d,w=.39):
    return [proxy(s*1.515,.52+h/2,-y,w,h,d) for s in (-1,1)]


stand=[proxy(0,.96,0,1.048,.88,1.028)]
proxies={
    "reading":floor()+stand+sides(.599,2.241,.374),
    "chain":floor()+stand+sides(-.11,1.414,1.209,.478),
    "well":floor()+stand+sides(1.435,.587,.694,.72),
    "stacks":floor()+sides(1.274,2.016,.492,.921),
    "grate":floor()+[proxy(s*1.647,1.012,0,.193,.984,3.034) for s in (-1,1)],
    "passage":floor()+sides(1.363,2.431,.364)+sides(-1.363,2.431,.364),
}
route=[(-6.681,0),(6.685,0)]

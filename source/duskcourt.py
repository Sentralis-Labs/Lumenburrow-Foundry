from source.mesh import pot,box,rod,loft,palette,faces
from source.collision import box as proxy
from math import cos,sin,pi,sqrt
palette.extend("161421 252239 373449 4b485b 666273 908690 c7b8ae eaddbf 44354a 5c303d 922d49 ca3f55 ee9361 eaca8f 174448 26706b 54bca6 173052 37467c 6873b7 8d659f".split())
theme=["gothic","vampire","manor"]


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


def garnet(x,y,z,r):
    rod((x,y+.067,z),(x,y-.044,z),r,29,6)
    rod((x,y-.032,z),(x,y-.097,z),r*.819,26,6)
    rod((x,y-.094,z),(x,y-.13,z),r*.439,27,5)


title="Gothic Vampire Manor"
category="structure"


def piers():
    for x in (-1.738,1.738):
        box(x,0,2.113,.524,.597,4.226,17)
        pot(x,-.198,0,[(0,.254),(.421,.239),(.59,.154),(3.412,.148),(3.614,.235)],19,8)
        box(x,-.173,3.698,.514,.573,.222,21)
        garnet(x,-.339,1.664,.182)
    box(0,0,4.051,4,.555,.35,18)
    box(0,-.243,4.024,3.948,.244,.078,29)


def portico():
    piers()
    for s in (-1,1):
        box(s*1.419,0,1.949,.249,.367,3.898,20)
        for j in range(7):
            w=.206+j*.201
            box(s*(1.461-w/2),0,2.575+.209*j,w,.335,.213,17)
    lancet(0,-.203,2.417,1.329,1.331,20,.115)
    garnet(0,-.343,3.791,.303)


def shutters():
    piers()
    box(0,0,1.96,3.107,.267,3.92,16)
    for s in (-1,1):
        x=.684*s
        box(x,-.15,1.911,1.172,.189,2.739,25)
        for j in range(8):
            box(x,-.237,.781+.32*j,1.073,.081,.167,26)
        for k in (-1,1):
            box(x+k*.476,-.293,1.91,.064,.079,2.755,18)
        garnet(x,-.317,1.912,.213)


def veil():
    piers()
    box(0,0,1.949,3.021,.265,3.898,17)
    for j in range(13):
        x=.218*(j-6)
        h=1.444+1.674*(x/1.44)**2
        pot(x,-.17,3.856-h,[(0,.122),(.214,.151),(h,.119)],25+j%2,7)
    for j in range(11):
        x=(j-5)*.24
        garnet(x,-.149,2.044-.047*j*(10-j),.123)


def rose():
    piers()
    box(0,0,1.955,3.01,.246,3.91,16)
    rod((0,0,2.121),(0,-.176,2.121),1.355,25,16)
    for j in range(12):
        t=j*pi/6
        x,z=cos(t),sin(t)
        rod((0,-.165,2.121),(x*1.321,-.165,2.121+z*1.321),.068,21,6)
        garnet(x*.967,-.217,2.121+z*.967,.169)
    garnet(0,-.239,2.121,.484)


def balcony():
    box(0,0,.137,4,1.496,.274,18)
    for j in range(11):
        x=(j-5)*.364
        pot(x,-.551,.252,[(0,.149),(.214,.084),(.475,.049),(.848,.126)],19,6)
    box(0,-.551,1.145,4,.314,.141,21)
    for x in (-1.761,1.761):pinnacle(x,-.551,1.172,.228,.78)


def checker():
    box(0,0,.091,4,4,.182,17)
    for j in range(8):
        for k in range(8):
            box((j-3.5)*.5,(k-3.5)*.5,.188,.494,.494,.057,21 if (j+k)%2 else 25)
    for s in (-1,1):
        box(s*1.739,0,.114,.116,4,.171,29)


items={
    portico:("Garnet portal","door",None,(-4,3.113,0,0)),
    shutters:("Sun shutters","shutter",(4,4.226,.612),(0,3.113,0,0)),
    veil:("Audience drapery","curtain",(4,4.226,.637),(4,3.113,0,0)),
    rose:("Crimson glass wheel","rose",(4,4.226,.628),(-4,-3.113,0,0)),
    balcony:("Night balcony","balcony",None,(0,-3.113,0,0)),
    checker:("Bloodstone parquet","floor",(4,.2165,4),(4,-3.113,0,0)),
}
proxies={"portico":[proxy(s*1.646,1.206,0,.708,2.412,.563) for s in (-1,1)]+[proxy(0,3.319,0,4,1.814,.577)],
         "balcony":[proxy(0,.137,0,4,.274,1.496),proxy(0,.744,.551,4,.94,.313)]}
route=[(-6.745,0),(6.745,0)]

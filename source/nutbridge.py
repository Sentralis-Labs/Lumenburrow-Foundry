from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("222336 403745 744837 96583d c1844a e6ac64 f5e2b9 fff4dc 1e4945 2f7253 60a056 90ba50 cbd964 e58781 f68737 9b899c".split())
theme=["cozy","squirrel","oak"]

def bun(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,.49*r),(.816*h,r),(1.677*h,.745*r),(2*h,.301*r)],c,n)


palette.extend("722c31 ad442a e05f28 f09a47 ffe4b8 226148 568a39 96bc44".split())

title="Cozy Squirrel Canopy"
category="structure"


def deck():
    for x in (-.811,.811):
        box(x,0,1.166,.149,1.461,.185,18)
    box(0,0,1.188,3,.223,.197,18)
    for j in range(15):
        box((j-7)*.2,0,1.307,.2,1.476,.106,19+j%2)
    for s in (-1,1):
        for x in (-1.314,1.314):
            pot(x,s*.65,1.333,[(0,.07),(.302,.07),(.346,.027)],18,7)


def trunk(x,y):
    pot(x,y,0,[(0,.391),(.269,.214),(1.732,.18),(2.561,.103)],18,9)
    for j in range(3):
        t=j*2*pi/3
        u,v=x+.424*cos(t),y+.424*sin(t)
        rod((x,y,2.146),(u,v,2.518),.086,19,6)
        bun(u,v,2.618,.48,.399,37+j,8)
    bun(x,y,2.983,.547,.491,38,8)


def oak():
    deck()
    trunk(-.951,0)


def bridge():
    deck()
    for s in (-1,1):
        box(1.17*s,0,.562,.117,1.12,1.124,18)
        box(1.17*s,0,1.113,.634,.167,.132,19)
    for s in (-1,1):
        for j in range(6):
            def point(k):return ((k-3)*.438,s*.65,1.417+.021*(k-3)**2)
            rod(point(j),point(j+1),.024,21,5)


def cache():
    deck()
    pot(0,0,0,[(0,.449),(.326,.254),(1.004,.231),(1.162,.488)],18,9)
    for s in (-1,1):
        box(s*.942,.116,1.486,.541,.922,.255,25)
        for j in range(3):
            bun(s*.942,.116+.221*(j-1),1.661,.145,.157,21)
            bun(s*.942,.116+.221*(j-1),1.749,.157,.094,18)


def hut():
    deck()
    for s in (-1,1):
        pot(s*.946,0,0,[(0,.298),(.385,.213),(1.144,.221)],19,8)
        box(.568*s,0,1.732,.107,1.09,.803,20)
        for j in range(5):
            box((j+.5)*.157*s,0,2.504-.094*j,.184,1.342,.131,25-j%2)
    box(0,.503,1.701,1.147,.114,.721,19)
    box(0,0,2.484,.14,1.404,.158,24)


def lookout():
    deck()
    trunk(.927,.173)
    for x in (-1.135,-.703):
        box(x,-.498,1.623,.068,.072,.561,18)
    rod((-.919,-.329,1.819),(-.919,-.804,1.908),.121,25,8)
    rod((-.919,-.732,1.893),(-.919,-.838,1.914),.134,21,8)
    box(-.919,-.492,1.832,.537,.129,.107,20)


def ladder():
    deck()
    for s in (-1,1):
        box(s*.954,0,.574,.191,.193,1.148,18)
        rod((.362*s,-.644,1.304),(.362*s,-1.378,.056),.061,19,7)
    for j in range(6):
        box(0,-1.304+.114*j,.176+.194*j,.773,.102,.08,21)


def floor():
    return [proxy(0,1.274,0,3,.172,1.476)]


items={
    oak:("Oak crown landing","tree",None,(-3,2.779,0,0)),
    bridge:("Rope rail crossing","span",None,(0,2.779,0,0)),
    cache:("Hazelnut caches","feeder",None,(3,2.779,0,0)),
    hut:("Green shingle refuge","shelter",None,(-3,-2.779,0,0)),
    lookout:("Treetop spyglass","telescope",None,(0,-2.779,0,0)),
    ladder:("Sloped bark ladder","rungs",None,(3,-2.779,0,0)),
}
proxies={
    "oak":floor()+[proxy(-.951,.573,0,.401,1.146,.407),proxy(-.951,1.991,0,.364,1.262,.361)],
    "bridge":floor()+[proxy(s*1.17,.562,0,.117,1.124,1.12) for s in (-1,1)],
    "cache":floor()+[proxy(0,.573,0,.473,1.146,.478)]+[proxy(s*.942,1.553,-.116,.541,.386,.922) for s in (-1,1)],
    "hut":floor()+[proxy(s*.946,.573,0,.42,1.146,.412) for s in (-1,1)]+[proxy(s*.568,1.738,0,.107,.756,1.09) for s in (-1,1)]+[proxy(0,1.726,-.503,1.021,.732,.114),proxy(0,2.284,0,1.34,.301,1.201)],
    "lookout":floor()+[proxy(.927,.573,-.173,.397,1.146,.406),proxy(.927,1.983,-.173,.354,1.246,.354),proxy(-.919,1.626,.514,.489,.532,.368)],
    "ladder":floor()+[proxy(s*.954,.573,0,.191,1.146,.193) for s in (-1,1)]+[proxy(0,.176+.194*j,1.304-.114*j,.773,.08,.129) for j in range(6)],
}
route=[(-5.344,0),(5.417,0)]

"""Modular City Crosswalks. Four metre bays with level walkways."""
from source.collision import box as proxy
from source.mesh import box,pot,rod,loft,palette
from math import pi,cos,sin
palette.extend("202536 343848 495063 656d79 818f97 acb5b1 dddac8 fff1ca ffba37 df7630 c13938 256772 37958d 65dfac 206090 80b9d1".split())
theme=["urban","modern","street"]
deck=.2

title="Modular City Crosswalks"
category="structure"


def base(c):
    box(0,0,.098,4,4,.196,c)


def dash(x,y,w,d,c=23):
    box(x,y,.197,w,d,.006,c)


def dots(y):
    dash(0,y,2.36,.528,24)
    for j in range(3):
        for i in range(13):
            box((i-6)*.177,y+(j-1)*.155,.204,.073,.077,.013,25)


def zebra():
    base(17)
    for i in range(7):
        dash(0,(i-3)*.558,2.42,.328)
    for s in (-1,1):
        dash(1.712*s,0,.152,3.618)
        dash(1.552*s,1.651,.113,.309,24)
        dash(1.552*s,-1.651,.113,.309,24)


def refuge():
    base(18)
    for s in (-1,1):
        x=1.677*s
        box(x,0,.278,.646,3.721,.164,22)
        box(x,0,.387,.532,3.433,.078,20)
        for j in (-1,1):
            box(x,j*1.472,.608,.179,.187,.403,24)
            box(x,j*1.472,.701,.189,.196,.081,16)
        dots(s*1.512)


def approach():
    base(20)
    for i in range(4):
        for j in range(3):
            dash(i-1.5,j-1.5,.993,.987,21 if (i+j)%2 else 22)
    for s in (-1,1):
        box(s*1.693,1.523,.272,.614,.954,.153,22)
        for j in range(6):
            box(s*1.684,1.21+j*.122,.353,.381,.057,.013,16)
    dots(1.636)
    for i in range(4):
        box((i-1.5)*.141,-.345,.201,.073,2.685,.006,24)


def stripe(a,b,w,z):
    x,y=a
    u,v=b
    l=((x-u)**2+(y-v)**2)**.5
    dx,dy=(y-v)*w/(2*l),(u-x)*w/(2*l)
    loft([[(x-dx,y-dy,h),(u-dx,v-dy,h),(u+dx,v+dy,h),(x+dx,y+dy,h)] for h in (z-.006,z)],23)


def stop():
    base(17)
    dash(1.683,0,.179,3.776)
    for s in (-1,1):
        dash(0,s*1.901,3.987,.096,23)
    dash(-.409,0,2.019,.214)
    for s in (-1,1):
        stripe((.128,s*.587),(.766,0),.166,.202+s*.001)


def corner():
    base(18)
    for i in range(4):
        for j in range(4):
            if i+j<5:
                dash(i-1.5,j-1.5,.986,.987,22)
    for j in range(3):
        box(.523+j*.521,1.707-j*.52,.254,.571,.587,.118,21)
    for j in range(5):
        box(-1.683+j*.422,1.608,.201,.294,.409,.006,24)
        box(1.573,-1.68+j*.402,.201,.394,.268,.006,24)
    pot(-.446,-.413,.196,[(0,.346),(.014,.346)],17,12)
    pot(-.446,-.413,.209,[(0,.291),(.009,.291)],19,12)


def cycle():
    base(18)
    dash(0,0,4,2.211,27)
    for s in (-1,1):
        for j in range(8):
            dash((j-3.5)*.498,s*1.289,.287,.198,23)
    for j in range(5):
        box(0,(j-2)*.421,.201,2.369,.194,.006,28)
    for x in (-1.619,1.619):
        for s in (-1,1):
            stripe((x+s*.251,-.221),(x,.174),.092,.204+s*.001)


items={
    approach:("Tactile approach","flush curb cut",None,[(0,-8,0,0),(0,8,0,180)]),
    zebra:("Zebra lane","striped panel",(4,deck,4),[(0,-4,0,0),(0,4,0,180)]),
    refuge:("Pedestrian refuge","split median",None,(0,0,0,0)),
    stop:("Stop line","approach arrow",(4,deck,4),[(-4,-4,0,0),(4,4,0,180)]),
    corner:("Corner paving","diagonal curb",None,[(-4,-8,0,0),(4,8,0,180)]),
    cycle:("Bicycle link","pedestrian priority",(4,deck,4),(0,-12,0,0)),
}
floor=proxy(0,.1,0,4,deck,4)
proxies={"approach":[floor]+[proxy(s*1.693,.272,-1.523,.614,.153,.954) for s in (-1,1)],
         "refuge":[floor]+[proxy(s*1.677,.313,0,.646,.23,3.721) for s in (-1,1)]+[proxy(s*1.677,.608,t*1.472,.18,.41,.187) for s in (-1,1) for t in (-1,1)],
         "corner":[floor]+[proxy(.523+j*.521,.254,-1.707+j*.52,.571,.118,.587) for j in range(3)]}
route_height=1.137
route=[(0,13.756),(0,-9.875)]

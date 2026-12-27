from math import sin, cos, tau
from source.mesh import box, loft, rod, pot, palette
from source.collision import box as proxy

palette.extend("241921 3e2121 562d24 6a3225 854028 a65632 ce763e e99e5b 2f493c 476754 678563 8eab74 193a3c 2c5a56 598876 8eb699".split())
category = "structure"
theme = ["forest","tree","decay","habitat"]


def moss(x,y,z,r):
    pot(x,y,z,[(0,r),(.286*r,.887*r),(.592*r,.443*r)],25,6)
    pot(x+.146*r,y,z+.287*r,[(0,.682*r),(.343*r,.434*r)],27,5)

title = "Hollow Trunk Shelters"


def arch(x,w,segments):
    # Radial slabs surround a carved tunnel. The floor sits on the deadwood sill.
    for i in segments:
        a,b=i*tau/20,(i+1)*tau/20
        for lo,hi,c in ((1.421,1.598,20+i%3),(1.592,1.763+.061*(i%3),16+i%3)):
            loft([[(u,r*cos(t),1.211+r*sin(t)) for r,t in ((lo,a),(hi,a),(hi,b),(lo,b))]
                  for u in (x-w/2,x+w/2)],c)
    for s,i in ((-1,9),(1,0)):
        if i in segments:
            box(x,s*1.584,.613,w,.331,1.226,19)
            box(x,s*1.742,.594,w*.983,.134,1.188,17)


def sill():
    box(0,0,.062,3,3.205,.124,19)


def haven():
    sill()
    arch(0,2.945,range(10))
    for i in range(-3,4):
        x=i*.376
        moss(x,-.253+.116*(i%2),2.906,.356)
        rod((x,-1.677,.148),(x+.139,-1.84,1.719),.122,16+i%3,5)


def skylight():
    sill()
    for x in (-1.168,1.168):
        arch(x,.664,range(10))
    arch(0,1.672,[0,1,2,7,8,9])
    for s in (-1,1):
        for i in range(4):
            pot((i-1.5)*.376,s*1.036,2.384,[(0,.173),(.668+.214*(i%3),.059)],18+i%4,5)


def lounge():
    sill()
    arch(0,2.876,range(7))
    for x in (-1.257,1.257):
        rod((x,-1.453,.068),(x,-.857,2.617),.184,18,5)
    for x in (-.931,.931):
        pot(x,1.144,.104,[(0,.241),(.413,.179)],17,7)
    rod((-1.198,1.164,.583),(1.198,1.164,.583),.161,22,7)


def wedge():
    sill()
    for i in range(5):
        x=(i-2)*.582
        arch(x,.582,range(4+i))
        rod((x,1.752,1.066),(x+.125,1.795,2.477-.15*i),.114,16,5)
        moss(x,1.576,1.782,.24)


def den():
    sill()
    for x in (-1.224,0,1.224):
        arch(x,.526,range(10))
    for y in (-1.584,1.584):
        for z in (.309,.634,1.016):
            rod((-1.353,y,z),(1.353,y,z),.147,18,6)
    for i in range(-2,3):
        rod((-1.343,i*.273,2.869-.09*abs(i)),(1.343,i*.273,2.869-.09*abs(i)),.183,17+i%3,6)


def crutch():
    sill()
    arch(0,2.817,range(2,8))
    for s in (-1,1):
        for x in (-.855,.855):
            for dx in (-.438,.433):
                rod((x+dx,1.58*s,.123),(x,s*1.271,2.292),.184,19,6)
            moss(x,s*1.499,1.543,.317)


def threshold():
    sill()
    arch(-.984,1.031,range(10))
    arch(.51575,1.9685,[0,1,8,9])
    for s in (-1,1):
        for i in range(3):
            x=.087+i*.424
            pot(x,s*1.392,1.923,[(0,.211),(.923-.211*i,.121)],20-i,6)
            moss(x,s*1.392,2.807-.211*i,.212)


def forked():
    sill()
    arch(0,2.944,range(10))
    for i in (-1,1):
        rod((0,i*.513,2.726),(.392,i*1.469,3.987),.369,17,7)
        rod((.389,i*1.461,3.974),(.415,i*1.533,4.073),.307,22,7)
        rod((-.161,i*.746,2.782),(-.833,i*1.219,3.444),.209,18,6)


items = {
    skylight: ("Splinter skylight", "open crown", None,(-4.5,2,0,0)),
    forked: ("Twin limb canopy", "branch roof", None,(-1.5,2,0,0)),
    haven: ("Moss roof burrow", "full shelter", None,(1.5,2,0,0)),
    den: ("Ribbed hide", "porous hide", None,(4.5,2,0,0)),
    wedge: ("Broken bark lean to", "cutaway", None,(-4.5,-2,0,0)),
    crutch: ("Root crutch den", "buttress shelter", None,(-1.5,-2,0,0)),
    lounge: ("Bench half hollow", "seat bark", None,(1.5,-2,0,0)),
    threshold: ("Splayed shelter mouth", "entrance", None,(4.5,-2,0,0)),
}
proxies = {}
for fn in items:
    p=proxies[fn.__name__]=[proxy(0,.062,0,3,.124,3.205),proxy(0,1.209,-1.457,2.937,2.418,.558)]
    if fn not in (wedge,lounge):
        p.append(proxy(0,1.209,1.457,2.937,2.418,.558))
    if fn==lounge:
        p.append(proxy(0,.414,-1.042,2.312,.556,.259))
        for x in (-1.257,1.257):
            p.append(proxy(x,1.301,1.239,.329,2.493,.537))
    if fn==skylight:
        for x in (-1.168,1.168):
            p.append(proxy(x,2.693,0,.664,.487,2.106))
    elif fn==threshold:
        p.append(proxy(-.984,2.693,0,1.031,.487,2.106))
    else:
        p.append(proxy(0,2.693,0,2.821,.487,2.106))
route = [(-5.948,-2),(5.948,-2)]
route_height = 1.043

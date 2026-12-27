"""Wave-cut sandstone passage modules on the four meter strand grid."""
from math import sin, cos, tau
from source.mesh import box, loft, palette, pot, rod
from source.collision import box as proxy

palette.extend("223343 344959 496575 687b80 623e38 91513a b66540 d88750 efb875 f6dba0 176673 259699 6cc6b5 effae3 415d48 97ad65".split())
category = "structure"
theme = ["coast", "sandstone", "cavern"]


def lens(x,y,z,w,d,h,c,lean=0,cut=.64):
    # Irregular eight-sided rock lens, with the upper rim recessed.
    outline = [(-1,-.39),(-cut,-.98),(.49,-1),(.98,-.44),(1,.51),(.138,1),(-.994,.65)]
    loft([[(x+w*u*s/2+shift,y+d*v*s/2,z+rise) for u,v in outline]
          for s,shift,rise in [(1,0,0),(.89,lean,h)]], c)


def tread():
    box(0,0,.296,4,1.68,.592,16)
    box(0,0,.623,4,1.64,.194,18)
    for side in (-1,1):
        for i in range(3):
            lens((i-1)*1.281,side*1.222,0,1.432,1.433,.471,17,.068)
            lens((i-1)*1.281,side*1.22,.421,1.408,1.29,.281,19,-.043)


def tide(x,y,width=1):
    lens(x,y,.642,width,.77,.081,26)
    lens(x+.03,y-.019,.719,width*.819,.642,.023,27)
    for i in range(3):
        lens(x+(i-1)*width*.19,y-.105+.061*i,.737,.119,.057,.013,28)


def sprig(x,y,z):
    for i in range(5):
        angle = tau*i/5
        rod((x,y,z),(x+.114*cos(angle),y+.131*sin(angle),z+.171+.118*(i%2)),.034,30+i%2)


def seam():
    return proxy(0,.36,0,4,.72,1.64)

title = "Wave-Cut Cave Passages"


def cliff(x,y,width,h,seed):
    # Dark high-water stain, sand beds and a pale chamfered crown.
    bands = [(0,.238,17),(.195,.322,20),(.294,.556,22),(.52,.609,24),
             (.584,.862,21),(.821,1,23)]
    for i,(lo,hi,c) in enumerate(bands):
        t=sin(i*2.1+seed)
        lens(x+.047*t,y,.608+lo*h,width*(.91+.061*t),1.009+.068*t,
             (hi-lo)*h,c,.063*cos(seed+i),.64+.145*t)


def vault(x,w,h):
    lens(x,0,h,w,3.782,.464,20,.064)
    lens(x+.043,.036,h+.367,w*.974,3.582,.308,23,-.084)
    lens(x-.037,.12,h+.634,w*.819,3.182,.146,24)


def throat():
    tread()
    for side in (-1,1):
        for i in (-1,0,1):
            cliff(i*1.198,side*1.418,1.433,2.611+.218*cos(i+side),i+side)
    for i in (-1,1):
        vault(i*.879,2.041,2.898+i*.063)


def notch():
    tread()
    for i in (-1,0,1):
        cliff(i*1.171,1.396,1.447,2.714+i*.593,i)
    for i in range(3):
        lens(-.911+.057*i,.955,2.924+.17*i,1.864,.958,.272,23+i)
    tide(.768,-1.277,1.893)
    for x in (-1.618,-1.024):
        lens(x,-1.376,.58,.732,.79,.44,17)
        sprig(x,-1.376,1.013)


def fork():
    tread()
    # A branching fork meets a second tread along the rear edge.
    box(0,1.334,.335,1.68,1.332,.67,16)
    box(0,1.406,.655,1.64,1.188,.13,18)
    for x in (-1.401,1.401):
        cliff(x,1.403,1.081,2.603,1+x)
        cliff(x,-1.395,1.064,1.178,.54-x)
    lens(0,1.364,2.876,3.744,1.085,.544,21)
    lens(-.122,1.413,3.348,3.417,.994,.235,24)


def alcove():
    tread()
    for side in (-1,1):
        cliff(1.24*side,1.364,1.279,2.259,side)
    for i in range(3):
        lens(.041*i,1.706,.606+.608*i,2.153,.518,.723,17+i)
    lens(0,1.217,2.594,3.103,1.211,.317,21)
    lens(.089,1.225,2.842,2.947,1.239,.182,23)
    tide(.041,1.241,1.122)
    for i in range(5):
        lens(-1.443+i*.692,-1.49,.593,.829,.729,.198+.393*abs(i-2),17+i%2)


def fins():
    tread()
    for i in range(5):
        x=(i-2)*.694
        y=1.376 if i%2 else -1.363
        h=1.526+.406*i
        for j in range(4):
            lens(x+.031*j,y,.596+h*j/4,.698-.084*j,.991-.067*j,
                 h*.297,[17,21,23,24][j],.103)
        sprig(x-.173,y-.186,.688)
    tide(-.664,-1.352,.595)


def gallery():
    tread()
    for x in (-1.329,1.329):
        for y in (-1.412,1.412):
            cliff(x,y,1.143,2.648,x+y)
        vault(x,1.104,2.912)
    for y in (-1.392,1.392):
        lens(0,y,2.908,2.643,1.033,.447,22)
        lens(.119,y,3.259,2.589,.844,.21,24)
    tide(.05,1.339,1.578)


def cascade():
    tread()
    cliff(-1.197,1.42,1.397,3.361,2)
    cliff(1.259,1.396,1.267,2.271,3)
    for i in range(4):
        lens(-.086,1.522,.583+i*.628,1.561,.79,.721,21+i%3)
    for i in range(5):
        x=(i-2)*.189
        rod((x,1.156,3.173),(x+.092,.982,.793),.123,27+i%3)
        pot(x+.094,1.011,.633,[(0,.149),(.199,.165),(.261,.107)],29,7)
    tide(0,1.281,1.526)
    for x in (-1.432,-.547,.336,1.233):
        lens(x,-1.383,.619,.932,.931,.265,17)
        lens(x+.051,-1.383,.83,.834,.89,.093,22)


def collapse():
    tread()
    for i in (-1,1):
        cliff(i*1.248,1.421,1.267,2.613-i*.457,1+i)
    cliff(-1.207,-1.376,1.491,2.649,4)
    vault(-1.179,1.468,2.934)
    for i in range(5):
        x = -.307 + i*.414
        for j in range(1+i%3):
            lens(x+.053*j,-1.329+.107*sin(i),.565+j*.29,.756,.761,.387,17+j*2,.063)
    sprig(1.259,-1.37,1.193)


items = {
    throat: ("Twin rib tunnel", "closed narrow rock", None,(-6,2,0,0)),
    fork: ("Three way cleft", "junction branch", None,(-2,2,0,0)),
    gallery: ("Sea window gallery", "window daylight", None,(2,2,0,0)),
    collapse: ("Broken roof passage", "collapse rockfall", None,(6,2,0,0)),
    fins: ("Sawtooth narrows", "thin fins", None,(-6,-2,0,0)),
    cascade: ("Seep cascade ledge", "waterfall spring", None,(-2,-2,0,0)),
    alcove: ("Recessed tide niche", "cove recess", None,(2,-2,0,0)),
    notch: ("Undercut cliff path", "shelter notch", None,(6,-2,0,0)),
}
proxies = {fn.__name__:[seam()] for fn in items}


def wall(fn,x,y,w,h):
    proxies[fn.__name__].append(proxy(x,.36+h/2,-y,w,h+.72,.941))


for y in (-1.411,1.411):
    wall(throat,0,y,3.933,2.328)
    for x in (-1.312,1.312):
        wall(fork,x,y,1.03,2.15 if y>0 else 1.149)
        wall(gallery,x,y,1.096,2.187)
proxies["fork"].append(proxy(0,.36,-1.41,1.637,.72,1.18))
proxies["throat"].append(proxy(0,3.241,0,3.821,.616,2.836))
for x in (-1.329,1.329):
    proxies["gallery"].append(proxy(x,3.192,0,1.082,.507,2.72))
for fn in (notch,alcove,cascade,collapse):
    wall(fn,0,1.417,3.791,2.172)
for fn in (alcove,cascade):
    wall(fn,0,-1.401,3.581,.298)
wall(notch,-1.321,-1.376,1.206,.295)
wall(collapse,-1.219,-1.376,1.367,2.236)
wall(collapse,.531,-1.376,2.182,.72)
proxies["collapse"].append(proxy(-1.179,3.231,0,1.461,.532,2.871))
for i in range(5):
    wall(fins,(i-2)*.694,1.376 if i%2 else -1.363,.65,1.38+.372*i)
route = [(-7.87,-2),(7.87,-2)]
route_height = 1.67

"""Open roof coastal chambers, authored with Z up in meters."""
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
title = "Sea Cave Blowholes and Skylights"


def rim(x,y,z,rx,ry,inner,h,c,n=12,start=0,stop=None):
    # Wedge-shaped stones share radial end planes.
    def xy(i,t):
        a = tau*i/n
        f = t*(.937+.054*sin(3*a+.77))
        return x+rx*f*cos(a),y+ry*f*sin(a)
    for i in range(start,stop if stop is not None else n):
        h1=h*(.917+.083*cos(i*4.124))
        loft([[(*xy(k,t),q) for k,t in [(i,inner),(i,1),(i+1,1),(i+1,inner)]]
              for q in (z,z+h1)],c+i%2)


def pillar(x,y,h,seed):
    bottom=.599
    for i,(u,v,c) in enumerate([(0,.23,17),(.205,.532,21),(.495,.631,24),(.596,1,22)]):
        d=sin(i*1.32+seed)
        lens(x+.057*d,y,bottom+u*h,1.29+.139*d,1.04+.049*d,(v-u)*h,c,.044)


def spume(x,y,z,height,width,n=5):
    pot(x,y,z,[(0,width),(.72*height,width*.56),(height,width*1.21)],27,8)
    for i in range(n):
        a=tau*i/n
        r=width*(1.41+.21*cos(i*3))
        point=(x+cos(a)*r,y+sin(a)*r,z+height*(1.12+.102*sin(i*1.84)))
        rod((x,y,z+height*.823),point,width*.312,28,6)
        pot(point[0],point[1],point[2]-.072,
            [(0,width*.34),(.075,width*.44),(.121,width*.218)],29,6)


def crown():
    tread()
    for x in (-1.104,1.104):
        for y in (-1.349,1.349):
            pillar(x,y,2.45,x*y)
    rim(0,0,2.902,1.99,1.986,.443,.532,21)
    rim(0,0,3.303,1.864,1.858,.564,.392,23)
    rim(0,0,3.582,1.673,1.671,.718,.23,24)
    tide(0,1.358,.988)


def chimney():
    tread()
    for side in (-1,1):
        pillar(-.552,side*1.334,2.413,side)
    rim(-.47,0,2.911,1.539,1.974,.365,.636,20)
    rim(-.47,0,3.391,1.271,1.509,.492,.548,22)
    rim(-.47,0,3.803,1.139,1.217,.662,.297,24)
    for side in (-1,1):
        for i in range(3):
            lens(1.284,side*1.351,.632+i*.358,1.302-i*.177,.955,.451,[17,21,22][i],-.079)


def twins():
    tread()
    for side in (-1,1):
        pillar(-1.104,side*1.36,2.533,side)
        pillar(1.104,side*1.36,2.394,side*1.23)
    lens(0,0,2.947,.447,3.817,.472,20)
    for side in (-1,1):
        rim(side*.899,0,2.921,1.018,1.986,.441,.591,21,10)
        rim(side*.899,0,3.357,.994,1.879,.566,.36,23,10)


def split():
    tread()
    for x in (-1.041,1.041):
        pillar(x,1.343,2.582,1.8*x)
    pillar(-1.107,-1.306,2.622,.243)
    rim(0,0,2.9,1.976,1.978,.341,.65,20,16,0,12)
    rim(0,0,3.391,1.884,1.917,.476,.383,23,16,1,11)
    for i in range(4):
        lens(.142+i*.433,-1.312,.626,.828,1.054,.331+(i%3)*.223,17+i%2,.046)
    sprig(.287,-1.321,.927)


def throat():
    tread()
    for i in range(3):
        rim(0,1.357,.599+i*.276,1.251-i*.254,.616-i*.054,.429,.349,[17,21,23][i],10)
    lens(0,1.357,.675,1.247,.607,.498,26)
    spume(0,1.357,1.126,1.585,.227)
    tide(-1.46,-1.335,1.01)
    tide(1.06,-1.342,1.723)


def fissure():
    tread()
    for side in (-1,1):
        lens(0,1.294+side*.298,.624,3.741,.469,.436,17)
        lens(0,1.294+side*.298,1.015,3.532,.481,.293,22,.106)
    for i in range(9):
        x=(i-4)*.35
        h=1.014+.662*sin(i*.731)**2
        rod((x,1.292,.607),(x+.124,1.261,h+.511),.108,27+i%2,5)
        pot(x+.124,1.261,h+.452,[(0,.119),(.148,.083)],29,6)
    for x in (-1.186,0,1.186):
        lens(x,-1.292,.661,1.394,.965,.312,17)
        sprig(x,-1.265,.953)


def kettle():
    tread()
    rim(-.651,1.352,.64,1.259,.612,.61,.329,17,10)
    rim(-.651,1.352,.881,1.164,.557,.69,.246,22,10)
    lens(-.643,1.352,.688,1.628,.792,.163,26)
    for i in range(5):
        pot(-1.132+.231*i,1.287+.111*sin(i),.861,[(0,.101),(.057,.086)],28+i%2,7)
    for i in range(4):
        lens(1.138,1.374,.618+.329*i,1.536-.172*i,1.116,.401,20+i,.077)
    tide(.542,-1.383,1.681)


def jets():
    tread()
    for i,x in enumerate((-1.249,0,1.249)):
        y=1.324 if i==1 else -1.324
        rim(x,y,.611,.633,.612,.416,.445,17,7)
        rim(x,y,.963,.512,.507,.413,.388,23,7)
        pot(x,y,.619,[(0,.312),(.576,.281)],26,8)
        spume(x,y,1.047,[.742,1.254,.482][i],.14,2)
    tide(0,-1.344,.996)

items = {
    crown: ("Crowned daylight well", "oculus vault", None,(-6,2,0,0)),
    chimney: ("Tapered sun flue", "chimney opening", None,(-2,2,0,0)),
    twins: ("Twin eye vault", "split skylight", None,(2,2,0,0)),
    split: ("Broken aperture", "open chamber rubble", None,(6,2,0,0)),
    throat: ("Surging blowhole", "spray jet", None,(-6,-2,0,0)),
    fissure: ("Curtain fissure", "water spray crack", None,(-2,-2,0,0)),
    kettle: ("Foaming vent basin", "whirlpool foam", None,(2,-2,0,0)),
    jets: ("Staggered spray vents", "water jets", None,(6,-2,0,0)),
}
proxies = {fn.__name__:[seam()] for fn in items}
for side in (-1,1):
    for x in (-1.104,1.104):
        for fn in (crown,twins):
            proxies[fn.__name__].append(proxy(x,1.444,side*1.35,1.216,2.888,1.053))
    proxies["chimney"].append(proxy(-.552,1.44,side*1.334,1.176,2.88,1.006))
    proxies["chimney"].append(proxy(1.284,.919,side*1.351,1.209,1.838,.971))
    proxies["split"].append(proxy(side*1.041,1.445,-1.343,1.17,2.89,.993))
    proxies["jets"].append(proxy(side*1.249,.667,1.324,1.214,1.334,1.157))
proxies["split"].extend([proxy(-1.107,1.449,1.306,1.182,2.898,.988),proxy(.72,.609,1.312,1.928,1.218,1.018)])
proxies["jets"].append(proxy(0,.666,-1.324,1.211,1.332,1.162))
proxies["throat"].append(proxy(0,.719,-1.357,2.342,1.438,1.133))
proxies["fissure"].extend([proxy(0,.659,-1.294,3.701,1.318,1.093),proxy(0,.48,1.292,3.777,.96,.921)])
proxies["kettle"].extend([proxy(-.651,.531,-1.352,2.321,1.062,1.147),proxy(1.178,.983,-1.374,1.439,1.966,1.043)])
route=[(-7.88,-2),(7.88,-2)]
route_height=1.67

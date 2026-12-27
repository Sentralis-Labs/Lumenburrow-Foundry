"""Intertidal walk modules, using ochre planks with teal floating supports."""
from math import cos, sin, pi
from source.mesh import box, loft, palette, pot, rod
from source.collision import box as proxy

title = "Intertidal Access Pontoons"
category = "structure"
theme = ["tidal","cave","pontoon"]
D, M, H, O, W, T, A, C, R, Y = range(len(palette),len(palette)+10)
palette.extend("223343 496575 995126 dc8745 f6dba0 176673 259699 6cc6b5 b54834 ffc356".split())
sides = (-1,1)


def deck(n):
    # Flush end faces are shared by every piece, independent of float type.
    box(0,0,.552,3.928,1.378,.154,D)
    for i in range(n):
        box(-2+(i+.5)*4/n,0,.662,4/n,1.4,.116,O if i%2 else H)
    for x in (-1.675,1.675):
        box(x,0,.519,.189,1.614,.128,M)


def buoy(x,y,length):
    z = .2695*cos(pi/8)
    rod((x-length/2,y,z),(x+length/2,y,z),.269,T,8)
    for s in sides:
        u = x+s*length*.327
        rod((u-.037,y,z),(u+.037,y,z),.2695,A,8)


def rail(a,b,y,h):
    for x in (a,b):
        box(x,y,(h+.532)/2,.096,.093,h-.532,D)
        box(x,y,h,.134,.133,.066,Y)
    for dz in (.031,.346):
        rod((a,y,h-dz),(b,y,h-dz),.039,W,6)


def runner():
    deck(16)
    for s in sides:
        buoy(0,s*.378,3.761)
        box(0,s*.732,.564,3.89,.143,.184,T)
        for x in (-1.701,-.573,.573,1.701):
            box(x,s*.815,1.134,.099,.103,1.121,H)
            box(x,s*.813,1.594,.12,.121,.081,Y)
        for x in (-1.137,0,1.137):
            for t in sides:
                rod((x,s*.815,1.248),(x+.578*t,s*.815,1.575),.036,W,6)


def guide():
    deck(13)
    for s in sides:
        box(s*.902,0,.245,1.423,1.185,.49,T)
        box(s*.902,0,.143,1.446,1.209,.098,A)
        x,y = s*1.23,s*.956
        box(x,s*.771,.589,.388,.424,.241,D)
        pot(x,y,0,[(0,.119),(2.51,.119)],M,10)
        for z in (1.787,2.171):
            pot(x,y,z,[(0,.129),(.183,.129)],W,10)
        pot(x,y,2.487,[(0,.17),(.199,.052)],R,10)
        pot(x,y,.56,[(0,.238),(.229,.238)],Y,10)
        pot(x,y,.766,[(0,.207),(.061,.207)],T,10)


def climb():
    deck(15)
    for x in (-1.413,0,1.413):
        box(x,0,.25,.876,1.234,.5,A)
        box(x,0,.251,.687,1.245,.502,T)
    box(0,-.816,.546,1.519,.414,.136,M)
    for s in sides:
        x = .417*s
        for y in (-1.193,-.758):
            rod((x,y,.143),(x,y,1.57),.051,D,8)
        rod((x,-1.193,1.551),(x,-.758,1.551),.065,Y,8)
        rod((x,-1.193,.376),(x,-.758,.489),.044,M)
    for i in range(3):
        box(0,-1.191,.156+i*.244,.901,.172,.076,W)
    rail(-1.675,1.675,.792,1.513)


def knuckle():
    deck(10)
    for s in sides:
        box(1.054*s,0,.245,1.629,1.23,.49,T)
        for y in (-.642,.642):
            box(s,y,.309,1.773,.122,.271,M)
            rod((.993*s,y,.262),(.172*s,y,.563),.083,H)
    rod((0,-.931,.368),(0,.931,.368),.237,D,10)
    for s in sides:
        rod((0,.791*s,.368),(0,.957*s,.368),.159,Y,8)
        box(0,s*.777,.583,.431,.194,.212,R)
        for x in (-.146,.146):
            pot(x,s*.777,.678,[(0,.048),(.064,.048)],D,6)
        rail(s*.219,s*1.678,.782*s,1.467)


def awning():
    deck(17)
    for s in sides:
        buoy(s*.883,.28,1.625)
        buoy(s*.883,-.28,1.625)
        for t in sides:
            box(1.675*s,.814*t,1.751,.109,.114,2.423,H)
            box(1.675*s,.814*t,1.013,.164,.169,.277,T)
        rod((s*1.676,-.814,2.949),(s*1.676,.814,2.949),.071,O)
    for i in range(7):
        x = (i-3)*.487
        for s in sides:
            loft([[(u,y*s,z) for y,z in ([(0,3.259),(.993,2.931),(.993,3.009),(0,3.337)]
                   if s==1 else [(0,3.337),(.993,3.009),(.993,2.931),(0,3.259)])]
                  for u in (x-.242,x+.242)],T if i%2 else A)
            box(x,.976*s,2.898,.482,.051,.176,W if i%2 else A)
    for s in sides:
        box(0,s*.853,2.987,3.521,.096,.133,H)


def spur():
    deck(14)
    box(0,1.342,.543,1.343,1.312,.161,D)
    for i in range(5):
        box(0,.83+i*.26,.662,1.4,.26,.116,H if i%2 else O)
    for s in sides:
        box(s*1.271,0,.242,1.124,1.211,.484,T)
        box(s*.381,.77,.249,.498,2.256,.498,A)
        box(s*1.178,.032,.26,.118,1.321,.412,M)
        for y in (.891,1.694):
            box(s*.685,y,.437,.164,.238,.261,Y)
    rail(-1.675,1.675,-.786,1.436)


def viewing():
    for s in sides:
        buoy(0,s*.457,3.683)
        box(s*1.466,0,.545,.951,1.322,.139,D)
        box(0,s*.583,.521,3.886,.218,.111,T)
        for j in range(4):
            box((1.125+.25*j)*s,0,.662,.25,1.4,.116,O if j%2 else H)
        box(0,s*.547,.662,2,.306,.116,M)
    box(0,0,.652,2,.803,.126,C)
    for i in range(5):
        box((i-2)*.479,0,.694,.033,.815,.052,D)
    for x in (-.689,.235):
        rod((x,-.257,.714),(x+.194,.181,.714),.007,W)
    for s in sides:
        box(.868*s,.758,.551,.113,.394,.123,D)
    rail(-.868,.868,.853,1.586)


def rescue():
    deck(12)
    for x in (-1.263,0,1.263):
        box(x,0,.244,1.022,1.237,.488,T)
        box(x,0,.193,1.125,1.301,.134,Y)
    box(0,.788,.563,2.645,.399,.171,D)
    for s in sides:
        box(.921*s,.857,1.462,.131,.139,1.782,H)
    box(0,.854,2.259,2.142,.176,.213,R)
    box(0,.877,1.473,1.909,.101,.132,M)
    # Closed life ring, with striped sleeves and a throwing line reel.
    def at(i):
        return (-.349+.392*cos(i*pi/6),.813,1.492+.392*sin(i*pi/6))
    for i in range(12):
        rod(at(i),at(i+1),.098,W if i%3==0 else R,6)
    rod((.465,.736,1.466),(.465,.941,1.466),.284,T,10)
    for i in range(3):
        rod((.465,.721+.041*i,1.466),(.465,.75+.041*i,1.466),.218,W,10)
    rod((.465,.708,1.466),(.465,.747,1.466),.092,H,8)


items = {
    awning: ("Striped canopy float","shade",None,(-6,0,0,0)),
    guide: ("Sliding tide pile deck","guide poles",None,(-2,0,0,0)),
    rescue: ("Throw ring station","lifeline reel",None,(2,0,0,0)),
    spur: ("Side finger junction","connection spur",None,(6,0,0,0)),
    knuckle: ("Hinged drum link","articulation",None,(-6,-4.58,0,0)),
    climb: ("Water entry ladder float","swim",None,(-2,-4.58,0,0)),
    runner: ("Rope handline raft","rope",None,(2,-4.58,0,0)),
    viewing: ("Glass belly float","observation",None,(6,-4.58,0,0)),
}
proxies = {fn.__name__:[proxy(0,.36,0,4,.72,1.4)] for fn in items}
proxies["awning"] += [proxy(1.675*s,1.76,.814*t,.112,2.39,.121) for s in sides for t in sides]
proxies["awning"].append(proxy(0,3.072,0,3.431,.419,1.921))
proxies["guide"] += [proxy(1.23*s,1.287,-.956*s,.29,2.574,.295) for s in sides]
proxies["rescue"].append(proxy(0,1.462,-.853,1.98,1.79,.204))
proxies["spur"] += [proxy(0,.36,-1.35,1.4,.72,1.3),proxy(0,1.023,.786,3.378,.88,.081)]
proxies["knuckle"] += [proxy(.949*s,1.016,-.782*s,1.49,.886,.082) for s in sides]
proxies["climb"].append(proxy(0,1.029,-.792,3.379,.947,.091))
proxies["runner"] += [proxy(0,1.123,.815*s,3.493,1.131,.091) for s in sides]
proxies["viewing"].append(proxy(0,1.058,-.853,1.79,1.045,.089))
route = [(-7.664,0),(7.664,0)]
route_height = 1.643

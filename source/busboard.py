from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("13191f 25323b 394450 4e5e6b 657b8b 8b9eaa b5c4c5 d3d9ce 125252 0c7875 1aaba2 66cbbf c77827 e6a132 f9c247 fde4a8".split())
category="structure"
theme=["transit","bus","boarding"]


def deck():
    box(0,0,.058,3,3,.116,18)
    box(0,0,.145,3,3,.07,20)


title="Bus Boarding Alignment"


def datum():
    deck()
    for s in (-1,1):
        x=s*1.032
        box(x,1.134,.988,.138,.172,1.638,17)
        box(x,1.134,1.826,.311,.124,.883,24)
        for i in range(3):
            box(x,1.058,1.564+i*.26,.186,.076,.108,30)
        box(x,1.113,.268,.49,.472,.184,19)


def stop():
    deck()
    for x in (-.968,.968):
        box(x,1.124,.251,.336,.626,.148,16)
        rod((x,1.121,.268),(x,.924,.556),.099,21)
    rod((-1.133,.946,.529),(1.133,.946,.529),.138,17,8)
    for x in (-.848,0,.848):
        rod((x-.113,.946,.529),(x+.113,.946,.529),.151,30,8)


def mirror():
    deck()
    pot(.511,1.135,.169,[(0,.308),(.194,.279),(.314,.096),(2.519,.081)],19,8)
    box(-.087,1.103,2.667,1.394,.144,.121,24)
    rod((-.579,.925,2.588),(-.579,1.169,2.588),.573,17,12)
    rod((-.579,.833,2.588),(-.579,.942,2.588),.486,27,12)
    box(.506,1.103,1.282,.208,.216,.269,30)


def lamp():
    deck()
    box(0,1.138,1.292,.537,.377,2.244,18)
    box(0,1.065,1.899,.764,.419,1.391,16)
    for i in range(3):
        z=1.474+i*.412
        rod((0,.811,z),(0,.932,z),.161,(25,30,27)[i],10)
        box(0,.842,z+.178,.426,.248,.058,19)
    box(0,1.117,.344,.818,.639,.351,24)


def fan():
    deck()
    for x in (-1.094,1.094):
        box(x,1.143,.61,.45,.428,.886,24)
        box(x,1.144,1.066,.466,.443,.132,30)
    for i in range(4):
        y=.646-i*.377
        for s in (-1,1):
            rod((0,y,.174),(s*(.323+.198*i),y-.339,.174),.026,30,4)
    box(0,1.14,.185,1.86,.215,.018,27)


def vane():
    deck()
    box(-.798,1.119,1.628,.173,.178,2.917,19)
    for z in (1.897,2.844):
        box(.091,1.108,z,1.978,.187,.115,21)
    box(.278,1.11,2.365,1.443,.147,.918,24)
    for s in (-1,1):
        rod((-.19,1.006,2.365),(.213,1.006,2.365+s*.293),.085,30)
    box(.467,1.006,2.365,.94,.119,.143,30)


def gauge():
    deck()
    box(0,1.113,.707,1.957,.456,1.061,24)
    for i in range(8):
        box(-.493,.883,.349+i*.106,.398 if i%2 else .789,.079,.05,31)
    box(.389,.887,.732,.106,.148,1.221,22)
    box(.391,.821,.872,.592,.186,.132,30)
    box(0,1.116,1.237,2.044,.497,.113,17)


def roller():
    deck()
    box(0,1.127,.292,2.578,.618,.229,17)
    for i in range(7):
        x=(i-3)*.356
        pot(x,1.051,.376,[(0,.124),(.393,.124)],19,8)
        pot(x,1.051,.727,[(0,.134),(.111,.131)],29 if i in (0,6) else 26,8)
    box(0,1.314,.666,2.54,.202,.711,21)


items={
    datum:("Driver sighting posts","paired",None,(-4.5,1.5,0,0)),
    mirror:("Docking mirror","arm",None,(-1.5,1.5,0,0)),
    vane:("Boarding arrow vane","direction",None,(1.5,1.5,0,0)),
    lamp:("Approach light column","lamps",None,(4.5,1.5,0,0)),
    fan:("Door alignment fan","threshold",None,(-4.5,-1.5,0,0)),
    gauge:("Floor height comparator","scale",None,(-1.5,-1.5,0,0)),
    roller:("Vertical guide rollers","buffer",None,(1.5,-1.5,0,0)),
    stop:("Wheel stop bar","rubber",None,(4.5,-1.5,0,0)),
}
proxies={}
for fn in items:
    p=proxies[fn.__name__]=[proxy(0,.09,0,3,.18,3)]
    if fn in (datum,fan):
        x,h=(1.032,2.063) if fn==datum else (1.094,.933)
        for s in (-1,1):
            p.append(proxy(x*s,.18+h/2,-1.136,.371,h,.409))
    else:
        w,h,x={mirror:(.201,2.519,.511),vane:(.191,2.889,-.798),lamp:(.683,2.385,0),
               gauge:(1.981,1.082,0),roller:(2.523,.761,0),stop:(2.196,.476,0)}[fn]
        p.append(proxy(x,.18+h/2,-1.094,w,h,.528))
        if fn==mirror:
            p.append(proxy(-.579,2.588,-1.008,1.072,1.073,.321))
        elif fn==vane:
            p.append(proxy(.278,2.365,-1.081,1.413,.938,.24))
route=[(-5.921,1.5),(5.921,1.5)]
route_height=1.118

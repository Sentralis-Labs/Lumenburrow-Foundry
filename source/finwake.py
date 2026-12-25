"""Finwake. Village light parade."""
title="Finwake   /   Lantern river"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,sin,cos
category="structure"
theme=["fantasy","medieval"]
palette.extend("251e38 462335 763843 b33b48 f85e40 fc9245 ffc65d ffe9a0 124758 14828b 5ac5ad b5784a 63344a".split())


def light(x,y,z,r,c):
    pot(x,y,z,[(0,r*.57),(.48*r,r),(1.51*r,r),(2*r,r*.57)],c,8)
    for i in (0,1.94):
        pot(x,y,z+i*r,[(0,.64*r),(.1*r,.64*r)],16,8)
    pot(x,y,z+.9*r,[(0,r*1.015),(.16*r,r*1.015)],22,8)


def foot(x,y,h):
    pot(x,y,0,[(0,.231),(.138,.231),(.226,.128)],16,8)
    box(x,y,h*.5+.073,.144,.144,h-.146,18)
    for z in (.26,h-.14):box(x,y,z,.186,.186,.076,22)


def arch():
    for x in [-1.38,1.38]:
        foot(x,0,3.27)
        light(x,0,2.43,.235,20)
        rod((x,0,2.113),(x*.55,0,3.061),.085,17)
    box(0,0,3.091,3.534,.28,.157,24)
    box(0,0,3.192,3.645,.29,.06,22)
    for x in (-.47,.47):box(x,0,2.877,.024,.023,.38,17)
    loft([[(x,r*.68*cos(i*pi/4),2.594+r*sin(i*pi/4)) for i in range(8)]
          for x,r in [(-.841,.129),(-.553,.343),(-.07,.394),(.53,.111),(.863,.317)]],20)
    for s in [-1,1]:
        rod((-.562,s*.189,2.66),(-.562,s*.254,2.66),.104,23,8)
        rod((-.583,s*.241,2.66),(-.583,s*.262,2.66),.053,16,8)
        rod((-.072,s*.209,2.522),(.179,s*.448,2.357),.121,22,5)
    for x,r in [(-.279,.386),(.014,.373),(.22,.273)]:
        rod((x,0,2.594),(x+.041,0,2.594),r,21,8)


def cart():
    for s in [-1,1]:
        x=s*.551
        for y in (-.404,.404):
            for r,w,c in [(.321,.118,16),(.253,.134,27),(.112,.153,22)]:
                rod((x,y-w/2,.321*cos(pi/12)),(x,y+w/2,.321*cos(pi/12)),r,c,12)
        box(x,0,1.215,.084,.084,1.352,17)
        rod((x,-.096,1.542),(x,.103,1.542),.108,22,8)
    box(0,0,.635,1.347,.872,.207,24)
    box(0,0,.752,1.401,.901,.061,22)
    light(0,0,1.043,.479,19)
    rod((-.568,0,1.542),(.568,0,1.542),.048,16)
    for x in [-.319,.319]:box(x,-.812,.614,.065,1.304,.079,18)


def moon():
    pot(0,0,0,[(0,.58),(.117,.58),(.233,.386)],24)
    def p(i):
        a=pi*(.32+i*.132)
        return .842*cos(a),0,1.141+.842*sin(a)
    for i in range(10):
        rod(p(i),p(i+1),.054+.171*sin(pi*(i+.5)/10),22,7)
    x,y,z=p(0)
    box(x,0,z-.162,.028,.028,.377,16)
    light(x,0,z-.871,.256,25)


def pole():
    foot(0,0,2.839)
    box(.218,0,2.631,1.408,.143,.111,24)
    rod((0,0,2.07),(.513,0,2.624),.066,18)
    box(.717,0,2.394,.021,.02,.411,16)
    light(.717,0,1.611,.301,20)
    for j in range(5):box(.54+j*.088,0,1.43+.011*(j%2),.042,.033,.467-j%2*.102,19)


def floatlight():
    pot(0,0,0,[(0,.303),(.132,.446)],24,10)
    for j in range(8):
        a=j*pi/4
        rod((0,0,.139),(.478*cos(a),.478*sin(a),.247),.118,19+j%2,5)
    light(0,0,.128,.191,23)


def canopy():
    for x in (-1.25,1.25):
        for y in (-1,1):
            foot(x,y,2.909)
            rod((x,y,2.872),(0,0,3.463),.064,24)
        box(x,0,2.807,.125,2.234,.127,24)
    for y in (-1,1):box(0,y,2.827,2.721,.137,.123,24)
    for j in range(5):
        a=pi*.5+j*pi*.4
        loft([[(d*cos(a)-u*w*sin(a),d*sin(a)+u*w*cos(a),z+v*t)
               for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for d,w,t,z in [(0,.094,.076,3.446),(.363,.273,.117,3.289),(1.082,.024,.036,2.801)]],22)
        pot(0,0,3.388,[(0,.239),(.213,.164),(.298,.035)],20,6) if j==0 else None
        x,y=.934*cos(a),.934*sin(a)
        box(x,y,2.766,.023,.023,.323,16)
        light(x,y,2.337,.141,20 if j%2 else 25)


items={
    cart:("Procession cart","hinged lantern",(1.312,1.782,.934),(-4.65,2.75,0,0)),
    arch:("Carp gate","fish lantern",None,(0,2.75,0,0)),
    canopy:("Star canopy","five rays",None,(4.65,2.75,0,0)),
    pole:("Tassel pole","side lantern",None,(-5.42,-1.58,0,0)),
    floatlight:("River lamp","lotus petals",None,(1.571,-1.21,0,0)),
    moon:("Moon cradle","crescent",(1.146,1.601,.54),(3.723,-1.713,0,0)),
}
proxies={
    "arch":[proxy(x,1.521,0,.392,3.042,.394) for x in [-1.38,1.38]]+[proxy(0,2.702,0,2.761,.974,.414)],
    "pole":[proxy(0,1.38,0,.234,2.76,.236),proxy(.717,1.892,0,.531,.603,.532)],
    "canopy":[proxy(x,1.432,y,.32,2.864,.32) for x in [-1.25,1.25] for y in [-1,1]]+[proxy(0,2.91,0,2.704,.192,2.164)],
}
route=[(0,2),(0,-4)]

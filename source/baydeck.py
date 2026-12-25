"""Modular Parking Garage. Three by six metre footprints."""
from source.collision import box as proxy
from source.mesh import box,loft,rod,pot,palette
from math import sin,cos,pi
palette.extend("202338 343e50 576476 728193 99a9b4 c6cfcf f9f8ea ffd13a df502f a42640 27549e 429ac4 224c52 449267 96dce7 804669".split())
theme=["classic","urban","parking"]


title="Modular Parking Garage"
category="structure"


def slab():
    box(0,0,.071,3,6,.142,18)


def bay():
    slab()
    for s in (-1,1):
        box(s*1.451,0,.146,.09,5.996,.008,22)
    box(0,2.953,.146,2.841,.094,.008,22)
    box(0,2.189,.237,1.913,.284,.19,16)
    for x in (-.617,0,.617):
        box(x,2.189,.339,.331,.278,.016,23)


def arrow():
    slab()
    box(0,0,.146,.26,2.71,.009,22)
    for s in (-1,1):
        loft([[(s*x,y,z) for x,y in ([(0,1.496),(.923,.574),(.923,.226),(0,1.135)] if s<0 else [(0,1.135),(.923,.226),(.923,.574),(0,1.496)])] for z in (.142,.153)],22)
        for y in (-2.25,-.75,.75,2.25):
            box(1.441*s,y,.147,.091,.871,.011,23)


def ramp():
    loft([[(x,y,z) for x,y,z in [(-1.5,-3,0),(1.5,-3,0),(1.5,3,0),(-1.5,3,0)]],
          [(-1.5,-3,.142),(1.5,-3,.142),(1.5,3,1.642),(-1.5,3,1.642)]],18)
    for s in (-1,1):
        x=s*1.433
        loft([[(x+d,y,.891+y*.25+h) for d,y in [(-.065,-3),(.065,-3),(.065,3),(-.065,3)]] for h in (0,.196)],21)
        for i in range(6):
            y=-2.5+i
            box(x,y,1.093+y*.25,.122,.082,.049,23)


def frame():
    for s in (-1,1):
        for y in (-2.761,2.761):
            x=1.293*s
            box(x,y,1.394,.4,.464,2.788,20)
            for i in range(3):
                box(x,y,.281+i*.416,.413,.479,.169,23 if i%2 else 16)
        box(1.293*s,0,2.826,.411,6,.211,19)
    for y in (-2.761,2.761):
        box(0,y,2.883,3,.462,.234,21)
    box(0,0,2.948,2.235,.233,.102,22)


def barrier():
    box(-1.266,0,.548,.451,.547,1.096,23)
    box(-1.266,0,1.17,.459,.552,.153,16)
    rod((-1.266,.031,.988),(-1.266,-.411,.988),.133,19,8)
    box(.061,-.368,.988,2.835,.096,.139,22)
    for i in range(6):
        box(-.971+i*.421,-.421,.988,.186,.011,.131,24)
    box(-1.266,-.286,.627,.291,.038,.313,16)
    box(-1.266,-.312,.649,.216,.022,.065,30)


def meter():
    box(0,0,.093,.796,.679,.186,17)
    box(0,0,.699,.526,.471,1.219,26)
    box(0,0,1.413,.689,.524,.751,19)
    box(0,-.271,1.495,.496,.061,.388,16)
    box(0,-.309,1.538,.394,.023,.209,30)
    for i in range(3):
        box((i-1)*.123,-.311,1.371,.068,.035,.066,22+i)
    box(0,-.274,1.179,.312,.041,.083,16)
    box(0,0,1.86,.811,.69,.148,26)


items={
    bay:("Wheel stop bay","painted stall",(3,.15,6),[(-3,3,0,0),(3,3,0,0)]),
    arrow:("Direction lane","forward arrow",(3,.15,6),[(0,3,0,0),(0,-3,0,0)]),
    ramp:("Half storey ramp","raised curb",None,(3,-3,0,0)),
    frame:("Column bay","overhead beam",None,(0,3,.15,0)),
    barrier:("Entry barrier","ticket arm",None,(-3,-3,0,0)),
    meter:("Pay terminal","receipt slot",(.66,1.873,.541),(-4.418,-1.196,0,0)),
}
proxies={
    "frame":[proxy(x,1.39,y,.41,2.78,.474) for x in (-1.293,1.293) for y in (-2.761,2.761)]+[proxy(0,2.861,0,3,.278,6)],
    "barrier":[proxy(-1.266,.619,0,.456,1.238,.552),proxy(.061,.988,.368,2.835,.139,.096)],
    "ramp":[proxy(0,(.142+.125*(i+1))/2,2.75-.5*i,3,.142+.125*(i+1),.5) for i in range(12)],
}
route_height=1.078
route=[(0,-6.731),(0,6.814)]

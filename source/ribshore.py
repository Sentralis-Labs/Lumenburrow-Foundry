"""Ribshore. Shipbuilding stocks."""
title="Ribshore   /   Timber yard"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("332635 604037 95573a bc7846 e6a256 f7d988 3d4854 687482 a1aca7 206164 3b9990 83c889".split())
category="structure"
theme=["medieval","rural"]


def stocks():
    for s in [-1,1]:
        box(0,.799*s,.117,7.647,.248,.234,17)
    for j in range(7):
        x=j-3
        box(x,0,.277,.227,3.569,.187,18)
        for s in [-1,1]:
            box(x,.302*s,.483,.232,.195,.244,17)
            rod((x,1.589*s,.312),(x,1.102*s,1.347),.091,19)


def keel():
    box(0,0,.186,7.081,.368,.372,17)
    for s in [-1,1]:
        rod((s*3.379,0,.161),(s*4.284,0,2.643),.251,18)
        box(s*3.346,0,.354,.432,.426,.156,22)
    for i in range(7):
        box(i-3,0,.346,.307,.42,.054,19)


def ribs():
    box(0,0,.12,.252,.969,.24,18)
    for s in [-1,1]:
        path=[(.31,.127),(.811,.287),(1.261,.816),(1.467,1.508),(1.381,2.161)]
        for j in range(4):
            y,z=path[j]
            u,v=path[j+1]
            rod((0,y*s,z),(0,u*s,v),.157,19+j%2)
            box(0,u*s,v,.194,.19,.189,18)


def rack():
    for s in [-1,1]:
        box(1.289*s,0,.079,.174,1.061,.158,17)
        box(1.289*s,.146,1.117,.149,.131,2.234,18)
    for j in range(4):
        for s in [-1,1]:
            box(1.289*s,0,.366+j*.522,.151,1.046,.085,22)
        for k in range(3):
            box(.073*sin(k+j),-.221,.462+k*.106+j*.522,3.614-j*.163,.47,.103,18+k)


def bench():
    for s in [-1,1]:
        box(.804*s,0,.452,.136,.751,.904,17)
    box(0,0,.914,1.961,.886,.119,19)
    for i in range(5):
        x=(i-2)*.167
        rod((x,-.278,.999),(x,.137,1.019),.037,23,6)
        box(x,.189,1.017,.113,.144,.053,22)
    for s in [-1,1]:
        pot(.709*s,0,.969,[(0,.167),(.281,.191),(.301,.166),(.219,.15)],18,9)
        pot(.709*s,0,1.183,[(0,.157),(.048,.154)],16,9)

def capstan():
    pot(0,0,0,[(0,.669),(.159,.647),(.316,.418),(.461,.328),(1.017,.323),(1.202,.516),(1.341,.473)],17,12)
    for j in range(6):
        a=j*pi/3
        rod((.316*cos(a),.316*sin(a),1.216),(1.406*cos(a),1.406*sin(a),1.239),.061,20,6)
        pot(0,0,.44+j*.082,[(0,.394),(.067,.385)],19,10)
    pot(0,0,1.319,[(0,.261),(.098,.248)],22,10)


items={
    stocks:("Building cradle","ship supports",None,(0,0,0,0)),
    keel:("Keel and posts","stem stern",None,(0,0,.3705,0)),
    ribs:("Midship frame","curved rib",None,[(x,0,.7435,0) for x in range(-3,4)]),
    rack:("Planking rack","timber stock",(3.289,2.181,.941),(-1.577,3.419,0,0)),
    bench:("Pitch bench","caulking tools",(1.935,.981,.833),(-2.516,-3.258,0,0)),
    capstan:("Spoke winch","hauling drum",(1.069,1.327,1.053),(2.644,-3.443,0,0)),
}
proxies={"stocks":[proxy(x,.183,0,.23,.366,3.498) for x in range(-3,4)],
         "keel":[proxy(0,.186,0,7.083,.372,.372)]}
route=[(-4.92,2.227),(4.94,2.227)]

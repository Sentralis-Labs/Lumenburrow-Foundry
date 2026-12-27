"""Cozy Quayside Gables and Roof Windows. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("33202a 583730 774537 96583d c1844a e6ac64 f5e2b9 fff4dc 1e4945 517961 799671 90ba70 e28878 db705a 9b5451 86aaa1".split())
theme = ["cozy","canal","housing"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Cozy Quayside Gables and Roof Windows"


def soft(x,y,z,w,d,h,c):
    r=min(w*.22,d*.22,.106)
    a,b=w/2-r,d/2-r
    loft([[(x+i*a+r*cos(tau*j/12), y+k*b+r*sin(tau*j/12),v)
           for i,k,j0 in ((1,1,0),(-1,1,3),(-1,-1,6),(1,-1,9)) for j in range(j0,j0+4)]
          for v in (z,z+h)],c)


def roundel(x,y,z,r):
    rod((x,y,z),(x,y-.091,z),r,18,12)
    rod((x,y-.083,z),(x,y-.107,z),r*.802,31,12)
    box(x,y-.113,z,r*1.742,.042,.054,22)
    box(x,y-.118,z,.054,.046,r*1.742,22)

def paving():
    box(0,0,.058,3,3,.116,19)
    for i in range(4):
        for j in range(4):
            box((i-1.5)*.75,(j-1.5)*.75,.136,.743,.743,.048,22 if (i+j)%2 else 21)


def frame():
    for s in sides:
        soft(s*1.274,1.106,0,.267,.34,2.889,18)
        rod((s*1.273,1.106,2.008),(s*.621,1.106,2.911),.106,19,8)
    box(0,1.106,2.909,3,.401,.182,25)
    for s in sides:
        box(s*1.271,0,2.905,.193,2.914,.178,18)
        soft(s*1.271,-1.168,0,.234,.235,2.837,18)


def roof():
    box(0,0,.071,3,3,.142,19)
    loft([[(s*w,t*1.397,z) for s,t in ((-1,-1),(1,-1),(1,1),(-1,1))]
          for z,w in ((.121,1.48),(1.362,.117))],28)
    rod((0,-1.501,1.338),(0,1.511,1.338),.129,29,10)


def stepped():
    roof()
    for i in range(5):
        soft(0,-1.383,.13+i*.287,2.837-.538*i,.204,.293,22)
    roundel(0,-1.476,.604,.341)


def twin():
    roof()
    for s in sides:
        x=s*.847
        soft(x,-1.274,.134,.721,.437,.716,25)
        soft(x,-1.503,.243,.429,.07,.532,31)
        soft(x,-1.289,.817,.832,.577,.123,22)
        box(x,-1.532,.541,.455,.056,.05,23)


def sail():
    roof()
    for s in sides:
        rod((s*1.386,-1.403,.19),(0,-1.403,1.347),.081,22,8)
        for i in range(4):
            y=(i-1.5)*.526
            loft([[(x*s,y+t,z+v) for x,t,z in ((.237,-s*.214,1.226),(1.208,-s*.214,.342),
                    (1.208,s*.214,.342),(.237,s*.214,1.226))] for v in (-.057,.06)],31)


def crest():
    soft(0,0,0,.754,.413,.161,18)
    rod((0,-.064,.421),(0,.071,.421),.311,25,12)
    roundel(0,-.059,.421,.238)


def stack():
    soft(0,0,0,.557,.458,.651,28)
    soft(0,0,.633,.668,.571,.137,22)
    for s in sides:
        pot(.148*s,0,.763,[(0,.107),(.216,.087),(.27,.121)],19,8)


def gull():
    pot(0,0,0,[(0,.212),(.107,.165),(.668,.031)],18,8)
    for s in sides:
        rod((0,0,.641),(.271*s,0,.831),.063,22,6)
        rod((.252*s,0,.821),(.512*s,0,.761),.049,22,6)

items = {
    paving: ("Checkerboard quay","tile floor",(3,.16,3),[(x,0,0,0) for x in (-3,0,3)]),
    frame: ("Overhang support","roof frame",None,[(x,0,0.16,0) for x in (-3,0,3)]),
    stepped: ("Stepped canal gable","attic",(3,1.564,3),(-3,0,3.16,0)),
    twin: ("Twin dormers","dormer",(3,1.467,3),(0,0,3.16,0)),
    sail: ("Glazed sail slopes","skylights",(3,1.467,3),(3,0,3.16,0)),
    crest: ("Round eave badge","crest",(.754,.732,.413),(-3,-1.107,0.16,0)),
    stack: ("Paired chimney pots","chimney",(.668,1.033,.571),(0,-1.079,0.16,0)),
    gull: ("Gull vane","weathervane",(.756,.883,.421),(3,-1.193,0.16,0)),
}
proxies = {"frame":[proxy(s*1.272,1.413,z,.268,2.826,.34) for s in sides for z in (-1.106,1.168)]
                 +[proxy(0,2.91,0,3,.18,2.914)]}
route = [(-4.128,0),(4.128,0)]
route_height = 1.070

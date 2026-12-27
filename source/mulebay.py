"""Pack Mule Rest Bays and Saddle Clearance. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("2b292a 4e322c 714431 99613d c08350 dca762 f4ce82 f4e4c0 922f29 ab4633 c06a49 494955 697078 98a39e 736839 c1ad64".split())
theme = ["medieval","farm","livestock"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Pack Mule Rest Bays and Saddle Clearance"


def straw():
    box(0,0,.066,3,3,.132,17)
    for y in (-1.218,1.218):
        box(0,y,.139,3,.139,.082,17)
    for i in range(6):
        y = (i-2.5)*.49
        box(0,y,.139,3,.489,.076,20+i%2)
        for j in range(5):
            x = (j-2)*.542
            box(x,y+.124,.169,.313,.047,.022,31)


def pannier():
    box(0,.042,1.263,3,.144,2.526,23)
    for s in sides:
        x = s*.711
        for t in sides:
            rod((x+t*.292,0,1.287),(x+t*.284,-.312,1.079),.063,17)
        box(x,-.204,1.092,.868,.372,.086,19)
        rings([(x,-.18,1.126,.346,.132),(x,-.18,1.617,.412,.199)],21,8)
        for z in (1.22,1.546):
            box(x,-.343,z,.743,.077,.069,17)
        box(x,-.338,1.362,.104,.122,.444,25)
    for x in (-1.338,0,1.338):
        box(x,-.063,1.234,.118,.159,2.468,18)
    box(0,0,2.529,3,.214,.142,17)


def clearance():
    for s in sides:
        x = s*1.312
        box(x,0,1.193,.376,.29,2.386,23)
        box(x,0,.32,.374,.337,.64,18)
        for i in range(6):
            box(x,-.157,.827+i*.241,.241,.074,.113,24 if i%2 else 20)
        rod((s*1.164,0,.803),(s*1.164,0,2.189),.113,17,8)
    box(0,0,2.433,3,.314,.334,25)
    for x in (-.991,.991):
        rod((x,-.121,2.409),(x,-.239,2.409),.118,21,6)


def window():
    box(0,0,.662,3,.173,1.324,23)
    for x in (-1.382,1.382):
        box(x,0,1.254,.236,.227,2.508,18)
    for i in range(9):
        x = (i-4)*.281
        rod((x,0,1.199),(x,0,2.529),.047,27,7)
        rod((x,0,1.567),(x,0,1.942),.078,25,7)
    box(0,0,1.281,3,.221,.159,17)
    box(0,0,2.488,3,.21,.224,17)
    for x in (-.599,.599):
        rod((x,-.123,.621),(x,-.039,.621),.352,24,8)
        rod((x,-.153,.621),(x,-.095,.621),.217,21,8)


def block():
    for i in range(3):
        h = (i+1)*.231
        x = (i-1)*.431
        box(x,0,h/2,.431,.53,h,18)
        box(x,0,h,.396,.563,.073,20)
    box(.593,0,.572,.124,.16,1.062,25)
    box(.493,0,1.087,.427,.171,.092,27)


def pads():
    box(0,0,.097,1.627,.443,.194,17)
    for s in sides:
        x = .469*s
        rod((x,0,.163),(x,0,1.058),.093,18,7)
        rod((x,-.257,1.026),(x,.26,1.026),.128,18,7)
        for t in sides:
            box(x+t*.148,0,.827,.097,.476,.513,25 if s>0 else 30)
            box(x+t*.148,0,.649,.104,.489,.113,23)
        box(x,0,1.093,.341,.482,.128,24 if s>0 else 30)


def guard():
    for s in sides:
        x = .987*s
        box(x,0,.074,.214,.443,.148,18)
        box(x,0,.584,.123,.123,1.096,17)
    for i in range(7):
        x = (i-3)*.267
        box(x,0,.643,.241,.119,.64+.163*cos(i),24+i%2)
    for z in (.389,.873):
        box(0,.053,z,2.126,.133,.089,17)
    rod((-.974,-.062,.358),(.975,-.062,.898),.044,22)


def loftvent():
    box(0,0,.068,3,.361,.136,17)
    for i in range(9):
        x = (i-4)*.315
        box(x,0,.289,.137,.167,.377,18)
        for z in (.221,.375):
            box(x,-.099,z,.147,.125,.059,24)
    box(0,0,.487,3,.371,.115,17)
    for y in (-.215,.215):
        box(0,y,.564,3,.428,.127,25)


items = {
    straw: ("Pack bay bedding","straw floor",(3,.18,3),[(x,0,0,0) for x in (-3,0,3)]),
    pannier: ("Paired pannier recess","pack wall",(3,2.6,.377),(-3,1.193,0.18,0)),
    clearance: ("Load clearance jambs","portal opening",None,(0,1.193,0.18,0)),
    window: ("Social contact grille","sight opening",(3,2.6,.235),(3,1.193,0.18,0)),
    block: ("Mule unloading block","pack step",(1.293,.681,.541),(-3,-1.142,0.18,0)),
    pads: ("Paired blanket forms","saddle rest",(1.531,1.102,.473),(0,-1.196,0.18,0)),
    guard: ("Hindquarter buffer","kick guard",(2.089,1.06,.216),(3,-1.213,0.18,0)),
    loftvent: ("Raised vent lintel","ventilation cap",(3,.612,.476),[(x,1.193,2.78,0) for x in (-3,0,3)]),
}
route = [(-4.128,0),(4.128,0)]
route_height = 1.090

proxies = {"clearance": [proxy(s*1.276,1.133,0,.448,2.266,.297) for s in sides]+[proxy(0,2.433,0,3,.334,.314)]}

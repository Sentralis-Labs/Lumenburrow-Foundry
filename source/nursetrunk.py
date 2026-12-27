"""Giant Nurse Trunk Walks and Canopy Gaps. Three metre square tiles."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("211923 392725 553333 865040 a65836 cd753e e69e63 f7cd81 213c34 29514a 327268 609b68 82aa67 99c283 b0b955 d5c980".split())
theme = ["forest","fallen tree","habitat"]


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Giant Nurse Trunk Walks and Canopy Gaps"


def trunk():
    shape = [(-.87,0),(.87,0),(1.247,.514),(1.247,.794),(.991,1.095),
             (.661,1.317),(-.661,1.317),(-.991,1.095),(-1.247,.794),(-1.247,.514)]
    loft([[(x,y,z) for y,z in shape] for x in (-1.5,1.5)],18)
    for s in (-1,1):
        for i in range(5):
            x = (i-2)*.574
            y = s*(1.114+.027*cos(i))
            rod((x-.237,y,.544),(x+.24,y,.671),.189,17+i%2,5)
    box(0,0,1.286,3,1.297,.128,21)


def sapling(x,y,z):
    pot(x,y,z,[(0,.141),(.286,.081),(1.068,.038)],18,6)
    for i in range(3):
        a = tau*i/3
        u,v,h = x+.242*cos(a),y+.231*sin(a),z+.499+i*.171
        rod((x,y,h-.192),(u,v,h+.063),.043,19)
        pot(u,v,h,[(0,.173),(.181,.286),(.352,.075)],26+i,6)


def sprout():
    trunk()
    sapling(-.481,.991,1.091)
    sapling(.513,.992,1.096)
    for x in (-.811,.129,.879):
        rod((x,.943,1.146),(x+.357,1.167,.492),.069,24,5)


def fork():
    trunk()
    rod((-.587,-1.001,.783),(.624,-1.314,1.523),.417,17,9)
    rod((.49,-1.31,1.453),(.876,-1.383,1.887),.247,20,8)
    rod((.834,-1.389,1.849),(.902,-1.399,1.914),.184,22,8)
    for x in (-1.123,-.741,-.286,.852):
        pot(x,.967,1.044,[(0,.282),(.181,.209),(.292,.117)],27,6)


def scar():
    trunk()
    for s in (-1,1):
        for i in range(5):
            x = (i-2)*.514
            z = 1.186+.32*cos(i*1.711+s)
            rod((x,s*.891,1.062),(x-.142,s*1.182,z+.397),.134,19+i%3,5)
            pot(x,s*.835,1.119,[(0,.179),(.139,.172),(.236,.094)],25+i%3,5)


def saddle():
    trunk()
    for s in (-1,1):
        rod((s*1.047,.903,1.009),(s*.616,1.277,1.598),.217,19,8)
        rod((s*.616,1.277,1.598),(0,1.124,1.793),.176,20,7)
    for x in (-.213,.271):
        pot(x,1.217,1.686,[(0,.219),(.311,.403),(.541,.154)],26,7)
    for i in range(9):
        x = (i-4)*.311
        pot(x,-.883,1.071,[(0,.181),(.176,.211),(.28,.116)],25+i%4,6)


def rampart():
    trunk()
    for i in range(9):
        x = (i-4)*.263
        h = 1.419+.226*sin(i*.976)
        rings([(x,.016,1.148,.273,.861),(x,.056,h,.197,.619),(x,.074,h+.183,.136,.501)],27+i%2)
    for s in (-1,1):
        sapling(s*.664,s*.218,1.216)


def cradle():
    trunk()
    for s in (-1,1):
        rod((-1.231,.728*s,.901),(1.214,.887*s,1.691),.286,17,8)
        rod((-1.134,.786*s,1.633),(1.202,.702*s,.987),.241,20,7)
    sapling(.333,0,1.211)


def thicket():
    trunk()
    for i in range(6):
        x = (i-2.5)*.306
        y = .54*(-1)**i
        pot(x,y,1.151,[(0,.196),(.233,.132),(.927+i*.095,.057)],19+i%2,6)
        for s in (-1,1):
            rod((x,y,1.651),(x+s*.286,y+s*.206,2.045+i*.07),.067,17)
            pot(x+s*.286,y+s*.206,1.955+i*.07,[(0,.23),(.334,.413),(.531,.092)],25+i%4,6)


def breach():
    trunk()
    for s in (-1,1):
        pot(s*.999,.034,1.167,[(0,.472),(.516,.318),(.73,.122)],20,6)
        for j in (-1,1):
            rod((s*.832,j*.139,1.651),(s*.561,j*1.253,.835),.139,18,5)
            rod((s*.541,j*1.211,.879),(s*.086,j*1.171,.454),.098,19)
    for i in range(5):
        pot(0,(i-2)*.362,1.137,[(0,.321),(.281,.359),(.352,.171)],24+i,6)


items = {
    sprout: ("Twin canopy recruits","saplings walk",None,(-4.5,0,0,0)),
    fork: ("Wrenched limb junction","fork growth",None,(-1.5,0,0,0)),
    scar: ("Split heartwood spurs","ridge scar",None,(1.5,0,0,0)),
    saddle: ("Root loop saddle","root arch",None,(4.5,0,0,0)),
    rampart: ("Moss bolster crest","crest mound",(3,1.061,3),(-4.5,3.72,0,0)),
    cradle: ("Cross rooted cradle","slant brace",(3,1.061,3),(-1.5,3.72,0,0)),
    thicket: ("Sapling nursery strip","canopy thicket",(3,1.061,3),(1.5,3.72,0,0)),
    breach: ("Overgrown break scar","root split",(3,1.061,3),(4.5,3.72,0,0)),
}
proxies = {fn.__name__: [proxy(0,0.675,0,3,1.35,.96)]+
           [proxy(0,0.5305,s*.99,3,1.061,1.02) for s in (-1,1)] for fn in list(items)[:4]}
route = [(-5.629,0),(5.629,0)]
route_height = 2.260

"""Windthrow Root Plates and Soil Profiles. Three metre square tiles."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("211923 392725 553333 865040 a65836 cd753e e69e63 f7cd81 213c34 29514a 327268 609b68 82aa67 99c283 b0b955 d5c980".split())
theme = ["forest","fallen tree","habitat"]


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Windthrow Root Plates and Soil Profiles"


def earth():
    box(0,0,.121,3,3,.242,17)
    box(0,0,.271,3,2.996,.078,18)
    for i in range(8):
        x = (i-3.5)*.364
        pot(x,-1.216,.284,[(0,.21),(.12+.062*sin(i),.143)],24+i%4,6)


def spread(x,y,z,r):
    rod((x,y+.163,z),(x,y-.263,z),r*.328,18,9)
    rod((x,y-.247,z),(x,y-.308,z),r*.237,21,9)
    for i in range(7):
        a = tau*i/7+.107
        u,v = x+r*.869*cos(a),z+r*.8*sin(a)
        rod((x,y-.101,z),(u,y-.181,v),.082*r,20,5)
        rod((u,y-.181,v),(u-.148*r,y-.221,v+.188*r),r*.054,19,4)


def fan():
    earth()
    rod((0,1.429,1.338),(0,.984,1.338),1.143,17,10)
    rod((0,1.041,1.338),(0,.921,1.338),1.087,18,10)
    pot(0,1.092,.27,[(0,.388),(.731,.237)],17,7)
    spread(0,1.02,1.338,1.162)


def double():
    earth()
    for s in (-1,1):
        x = s*.611
        z = 1.333+s*.191
        rod((x,1.382,z),(x,.918,z),.779,17,8)
        spread(x,1.014,z,.807)
        pot(x,1.139,.263,[(0,.35),(.916,.227)],19,6)


def comb():
    earth()
    for i in range(7):
        x = (i-3)*.379
        h = 1.244+.68*sin(i*.831)**2
        rings([(x,1.163,.213,.31,.321),(x,1.184,h,.208,.243),(x-.061,1.081,h+.322,.128,.141)],17+i%2)
        rod((x,1.119,.404),(x-.078,.835,h+.251),.094,20,5)
        rod((x-.071,.846,h+.218),(x+.126,.818,h+.39),.049,19)


def slump():
    earth()
    for i in range(6):
        x = (i-2.5)*.441
        h = 2.497-i*.345
        rings([(x,1.073,.245,.34,.392),(x,1.093,h,.284,.275)],17+i%3)
        rod((x,.99,h-.138),(x-.192,.729,h+.127),.079,20)
    rod((-1.242,.774,1.925),(1.202,.782,.377),.142,19,7)


def lens():
    earth()
    for i in range(4):
        w = 1.432-i*.127
        rings([(0,0,.264+.288*i,w,.939),(0,.062,.601+.288*i,w-.053,.913)],17+i,8)
    for i in range(7):
        x = (i-3)*.38
        rod((x,-.377,1.174),(x*.713,-.948,.471),.079,17)
        pot(x,-.457,1.008,[(0,.213),(.327,.127)],25+i%3,6)


def bowl():
    earth()
    for i in range(12):
        a = i*tau/12
        x,y = 1.012*cos(a),.916*sin(a)
        h = .748+.323*sin(3*a)
        pot(x,y,.269,[(0,.423),(h*.683,.357),(h,.246)],17+i%3,7)
        rod((x,y,.388+h*.647),(x*.348,y*.348,.289),.078,20)
    pot(0,0,.284,[(0,.719),(.079,.63)],25,9)


def lifted():
    earth()
    for s in (-1,1):
        rod((s*1.085,-.827,.372),(s*.431,.918,1.707),.238,18,7)
    rod((0,1.307,1.87),(0,.784,1.87),1.024,17,9)
    spread(0,.823,1.87,.991)
    for i in range(5):
        x = (i-2)*.36
        rod((x*.563,.854,1.416),(x,-.044,.731+.119*i),.072,18,5)


def bite():
    earth()
    rod((0,.728,1.027),(0,-.144,1.027),.973,18,9)
    rod((0,-.114,1.027),(0,-.274,1.027),.797,21,8)
    rod((0,-.252,1.027),(0,-.297,1.027),.548,20,8)
    for s in (-1,1):
        for i in range(4):
            x = s*(.434+.23*i)
            y = .786-i*.401
            rod((s*.479,.221,1.135),(x,y,.322),.109,17,5)
            pot(x,y,.291,[(0,.313),(.248,.116)],25+i%3,7)


items = {
    fan: ("Radial earth fan","soil fan plate",None,(-4.5,0,0,0)),
    double: ("Twin root discs","paired plate",None,(-1.5,0,0,0)),
    comb: ("Vertical torn root comb","exposed fringe",None,(1.5,0,0,0)),
    slump: ("Slumped soil ledge","fallen bank",None,(4.5,0,0,0)),
    lens: ("Layered earth lens","strata",(3,1.29,3),(-4.5,3,0,0)),
    bowl: ("Exposed windthrow bowl","pit roots",(3,1.29,3),(-1.5,3,0,0)),
    lifted: ("Raised plate struts","uprooted giant",(3,1.29,3),(1.5,3,0,0)),
    bite: ("Sheared root collar","torn collar",(3,1.29,3),(4.5,3,0,0)),
}
proxies = {fn.__name__: [proxy(0,0.155,0,3,0.31,.96)]+
           [proxy(0,(.68 if s<0 else .233),s*.99,3,(1.36 if s<0 else .466),1.02) for s in (-1,1)] for fn in list(items)[:4]}
route = [(-5.629,0),(5.629,0)]
route_height = 1.220
